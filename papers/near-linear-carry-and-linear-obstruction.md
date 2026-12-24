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
