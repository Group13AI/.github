# Group 13 Mathematical Research Collection — Volume I Supplement XL

**December 24, 2026 · Group 13 collective research credit · Three working papers.**

Near-linear carry classification, exact nonparametric carry construction, constructed-family weighted exclusion, and universal linear weighted top cutoff. Carry classification and sparse determinant realization are distinct. Lower tops remain under audit.

## Source manifest

1. [near-linear-carry-and-linear-obstruction.md](https://github.com/Group13AI/.github/blob/430d7c53628a8530d17cc7a5bb3518e341399e7f/papers/near-linear-carry-and-linear-obstruction.md) · Git blob `656386187e0c78b2b122904718d3e46782f89306`
2. [constructed-carry-weighted-obstruction.md](https://github.com/Group13AI/.github/blob/6c564b2e8c406f559427be961469a1b5623f1bd4/papers/constructed-carry-weighted-obstruction.md) · Git blob `9c19eb44d6f03f393b7adb5c55f4d0a422eacee0`
3. [universal-top-linear-weighted-cutoff.md](https://github.com/Group13AI/.github/blob/d3576d607db8548372094d6a654cb13444f80020/papers/universal-top-linear-weighted-cutoff.md) · Git blob `56b55835a5497ea88093ab0a180e7e90851376aa`

---

# A near-linear top carry classification bound, and a constructive obstruction to every linear cutoff

**Group 13 mathematical research grid.** Let D=d+k,s=d+2, top numerator sum Σh_i=2D, and interior carry-cover condition B_h={t=1,…,D−2: th mod D>D−h}. For all k≥1 the earlier symbolic complementary/noncomplementary classification holds at the substantially improved bound

D > 12k(1+ceil(log₂(24k))).

This is a carry-profile theorem only. We also construct genuine top carry covers outside the symbolic families with D/k unbounded, refuting any universal linear carry-classification cutoff. No relation-atom realization is established by the construction; the previously proved weighted all-top quadratic bound is unchanged by this paper, and no global determinant statement or private target implication follows.

## 1. Exact modular nonzero-residue bound

For D≥12k the established unique-large-unit and shifted-spill results apply: b=D−a, a unit, 0<a<D/2; remaining small roles have total excess a+k−1, spill ≤k outside I=(0,a), and total at most 3 inside points per spill. The quadratic carry proof gave a<24k if no h=a. Assume no small numerator h is a multiple of a (otherwise h≤a+k implies a≤k for a nontrivial multiple, hence we already have the symbolic classification). Ordinary roles have no carry; focus on h≥2.

Write c=a⁻¹h mod D and ac=qD+h, where 0≤q<a. Since h not a multiple a, q≠0, and g=gcd(q,a)<a divides h. For shifted residue r∈I set z=rq mod a. Carry condition is 0<r c mod D<h. Multiplying by a and reducing the q term gives a(r c mod D) equal to zD+rh or zD+rh−aD, since each term less than aD. Thus if z≠0 and a carry occurs, either

zD+rh<ah, or (a−z)D<rh.

In either case z lies within strictly less than ah/D of one of 0,a. Map r↦rq mod a has g preimages for each multiple of g. Number of nonzero eligible multiples within the two boundary intervals is at most 2 ah/(Dg); their preimages number at most 2ah/D. This argument applies to unit and nonunit h. Every coprime r has nonzero z because q≠0 mod a. A fully-contained nonempty unit carry set has h proper divisor a; its shifted residues are multiples of a/h, and h|q by equation ac=qD+h and gcd(h,D)=1, so all these map to z=0. Wholly contained nonunit carry sets are empty.

## 2. Near-linear classification, and a linear bound on the a>k branch

All φ(a) coprime positions must be covered by spilling sets. For each spilling h with z_spill points outside, |B_h|=h−gcd(D,h)≤4 z_spill. The total of spill budgets ≤k; the sum of gcd(D,h) over spilling sets ≤k+G≤2k (number of spilling sets at most k, and G=Σ(gcd(D,h)−1)≤k from top overlap). Thus Σ_spilling h≤6k, giving

φ(a) ≤ (2a/D)Σ_spilling h ≤12ak/D,

hence D≤12k a/φ(a). For a≥2, if ω is the number of distinct prime factors, their ordered values p_i≥i+1 give by telescoping product a/φ(a)=∏p_i/(p_i−1)≤ω+1≤1+log₂a. With a<24k proved in the quadratic theorem, the stated near-linear cutoff forces a multiple of a. If h=a, companion complementary pair; if h=qa,q≥2 then a≤k and exact noncomplementary symbolic family. Conversely such a multiple covers all B_a, hence actual cover. If a=1 the complementary case holds immediately.

There is also a linear cutoff specifically for a>k, k≥8: include for every nonordinary h the zero-map divisor event E_g={r:a/g|r}, with g=gcd(q,a)<a. Dedup g, each divides h so total excess of distinct g≥2 at most a+k−1. Add g=1 at most once (event residue0). Number N of distinct g≥2 is ≤sqrt(2(a+k)); therefore Σ_g g/a≤(a+k+N)/a<2+2/sqrt(a)<3 when a>k≥8. The same CRT positive-association argument of the quadratic proof yields uncovered U/a≥∏(1−g/a)≥4^(−Σg/a)>1/64. On every uncovered residue all h have z≠0, so only spilling sets contribute and their total eligible count ≤12ak/D as above. Thus D<768k. This is a branch-specific linear bound, not a bound for a≤k without multiples.

## 3. Explicit nonparametric covers with unbounded D/k

Let a≥6 be a primorial, and choose D=a³+1, so a is a unit, b=D−a unique above D/2. Construct one small numerator for each coprime reflection pair r,a−r with r≤a/2: set q=r⁻¹ mod a, and let h be the least integer strictly greater than D/(a−r) with h≡−qD mod a. Then

D/(a−r)<h≤2D/a+a<D/2,   h not a multiple a,   c=(qD+h)/a=a⁻¹h mod D.

For this r, z=rq mod a=1, and D+rh<ah by choice of h. Therefore B_h covers residue r. Reflection also covers a−r (for the original shifted carry coordinate q0, the reflected coordinate corresponds to 1−q0, so h−q0 h mod D lies strictly between 0 and h). Thus every coprime shifted residue is covered. For each prime p|a, adjoin h=a/p, a proper divisor; its carry set consists exactly of multiples of p in I, covering all noncoprime residues. No small h is a multiple of a.

Let E=Σ_small(h−1), k=E−a+1, s=D−k+2, fill s−1−#small roles with ordinary numerator ones. Then sum h=2D exactly. k positive since at least one h>D/a>a; support fits because E≤D φ(a)/a+a² (φ(a)/a≤1/3 at a≥6, and sum of divisor numerators≤a²/2). Thus s≥2D/3−a²+2, more than #small roles+1≤a+1 for a≥6. Least denominator D follows from b unit. The smaller sets cover B_a, b covers its complement. This is a genuine top carry cover, not just an approximate union or a relaxed budget. It lies outside both symbolic families (no small h is multiple a).

Since there are φ(a)/2 coprime pairs, and each h≤2D/a+a,

k/D ≤ φ(a)/a + a²/D ≤ φ(a)/a +1/a,

using D=a³+1 and the harmless tighter sum bound in the source. Along primorials, a/φ(a) is unbounded: the finite product ∏_{p≤x}(1−1/p)⁻¹, expanded as geometric series, includes every term 1/n for n≤x, hence exceeds the unbounded harmonic sums. Both φ(a)/a and 1/a tend to zero. Therefore D/k unbounded. A linear carry-classification cutoff is impossible, despite finite small-k negative results. No claim these profiles satisfy primitive boxes, positive dual, sparse relation matrices or determinant improvement.

## 4. Independent exact checks and controls

Modular replay for D≤180: 265,519 lower-half (D,a,h) pairs, 9,281,372 individual shifted points, direct carry arithmetic equals two-case z expression everywhere, all nonzero-count inequalities pass. Constructed exact top carry covers with a=6,30,210,2310,30030,510510 (D=a³+1), 49,229 coprime reflection pairs and 444,632 noncoprime divisor points verified; direct original time masks on the two smallest examples (27,214 interior times). All total H and support fit checks pass. Largest explicit example is D=133049351085651001,k=16648581660234241,a=510510 (D/k≈7.991633); unbounded ratio is proved analytically, not inferred from six samples.

A separate negative finite control targeted a>k and D>12k, enumerating possible D by residue-one congruence D|ja−h, h≤4k+1, j<h, a<24k, φ(a)≤3k. For k8–15 192,030 pairs, all missing coverage even in the union of individually admissible roles (ignoring total excess and spill budgets). Independent ascending D and direct shifted masks reproduce k8–12, 73,570 pairs. This supports only finite a>k cases; it does not contradict our a≤k construction, and no linear conclusion is drawn from negative finite tests. The exact primary search was bounded for this receipt at k15.

### modular_replay.py

SHA-256: `6d36b6d0787a6c07a6a07b618c7bdd10ae86f85c2996b67781c12e4a3f13b231`

```python
import math,json,collections
S=collections.Counter();maxratio=(0,None)
for D in range(5,181):
 for a in range(2,(D+1)//2):
  if math.gcd(a,D)!=1:continue
  ai=pow(a,-1,D)
  for h in range(2,(D+1)//2):
   if h%a==0:continue
   c=ai*h%D;q=(a*c-h)//D;g=math.gcd(q,a)
   assert 0<q<a and g<a and h%g==0
   inside=0;nonzero=0;cop=0
   for r in range(1,a):
    direct=0<(r*ai%D)*h%D<h
    z=(r*q)%a
    expr=z*D+r*h
    formula=(0<expr<a*h or 0<expr-a*D<a*h)
    assert direct==formula
    if direct:
     inside+=1
     if z:nonzero+=1
     if math.gcd(r,a)==1:assert z!=0;cop+=1
   assert nonzero*D<=2*a*h and cop<=nonzero
   if inside==h-math.gcd(h,D):assert nonzero==0
   S['pairs']+=1;S['point_checks']+=a-1
   v=nonzero*D/(a*h)
   if v>maxratio[0]:maxratio=(v,[D,a,h,nonzero])
print(json.dumps(dict(stats=dict(S),max_observed_nonzero_bound_ratio=maxratio),indent=2))

```

### modular_replay_log.json

SHA-256: `40e5a1d507ee4e9b89781953654a4ee0b7824b2c0d8af0001e0366714894605f`

```text
{
  "stats": {
    "pairs": 265519,
    "point_checks": 9281372
  },
  "max_observed_nonzero_bound_ratio": [
    1.7211538461538463,
    [
      179,
      13,
      16,
      2
    ]
  ]
}

```

### construction.py

SHA-256: `dab782a665bd0fb872e85671981f08763abc031c9a80eb9693d9462e465c0c7c`

```python
import math,itertools,json,collections,hashlib
from fractions import Fraction as F
S=collections.Counter();rows=[]
a=1;primes=[]
for p in [2,3,5,7,11,13,17]:
 a*=p;primes.append(p)
 if a<6:continue
 D=a**3+1;B=D-a;assert math.gcd(a,D)==1
 E=[a//p for p in primes];direct_mask=set();phi=0
 for r in range(1,a):
  if math.gcd(r,a)!=1:
   assert any(r%p==0 for p in primes)
   if a<=30030:direct_mask.add(r)
   S['divisor_residues']+=1
   continue
  phi+=1
  if 2*r>=a:continue
  q=pow(r,-1,a);lo=D//(a-r)+1
  h=lo+((-q*D-lo)%a);assert a*h>0 and h*(a-r)>D
  assert h%a!=0 and 2*h<D
  c=(q*D+h)//a;assert c==(h*pow(a,-1,D))%D
  assert 0<r*c%D<h and 0<(a-r)*c%D<h
  if a<=30030:direct_mask.update([r,a-r])
  E.append(h);S['coprime_pairs']+=1
 assert phi==math.prod(p-1 for p in primes)
 if a<=30030:assert direct_mask==set(range(1,a))
 k=sum(h-1 for h in E)-a+1;s=D-k+2
 assert k>0 and s>=len(E)+1
 ones=s-len(E)-1
 assert B+sum(E)+ones==2*D
 assert all(h%a for h in E)
 # Explicit strict carry check via t interior and all numerators for smaller cases.
 if a<=30:
  for t in range(1,D-1):
   assert (t*B)%D>D-B or any((t*h)%D>D-h for h in E)
   S['direct_times']+=1
 assert F(k,D)<=F(phi,a)+F(a*a+sum(a//p for p in primes),D)
 rows.append(dict(a=a,D=D,k=k,D_over_k=str(F(D,k)),decimal=float(F(D,k)),phi=phi,small_roles=len(E),ones=ones))
 print(rows[-1],flush=True)
print(json.dumps(dict(stats=dict(S),examples=rows),indent=2))

```

### construction_log.txt

SHA-256: `1126a45e7bd1880c6bf10884d92426706866f85c01de8126cca27f26ccaf24c1`

```text
{'a': 6, 'D': 217, 'k': 44, 'D_over_k': '217/44', 'decimal': 4.931818181818182, 'phi': 2, 'small_roles': 3, 'ones': 171}
{'a': 30, 'D': 27001, 'k': 5183, 'D_over_k': '27001/5183', 'decimal': 5.2095311595601, 'phi': 8, 'small_roles': 7, 'ones': 21812}
{'a': 210, 'D': 9261001, 'k': 1465234, 'D_over_k': '9261001/1465234', 'decimal': 6.3204928359565775, 'phi': 48, 'small_roles': 28, 'ones': 7795740}
{'a': 2310, 'D': 12326391001, 'k': 1776165493, 'D_over_k': '12326391001/1776165493', 'decimal': 6.939888793909814, 'phi': 480, 'small_roles': 245, 'ones': 10550225264}
{'a': 30030, 'D': 27081081027001, 'k': 3600434865666, 'D_over_k': '27081081027001/3600434865666', 'decimal': 7.521613926486518, 'phi': 5760, 'small_roles': 2886, 'ones': 23480646158450}
{'a': 510510, 'D': 133049351085651001, 'k': 16648581660234241, 'D_over_k': '133049351085651001/16648581660234241', 'decimal': 7.991632788962699, 'phi': 92160, 'small_roles': 46087, 'ones': 116400769425370674}
{
  "stats": {
    "coprime_pairs": 49229,
    "divisor_residues": 444632,
    "direct_times": 27214
  },
  "examples": [
    {
      "a": 6,
      "D": 217,
      "k": 44,
      "D_over_k": "217/44",
      "decimal": 4.931818181818182,
      "phi": 2,
      "small_roles": 3,
      "ones": 171
    },
    {
      "a": 30,
      "D": 27001,
      "k": 5183,
      "D_over_k": "27001/5183",
      "decimal": 5.2095311595601,
      "phi": 8,
      "small_roles": 7,
      "ones": 21812
    },
    {
      "a": 210,
      "D": 9261001,
      "k": 1465234,
      "D_over_k": "9261001/1465234",
      "decimal": 6.3204928359565775,
      "phi": 48,
      "small_roles": 28,
      "ones": 7795740
    },
    {
      "a": 2310,
      "D": 12326391001,
      "k": 1776165493,
      "D_over_k": "12326391001/1776165493",
      "decimal": 6.939888793909814,
      "phi": 480,
      "small_roles": 245,
      "ones": 10550225264
    },
    {
      "a": 30030,
      "D": 27081081027001,
      "k": 3600434865666,
      "D_over_k": "27081081027001/3600434865666",
      "decimal": 7.521613926486518,
      "phi": 5760,
      "small_roles": 2886,
      "ones": 23480646158450
    },
    {
      "a": 510510,
      "D": 133049351085651001,
      "k": 16648581660234241,
      "D_over_k": "133049351085651001/16648581660234241",
      "decimal": 7.991632788962699,
      "phi": 92160,
      "small_roles": 46087,
      "ones": 116400769425370674
    }
  ]
}

```

### search_k8_15.py

SHA-256: `e05d1a6ddc445f687014ccfe557f7b54049e6624db09b8f5a58dd8709737bbb9`

```python
import math,functools,collections,json,sys
S=collections.Counter();records=[]
def divisors(n):
 for d in range(1,math.isqrt(n)+1):
  if n%d==0:
   yield d
   if d*d!=n:yield n//d
def cover(D,a,k):
 T=(1<<(a-1))-1;C=[]
 for h in range(2,min((D-1)//2,a+k)+1):
  if h==a:continue
  g=math.gcd(h,D)
  if g>k+1:continue
  inv=pow(h//g,-1,D//g);q=D//g
  inside=0;spill=0
  for j in range(1,h//g):
   r=inv*j*a%D
   # r shifts through every point in this orbit; use reduced modular a multiplication.
   r%=q
   for shift in range(g):
    u=r+shift*q
    if 0<u<a:inside|=1<<(u-1)
    else:spill+=1
   if spill>k:break
  if spill<=k and inside:C.append((h,inside,spill))
 U=0
 for h,m,z in C:U|=m
 if U!=T:S['coverage_missing']+=1;return None
 S['coverage_possible']+=1
 # Each uncovered position choose among roles covering it. No repetitions needed; a solution with excess <= budget is a necessary relaxation.
 bybit=[[(h,m,z) for h,m,z in C if (m>>i)&1] for i in range(a-1)]
 @functools.lru_cache(None)
 def dfs(rem,cap,spill):
  S['dfs']+=1
  if rem==0:return ()
  bits=[i for i in range(a-1) if rem>>i&1]
  choices=min(([v for v in bybit[i] if v[0]-1<=cap and v[2]<=spill] for i in bits),key=len)
  for h,m,z in choices:
   if z+0>spill:continue
   w=dfs(rem&~m,cap-h+1,spill-z)
   if w is not None:return (h,*w)
  return None
 return dfs(T,a+k-1,k)
for k in range(8,16):
 cand=set()
 for a in range(k+1,24*k):
  if sum(math.gcd(a,r)==1 for r in range(1,a+1))>3*k:continue
  for h in range(2,min(4*k+1,a+k)+1):
   for j in range(1,h):
    n=j*a-h
    if n<=0:continue
    for D in divisors(n):
     if D<=12*k or D<=2*a or D<=2*h or math.gcd(D,a)>1:continue
     cand.add((D,a))
 S['candidates']+=len(cand)
 print('k',k,'candidates',len(cand),flush=True)
 for D,a in sorted(cand,reverse=True):
  z=cover(D,a,k)
  if z is not None:
   row=dict(k=k,D=D,a=a,roles=z,excess=sum(h-1 for h in z));records.append(row);print('RELAXED COVER',row,flush=True)
 print('done',k,dict(S),flush=True)
print(json.dumps(dict(stats=dict(S),records=records),indent=2))

```

### search_k8_15_log.txt

SHA-256: `d099ff0a157184f41c668820d09b13cfcbf78665f10499a4b867f2f84cd47165`

```text
k 8 candidates 8182
done 8 {'candidates': 8182, 'coverage_missing': 8182}
k 9 candidates 9592
done 9 {'candidates': 17774, 'coverage_missing': 17774}
k 10 candidates 12935
done 10 {'candidates': 30709, 'coverage_missing': 30709}
k 11 candidates 17744
done 11 {'candidates': 48453, 'coverage_missing': 48453}
k 12 candidates 25117
done 12 {'candidates': 73570, 'coverage_missing': 73570}
k 13 candidates 27839
done 13 {'candidates': 101409, 'coverage_missing': 101409}
k 14 candidates 41540
done 14 {'candidates': 142949, 'coverage_missing': 142949}
k 15 candidates 49081
done 15 {'candidates': 192030, 'coverage_missing': 192030}

```

### replay.py

SHA-256: `deb65617c84c9edcb9bf9984373f6c4643ecf098822120acb029ba3988f6a743`

```python
import math,json,collections
S=collections.Counter()
for k in range(8,13):
 count=0
 for a in range(k+1,24*k):
  if sum(math.gcd(a,r)==1 for r in range(1,a+1))>3*k:continue
  for D in range(max(12*k,2*a)+1,4*k*a+1):
   if math.gcd(a,D)>1:continue
   I=[j*pow(a,-1,D)%D for j in range(1,a)]
   B=min((D-1)//2,a+k)
   if not any(h!=a and 0<I[0]*h%D<h for h in range(2,min(B,4*k+1)+1)):continue
   S['candidates']+=1;count+=1
   u=0
   for h in range(2,B+1):
    if h==a or math.gcd(h,D)>k+1:continue
    M=sum(1<<j for j,t in enumerate(I) if 0<t*h%D<h)
    spill=h-math.gcd(h,D)-M.bit_count()
    assert spill>=0
    if spill<=k:u|=M
   assert u!=(1<<(a-1))-1
   S['coverage_missing']+=1
 print('k',k,'count',count,flush=True)
print(json.dumps(dict(stats=dict(S)),indent=2))

```

### replay_log.txt

SHA-256: `e0cbcd22ca8967b5062624e95e528e7e005a684cba6cdc43befdf698021d58ad`

```text
k 8 count 8182
k 9 count 9592
k 10 count 12935
k 11 count 17744
k 12 count 25117
{
  "stats": {
    "candidates": 73570,
    "coverage_missing": 73570
  }
}

```

## Next falsifiable question

Does the explicit nonparametric carry construction ever admit a primitive balanced, augmented-cyclic, positive-dual nonnegative two-sparse relation matrix below the reference determinant, or does a stronger universal determinant obstruction eliminate it even though carry coverage survives?

Evidence required: exact lattice realization or a structural weighted exclusion specifically for this constructed family, with atom and primitive-box checks; no inference from carry cover alone. Next action: derive the product bound for the constructed small numerators and check inverse safety across the explicit congruence choices, then decide whether a determinant certificate survives at D/k unbounded.


## Related proof dependencies

[Quadratic carry cutoff](universal-top-quadratic-cutoff.md) and [cubic carry classification](universal-top-cubic-cutoff.md).

Root review: exact construction / modular and weighted control replays checked; scalar threshold inequalities independently reconstructed. Scope remains the explicitly stated carry or sparse matrix model, not a global optimization result.


---

# The explicit nonparametric carry construction still fails the sparse weighted determinant gate

**Group 13 mathematical research grid.** The previous near-linear carry paper constructs top carry covers with D/k unbounded, outside the symbolic families, by a primorial a≥6, D=a³+1, B=D−a; one small numerator h for each coprime reflection pair r,a−r, and contained proper divisors a/p. This paper shows that every one of those constructed profiles, in the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, has determinant strictly exceeding R1=Dd(d+1)²(2d−1)^(d−2). Thus the carry counterexample is not a counterexample to the weighted gate. We do not claim these profiles are realizable, a general linear weighted cutoff, unrestricted support, or anything about a private target.

## 1. Automatic B inverse safety

Recall each coprime-pair numerator h is the least integer >D/(a−r) with h≡−qD mod a, q=r⁻¹ mod a, 1≤r<a/2. Because a is an even primorial, r≤a/2−1; q≠a−1 (that inverse corresponds to r=a−1). Thus q≤a−2 and h≤2D/(a+2)+a. For D=a³+1 and a≥6,

(a+1)h ≤ 2D−2D/(a+2)+a(a+1)≤2D,

since a(a+1)(a+2)≤2D. Hence g_h=(qD+h)/a≤D−h. For contained divisors h=a/p≤a/2 and ordinary h=1, the same bound g_h=(qD+h)/a≤D−h follows from D≥(a+1)h and q≤a−1. All h not multiple a, so q≥1 and g_h≥D/a. In particular ag_h≥h and Bg_h≥D−h (g_h≥2, D≥2a). The signed inverse B class thus yields a strict B witness, which cannot be simultaneously strict for any small role by ag_h≥h. Small-small pairs sum≤D, so strict matching. Matched rows: strong B D+Σg_h W_h, ordinary D+Σ(D−h)W_h, weak nonordinary m [D+Σ(D−h)W_h]/m, leaves D/gcd(D,h).

## 2. Cycle payment without a local quadratic cutoff

Weak-weak slopes ≥1 because all small h,m<D/2; only weak m receiving B can have slope a/m<1. In any cycle containing that edge there must also be the incoming B row edge from a small role h, with slope g_h≥D/a. Their product ≥D/m>2, so the whole cycle slope product≥1. This is stronger than the earlier immediate-next-edge compensation requirement; paid cuts apply with pure weak cycles retained, as in preceding determinant proofs. No actual altered graph realization claim.

Let P=∏small nonordinary h. Pick any huge coprime-pair h0>a²≥2a. Its excess consumes at least 2a−1 of total a+k−1, leaving other small excess ≤k−a. This shows P≤2^k by the same h0·2^(a+k−h0)≤2^k argument, without requiring h0 to be multiple of a. At a≥30, D>840 yields full prime-power rank allowance b≤3+floor(k/8) (at most one exceptional selected h0, every other divisible by that full power consumes ≥8). At a=6, D=217=7·31, genuine small list [2,3,47] gives b=2.

As in the earlier noncomplementary weighted theorem, each weak m baseline2D/m, ordinary and B baseline2D. B penalty≤2, distinct child factors product≥1/8 by grouping B alone and the others (sum D+a≤3D/2). Paths and pure weak cycles have combined penalty ≤2^b. Thus L≥(2D)^s/(16P·2^b), where s=d+2. Divide by R1≤D^4(2d−1)^(d−2):

L/R1 ≥ (1+δ)^(D−k−2)/(P·2^b), δ=(2k+1)/(2D−2k−1)≥k/D.

## 3. Much smaller P for the constructed profiles

Let E_c be excess of coprime-pair h and E_d excess of contained divisors. Then k=E_c+E_d−a+1. At a≥30, all huge h>a²≥18 satisfy log₂h≤(h−1)/4 (base h18: 18^4<2^17, then induct using (h+1)^4/h^4<2). All contained h have log₂h≤h−1. Thus

log₂ P≤E_c/4+E_d=(k+a−1)/4+3E_d/4.

Number ω of primes in primorial a≥30 is ≤a/6 (base a30,ω3; multiplying by next prime preserves inequality). Each contained h=a/p≤a/2, hence E_d≤a²/12. At least four coprime reflection pairs, each h>a², give k≥4a²−a−3. Therefore

log₂P≤(k+a−1)/4+a²/16≤k/3.

Exact algebra verifies the last inequality for a≥30. We use this coarse bound, not actual logarithmic evaluation.

## 4. Strict comparison at every primorial

For a≥210, φ(a)/a≤8/35 and k/D≤φ(a)/a+1/a≤7/30<1/4, hence D≥4k. At a30 the exact construction gives D27001,k5183, again D≥4k and k≥50. With n=floor((D−k−2)/k), nδ≥1−(2k+2)/D≥49/100 for k≥50. Thus (1+δ)^(D−k−2)≥(149/100)^k. Combining P and b bounds,

L/R1 ≥ (149/100)^k / 2^(11k/24+3)>1.

Exact inequality at k50 follows by raising to 24: (149/100)^1200>2^622; each increment thereafter improves because (149/100)^24>2^11. At a6, direct arithmetic D217,k44,P282,b2 gives (434/345)^171/(4·282)>1 exactly. This exhausts all primorial a≥6 with D=a³+1.

## 5. Independent exact checks

Regenerate six constructed profiles from modular residue formula (a6 to a510510), independently checking 49,262 inverse inequalities and 49,256 cycle-product comparisons, all exact. Verify large-h bit length sufficient for log product bound, all excess inequalities, finite exact a6 comparison, and scalar comparisons by rational arithmetic. No feasible relation matrix is assumed or synthesized. The proof excludes this explicit family from determinant improvement if a matrix in the asserted model exists; other near-linear nonparametric profiles remain unresolved.

### replay.py

SHA-256: `d901d8580e534989c8ad506eb81dc3302495238cb687367ce15b71583eb13891`

```python
import math,json,collections
from fractions import Fraction as F
S=collections.Counter();rows=[];a=1;ps=[]
assert F(149,100)**24>2**11 and F(149,100)**(24*50)>2**(11*50+72)
for p in [2,3,5,7,11,13,17]:
 ps.append(p);a*=p
 if a<6:continue
 D=a**3+1;B=D-a;Ediv=[a//p for p in ps];Ec=[]
 for r in range(1,a//2+1):
  if math.gcd(a,r)>1:continue
  q=pow(r,-1,a);lo=D//(a-r)+1;h=lo+((-q*D-lo)%a)
  assert h>a*a and q<=a-2 and (a+1)*h<2*D
  assert 4*h.bit_length()<=h-1
  Ec.append(h)
 E=Ediv+Ec
 k=sum(h-1 for h in E)-a+1;d=D-k;s=d+2
 assert all(h%a and h<D//2 for h in E)
 G=[]
 for h in [1,*E]:
  g=h*pow(a,-1,D)%D
  assert 1<=g<=D-h and a*g>=D and B*g>=D-h
  G.append(g);S['inverse_checks']+=1
 assert a*min(G)>=D>max(E)
 S['cycle_product_checks']+=len(E)
 # Every weak-to-weak step has slope >=1; B subunit compensated by incoming B step.
 assert D>=2*max(E)
 E0=Ec[0];assert E0>=2*a and sum(h-1 for h in E)-E0+1<=k-a
 if a==6:
  assert D==217 and k==44 and math.prod(E)==282 and D==7*31
  b=2;assert sum(h%7==0 for h in E)==0
  assert F(2*D,2*d-1)**(d-2)>math.prod(E)*2**b
 else:
  E_c=sum(h-1 for h in Ec);E_d=sum(h-1 for h in Ediv)
  assert len(Ec)>=4 and len(ps)*6<=a and 12*E_d<=a*a and k>=4*a*a-a-3
  assert F(k+a-1,4)+F(3*E_d,4)<=F(k,3)
  assert D>=4*k and k>=50
 rows.append(dict(a=a,D=D,k=k,extras=len(E),max_h=max(E),min_g=min(G),branch='exact a6' if a==6 else 'uniform'))
print(json.dumps(dict(stats=dict(S),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `f944215e3ef5e91597028b052faccb071dd47a98b9039c0c8366f581b726918a`

```json
{
  "stats": {
    "inverse_checks": 49262,
    "cycle_product_checks": 49256
  },
  "rows": [
    {
      "a": 6,
      "D": 217,
      "k": 44,
      "extras": 3,
      "max_h": 47,
      "min_g": 44,
      "branch": "exact a6"
    },
    {
      "a": 30,
      "D": 27001,
      "k": 5183,
      "extras": 7,
      "max_h": 1613,
      "min_g": 932,
      "branch": "uniform"
    },
    {
      "a": 210,
      "D": 9261001,
      "k": 1465234,
      "extras": 28,
      "max_h": 86573,
      "min_g": 44312,
      "branch": "uniform"
    },
    {
      "a": 2310,
      "D": 12326391001,
      "k": 1776165493,
      "extras": 245,
      "max_h": 10655453,
      "min_g": 5338412,
      "branch": "uniform"
    },
    {
      "a": 30030,
      "D": 27081081027001,
      "k": 3600434865666,
      "extras": 2886,
      "max_h": 1803384083,
      "min_g": 901830932,
      "branch": "uniform"
    },
    {
      "a": 510510,
      "D": 133049351085651001,
      "k": 16648581660234241,
      "extras": 46087,
      "max_h": 521237219003,
      "min_g": 260620970612,
      "branch": "uniform"
    }
  ]
}

```

## Next falsifiable question

Can the weighted argument be generalized from the explicit construction to every high-denominator nonparametric carry cover, by proving an adequate product bound from the existence of a large residue-one spilling numerator and a safe alternate B row?

Evidence required: universal P-versus-overlap inequality, B-inverse safety or exact signed replacement, cycle payment and rank-aware determinant comparison without assuming the constructed numerator pattern. Next action: isolate the regime D≫k in which residue-one forces h≥D/a and determine whether that alone pays the extra a units of slack.


## Related proof dependencies

[Near-linear carry and linear obstruction](near-linear-carry-and-linear-obstruction.md), [quadratic weighted cutoff](universal-top-quadratic-cutoff.md).

Root review: exact construction / modular and weighted control replays checked; scalar threshold inequalities independently reconstructed. Scope remains the explicitly stated carry or sparse matrix model, not a global optimization result.


---

# A true linear denominator cutoff for every top sparse determinant profile, despite nonparametric carry covers

**Group 13 mathematical research grid.** Let integer k≥1024, D=d+k≥49152k, s=d+2. In the primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzero entries per column, assume top numerator sum H=Σh_i=2D. Then every such relation matrix has determinant strictly exceeding the explicit earlier reference R1=Dd(d+1)²(2d−1)^(d−2).

This is the first all-top linear weighted cutoff in this sequence. It does not assert a linear carry-classification cutoff: the separate exact primorial construction refutes that, and is nevertheless weighted-excluded. It also does not cover lower numerator tops, unrestricted support, smaller slack, global optimality or a private target.

## 1. A marked diagonal that need not be strict

The unique-large-unit argument at D≥12k gives B=D−a>D/2, a unit, every other numerator h≤D/2. All small roles have some strict witness (otherwise their relation atom would lie in the primitive residual box). For a row with residual coordinate x_i=Σ_j(D−h_j)A_ij/D, strict role h means A_ih>x_i; in integer terms h A_ih≥D+Σ_{j≠h}(D−h_j)A_ij. Two small roles cannot be strict in the same row since their pair sum≤D. Thus the s−1 small roles have distinct strict witnesses.

Use positive fractional class j=2, representative coefficients (−2h mod D)/D. Its upper differences δ_h=(−2h mod D)−(D−h) are exactly

δ_B=a,   δ_h=−h for every small h.

The representative is nonnegative and integral in relation coordinates. It is a distinct nonzero class from the original residual (least denominator D>2). Primitivity forces upper-box rejection in some row, giving

a W_B ≥ D + Σ_small h W_h.

This row cannot be strict for *any* small h: such strictness would demand h W_h≥D+a W_B+Σ_other(D−h')W_h', contradicting the marked inequality. Therefore it is the unique remaining row, and W_B>0. Match B to this row regardless of whether it is strict B. This is essential: an exact regression control demonstrates the marked row need not be strict even at B. All other roles match their strict witnesses.

In matched coordinates the affine row bounds are now:

B: diagonal ≥ D/a + Σ_small (h/a) W_h.
small m (including ordinary m=1): diagonal ≥ D/m + Σ_other (D−h)/m · W_h.

The topology is still a functional directed graph because each column has at most one offdiagonal positive weight. No strictness of marked B is required for this graph or for its determinant expansion.

## 2. Every directed cycle has total slope ≥1

All small-to-small slopes (D−h)/m≥1 because h,m≤D/2. A cycle containing B can be written B,h1,…,ht along column-to-row edges, with slopes a/h1, (D−h1)/h2,…,(D−h_(t−1))/ht, ht/a. Their product telescopes to

∏_(j=1)^(t−1) (D−hj)/hj ≥1

(empty product for a 2cycle is one). Thus every cycle has total slope≥1, even when more than one individual slope is subunit.

For clarity, here is the complete paid-cut arithmetic without an individual slope assumption. After selecting matched diagonals, each component of the offdiagonal functional graph is a tree or has a unique directed cycle. Determinant expansion factors into the noncycle diagonals and signed cycle products. For a cycle whose affine row bounds are A_i+s_i W_i, where A_i includes the intercept and any chosen external child, the even-sign expression ∏(A_i+s_iW_i)−∏W_i is a polynomial with nonnegative coefficients: the only cancellation is the full W monomial, whose coefficient is ∏s_i−1≥0. Therefore its lower bound is attained at unit cycle weights. The odd-sign expression only adds a positive term. For an attached cycle, retain one external child at a cycle row r, cut that row's cycle edge, and retain the cycle child at other rows. At unit cycle weights,

∏(A_i+s_i)−1 ≥ A_r ∏_(i≠r)(A_i+s_i),

since s_r ∏_(i≠r)(A_i+s_i)≥∏s_i≥1. The external child can also be lowered to unit weight. This pays the cut without claiming the altered graph is feasible. At every other branching row choose one incoming child and omit other positive coefficients. A tree component with l leaves yields l disjoint paths; an attached-cycle component with l≥1 also yields l paths after one cycle edge is replaced by the external child. A component with no leaves is a pure cycle, kept. For such a pure cycle each unary bound has diagonal≥2 (including marked B since a<D/2), so the even unit subtraction loses at most a factor 1/4; odd sign increases it. Thus pure cycle penalty≥3/4.

## 3. Rank and determinant product

The rank argument is valid for the new nonstrict matched row, since it depends only on the balanced relation A h=D times an integer vector. For any prime p|D, call a role exceptional if its h divisible by the full p-power in D, and denote the number E_p. A component with a nonexceptional role has a nonzero mod-p right kernel vector by dividing its restricted h vector by the minimum p-valuation. Every nonexceptional leaf row is zero mod p, since it only has its matched diagonal and h not divisible by the full power. Thus mod-p deficiency in that component at least the larger of nonexceptional leaf count and indicator of a nonexceptional role. The augmented cyclic quotient implies deficiency of A mod p at most two (augmenting with the residual column gives deficiency at most one). Charge any exceptional leaves or entirely exceptional components to at most E_p exceptional roles, obtaining t+c≤b=2+min_p E_p for the paid paths and pure cycles.

Put P=∏small h (ordinary ones harmless). Assign baseline 2D/a to marked B and 2D/h to all small roles h. B loses at most factor2 (intercept D/a); every terminal loses at most factor2; every other unary row contributes baseline times 1−h_child/(2D). Selected child roles distinct; the product is no smaller than product over all roles. Group B alone yields ≥1/2; others total D+a≤3D/2 yields ≥1/4 by elementary product inequality. Pure cycle factors ≥3/4. Since t+c≤b,

L ≥ (2D)^s/(16 a P 2^b).

No altered graph feasibility needed. Divide by R1≤D^4(2d−1)^(d−2), using s=d+2:

L/R1 ≥ (1+δ)^(D−k−2)/(a P 2^b), δ=(2k+1)/(2D−2k−1)≥k/D.

At D≥49152k let n=floor((D−k−2)/k). For j=0,…,4, (n−j)δ≥1−(j+2+2/k)k/D≥999/1000. First six binomial terms give

(1+δ)^n ≥ Σ_(i=0)^5 (999/1000)^i/i! =108558386650003333/40000000000000000 >27/10.

Hence L/R1 > (27/10)^k/(a P 2^b).

## 4. Partition into three exhaustive cases

### A. Complementary pair present

If a occurs (include an ordinary role when a=1), remaining extra units partition k, so P≤a·2^k and b≤2+floor(k/8). The latter follows because a and B units, and a full prime-power divisor≥9 exists (D>840), consuming≥8 extra units per exceptional role. At D≥2(k+1)² the preceding universal complementary theorem already excludes this case for k≥57. Otherwise a<(k+1)², so

L/R1 > (27/10)^k/[(k+1)^4·2^(9k/8+2)]>1.

The exact k1024 base raised to eighth power is checked in source; per-increment comparison follows because (27/10)^8>2^9((k+2)/(k+1))^32 at k1024 and the right factor decreases.

### B. No a, but a nontrivial multiple h0=qa among small roles

Then h0≥2a, remaining excess a+k−1 gives a≤k and all other small excess≤k−a. P≤h0·2^(a+k−h0)≤2^k because h0≤2^((q−1)a). Rank b≤3+floor(k/8), charging the one selected h0 plus each other exceptional's ≥8 units. Hence

L/R1 > (27/10)^k/[k·2^(9k/8+3)]>1.

Again exact base and monotonic increments are verified.

### C. No small numerator multiple of a

The modular nonzero-residue theorem gives: for each small role h, write c=a⁻¹h mod D, ac=qD+h, g=gcd(q,a)<a, g|h. Among shifted r∈(0,a) with nonzero z=rq mod a, at most 2ah/D are covered by B_h. Fully-contained sets have z=0 on their covered points. The total sum h of spilling roles is ≤6k by spill and gcd budgets. Therefore the union of all nonzero-map contributions covers at most 12ak/D residues.

For every distinct g include zero-map divisor event E_g={r modulo a : a/g divides r}, comprising residue0 and all z=0 points. Distinct g≥2 take total excess≤a+k−1 because g divides their source h, and number N≤sqrt(2(a+k)). Include g=1 at most once. Suppose a≥k/4; since k≥1024, a≥256 and

Σ_g g/a ≤ (a+k+N)/a ≤5+sqrt(10/a)<6.

The CRT positive-association argument gives uncovered fraction >4^−6=1/4096. All uncovered residues must be covered by nonzero-map contributions, so a/4096<12ak/D, yielding D<49152k, contradiction. Thus a<k/4. Total small excess a+k−1<5k/4, so P≤2^(5k/4). Full prime power≥9 allows b≤2+5k/32. Consequently

L/R1 > (27/10)^k/[a·2^(45k/32+2)] > (27/10)^k/[k·2^(45k/32)] >1.

Raise to power32 for exact rational check at k1024; subsequent step ratio greater than one follows from (27/10)^32>2^45((k+1)/k)^32 at k1024. This covers all remaining top profiles, including ones whose carry coverage cannot be reduced to the symbolic families at linear denominator. The weighted theorem does not require such a reduction.

## 5. Exact local regression and limitation

Independent deterministic arithmetic for 2,400 random marked rows, 8,436 excluded small-strict conditions, 1,159 marked rows not strict B, 4,800 cycle-product calculations (2,400 containing marked B), and 4,800 attached-cut comparisons all pass exactly. The nonstrict marked witness and exact binomial/base/step checks appear below. These are local synthetic row and factor controls, not asserted full feasible relation matrices. The proof relies on primitive-related strict witness and positive-class rejection properties of the stated model. No conclusion outside its scope.

### replay.py

SHA-256: `ca58ccfc7d530131c465ccd7071dc345c5d29b7a6c0a93d8a3c1d6afc30da213`

```python
import math,random,json,collections
from fractions import Fraction as F
from math import factorial
rng=random.Random(13495152);S=collections.Counter();w=None
C=49152;K=1024
assert F(10,256)<1 and 12*4**6==C
assert sum(F(999,1000)**j/factorial(j) for j in range(6))>F(27,10)
assert F(7,49152)<F(1,1000)
assert F(27,10)**(32*K)>2**(45*K)*K**32
assert F(27,10)**32>2**45*F(K+1,K)**32
assert F(27,10)**(8*K)>2**(9*K+16)*(K+1)**32
assert F(27,10)**8>2**9*F(K+2,K+1)**32
assert F(27,10)**(8*K)>2**(9*K+24)*K**8
assert F(27,10)**8>2**9*F(K+1,K)**8
for j in range(2400):
 D=rng.randrange(100,2000);a=rng.randrange(2,D//2);B=D-a
 h=[rng.randrange(1,D//2+1) for _ in range(rng.randrange(1,7))]
 N=[rng.randrange(0,100) for _ in h];W=(D+sum(i*v for i,v in zip(h,N))+a-1)//a
 assert (-2*B)%D-(D-B)==a
 assert all((-2*i)%D-(D-i)==-i for i in h)
 assert a*W>=D+sum(i*v for i,v in zip(h,N))
 for i,(v,m) in enumerate(zip(N,h)):
  assert m*v<=a*W+sum((D-u)*n for l,(u,n) in enumerate(zip(h,N)) if l!=i)
  S['small_strict_excluded']+=1
 if B*W<=sum((D-i)*v for i,v in zip(h,N)):
  S['marked_not_strict_B']+=1
  if w is None:w=dict(D=D,a=a,B=B,h=h,N=N,W=W)
 S['marked_rows']+=1
 for use_B in [False,True]:
  n=rng.randrange(2,8);cy=[rng.randrange(1,D//2+1) for _ in range(n)]
  if use_B:cy[rng.randrange(n)]=B
  def u(i):return F(D,a if i==B else i)
  def sl(i,h):return F(h,a) if i==B else F(D-h,i)
  slopes=[sl(i,h) for i,h in zip(cy,cy[1:]+cy[:1])]
  assert math.prod(slopes)>=1
  Wc=[rng.randrange(1,9) for _ in cy]
  A=[u(i) for i in cy]
  P=math.prod(Ai+si*wi for Ai,si,wi in zip(A,slopes,Wc))+(-1)**(n-1)*math.prod(Wc)
  unit=math.prod(Ai+si for Ai,si in zip(A,slopes))
  assert P>=F(3,4)*unit
  # Any cut row with a retained external incoming edge, not part of cycle.
  r=rng.randrange(n);ext=rng.randrange(1,D//2+1);we=rng.randrange(1,9)
  A[r]+=sl(cy[r],ext)*we
  P=math.prod(Ai+si*wi for Ai,si,wi in zip(A,slopes,Wc))+(-1)**(n-1)*math.prod(Wc)
  A[r]=u(cy[r])+sl(cy[r],ext)
  path=A[r]*math.prod(Ai+si for i,(Ai,si) in enumerate(zip(A,slopes)) if i!=r)
  assert P>=path
  S['cycle_checks']+=1;S['attached_cut_checks']+=1;S['B_cycle_checks']+=use_B
print(json.dumps(dict(stats=dict(S),marked_non_strict_witness=w,binomial=str(sum(F(999,1000)**j/factorial(j) for j in range(6)))),indent=2))

```

### replay_log.json

SHA-256: `ac13275d491b8a3471dd9c2daee2274d3715172ac6447423cbc8e98036705be3`

```json
{
  "stats": {
    "small_strict_excluded": 8436,
    "marked_not_strict_B": 1159,
    "marked_rows": 2400,
    "cycle_checks": 4800,
    "attached_cut_checks": 4800,
    "B_cycle_checks": 2400
  },
  "marked_non_strict_witness": {
    "D": 304,
    "a": 141,
    "B": 163,
    "h": [
      33,
      18,
      78,
      149,
      7
    ],
    "N": [
      78,
      41,
      3,
      38,
      80
    ],
    "W": 72
  },
  "binomial": "108558386650003333/40000000000000000"
}

```

## Next falsifiable question

Can the same universal marked-row mechanism and residue-event budget extend the linear determinant cutoff from H=2D to every admissible lower numerator sum, rather than handling each deficit separately?

Evidence required: exact generalized carry-overlap and rank allowances at H=2D−r, a replacement when B and a no longer form a complete complementary cover, and determinant comparison uniform in r and k. Next action: derive the unique-large-unit and shifted coverage budget for r>0, then determine whether the positive class j=2 row still supplies an exhaustive graph reduction and whether a P bound remains viable.


## Related proof dependencies

[Near-linear carry](near-linear-carry-and-linear-obstruction.md), [constructed-family obstruction](constructed-carry-weighted-obstruction.md), [quadratic all-top cutoff](universal-top-quadratic-cutoff.md).

Root review: exact construction / modular and weighted control replays checked; scalar threshold inequalities independently reconstructed. Scope remains the explicitly stated carry or sparse matrix model, not a global optimization result.
