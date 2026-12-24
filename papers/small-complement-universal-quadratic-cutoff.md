# A quadratic denominator cutoff for every small complementary slack k ≥ 44

**Group 13 mathematical research grid.** In the same sparse integral relation-atom model (primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows), write D=d+k, s=d+2. Assume top numerator sum 2D, complementary units a,B=D−a with 1≤a≤max extra≤k+1, and extras satisfying Σ(m−1)=k, remaining roles ordinary ones. For every integer k≥44 and D≥max(50k,(k+1)(k+2)), the determinant strictly exceeds the explicit earlier parameter-one reference R1=D d(d+1)²(2d−1)^(d−2). No inverse-admissibility assumption is required. This complements, but does not subsume, the generic linear cutoff. Noncomplementary profiles, low tops, smaller k or D, generic inverse failures and dense support remain outside scope.

## 1. Automatic inverse safety and strict matching

The weak roles are all extras and the small complement a if a>1; if a=1 it is an ordinary one. Let H denote any weak numerator. Weak-weak and weak-ordinary pairs sum≤D. A strict weak witness cannot overlap another strict weak or ordinary witness. For the strong B role use signed inverse B class, whose numerator is −1 at B and g_h=(h a⁻¹ mod D) at the other roles. Since gcd(a,D)=1, write g_h=(h+uD)/a with integer 0≤u<a. At the asserted cutoff,

g_h≤((a−1)D+h)/a≤D−h,   ag_h≥h,

because D≥(a+1)h. Also (D−a)g_h≥D−h: if g_h=1 then h=a and equality, otherwise g_h≥2 and D≥2a. Thus every outside coefficient is upper-safe and parent-safe. The signed class is not in the primitive box; upper violation is impossible, so a row with B weight W and outside weights N_h satisfies W≥D+Σg_hN_h. This row is strict B since x≤aW/D+(D−a)(W−D)/D<W. No simultaneous strict weak witness h there: hN_h>aW is impossible by ag_h≥h. Strict matching follows and supplies strong B affine row bound D+Σg_hW_h. Ordinary rows are strong D+Σ(D−h)W_h, weak m rows [D+Σ(D−h)W_h]/m, leaves D/gcd(D,h).

## 2. The only subunit slope is paid on every cycle

A weak recipient m may receive B with slope a/m<1. Every other slope≥1. If this edge lies on a cycle, the next recipient v receives m; if v is weak, its slope (D−m)/v≥m/a because D≥m(1+v/a), guaranteed by D≥(k+1)(k+2). For ordinary v the slope D−m also suffices, and for B it is g_m≥m/a. Thus the product of slopes along every cycle is ≥1. This is the same paid-cycle criterion as in the small-complement slack-five theorem; the proof here gives it for all asserted k. Branch cuts retain the needed weak edge when appropriate; a pure weak cycle retains its signed unit-weight minimum product, while attached or strong cycles are cut with their subtraction paid. No altered graph feasibility claim is made.

As in the generic universal theorem, choose the prime minimizing the number of extras divisible by the full prime power in D. Since a and B are units, the budget b=2+min E_p is unchanged. Path/cycle block count t+c≤b. With D≥50k≥2200>840, a full prime-power divisor≥9 exists, hence b≤2+⌊k/8⌋.

## 3. Exact product and threshold

Let P'=a∏m when a>1, and P'=∏m when a=1. Thus P'≤(k+1)2^k. Each weak role m baseline 2D/m; each strong/ordinary baseline 2D. Terminal penalty at most 2 per path, B only (one exceptional strong role) penalty at most 2, and all other unary factors contribute 1−h/(2D) for their distinct child h. Product over all roles ≥1/4 by the two groups of numerator sum D, as in the generic theorem. Every pure weak cycle penalty ≥3/4 because unary diagonal≥D/(k+1)≥2; t+c≤b. Consequently

L≥(2D)^s/(8 P'2^b).

Divide by R1≤D^4(2d−1)^(d−2); with δ=(2k+1)/(2D−2k−1), the ratio is at least 2(1+δ)^(D−k−2)/(P'2^b). The exact binomial bound of the generic theorem applies at D≥50k: (1+δ)^(D−k−2)>(12/5)^k. So

L/R1 > (6/5)^k/[2(k+1)2^⌊k/8⌋].

Denote the last expression q(k). It is >1 for every k=44,…,51 by exact arithmetic. Within a fixed floor(k/8) block it increases by ratio (6/5)(k+1)/(k+2)>1; each +8 multiplies by (6/5)^8(k+1)/(2(k+9))>1 for k≥44. All k≥44 excluded. This particular scalar argument fails at k=43 (q43≈0.900905), a negative control not a counterexample to the theorem at smaller slack. At k48 q48≈1.007613, so checking merely k44 without checking the power-of-two jump would be insufficient.

## 4. Exact regression

Independent deterministic synthetic arithmetic over 55 profiles, 319 signed-inverse safety and 2,058 two-edge compensation checks, exact path/cycle integer-scaled lower values and reference comparisons all match. These are arithmetic controls, not realized feasible relation matrices and not the proof. No runtime or private target inference.

### replay.py

SHA-256: `26a4a9e3d30d4e6a3371085b389129fef219856f05a2a3b8a76d35514791f852`

```python
import random,math,json,collections
from fractions import Fraction as F
def lower(k):return F(6,5)**k/(2*(k+1)*2**(k//8))
assert lower(43)<1 and lower(44)>1 and lower(48)>1
for k in range(44,52):
 assert lower(k)>1
 assert F(6,5)**8*F(k+1,2*(k+9))>1
rng=random.Random(138613)
S=collections.Counter();rows=[]
for k in [44,45,46,47,48,49,50,51,56,64,72]:
 for j in range(5):
  # Deterministic random composition of slack, plus all-twos extreme.
  e=[];r=k
  while r:
   v=1 if j==0 else rng.randint(1,min(r,k//3+1));e.append(v+1);r-=v
  D=max(50*k,(k+1)*(k+2))+1+2*j
  a=next(a for a in range(min(max(e),k+1),0,-1) if math.gcd(a,D)==1)
  B=D-a
  weak=e+[a] if a>1 else e
  h=[B,*weak]+[1]*(D-k+1-len(weak));s=D-k+2
  assert len(h)==s and sum(h)==2*D
  H=set(h);W=set(weak);P=math.prod(weak)
  assert P<=a*2**k
  def g(v):return (v*pow(a,-1,D))%D
  for v in H-{B}:
   assert 1<=g(v)<=D-v and a*g(v)>=v and (D-a)*g(v)>=D-v
   S['inverse_checks']+=1
  for m in W:
   for v in H-{B}:
    # When a weak row m receives B, the next recipient v receives m.
    if v==1:sl=F(D-m)
    else:sl=F(D-m,v)
    assert F(a,m)*sl>=1
    S['two_edge_checks']+=1
   assert F(a,m)*g(m)>=1
   S['two_edge_checks']+=1
  prime_powers=[];n=D;p=2
  while p*p<=n:
   if n%p==0:
    q=1
    while n%p==0:q*=p;n//=p
    prime_powers.append(q)
   p+=1
  if n>1:prime_powers.append(n)
  b=2+min(sum(m%q==0 for m in e) for q in prime_powers);assert b<=2+k//8
  def cost(i,v):
   if v is None:return D*i//math.gcd(i,D) if i in W else D
   if i in W:return 2*D-v
   if i==B:return D+g(v)
   return 2*D-v
  pool=h[:];cycs=[]
  if j%2 and len(weak)>=2:
   # These remain pure weak cycles. Cycles involving B need paid cuts instead.
   c=weak[:2];cycs.append(c)
   for m in c:pool.remove(m)
  rng.shuffle(pool);t=min(b-len(cycs),1+j%2)
  cuts=sorted(rng.sample(range(1,len(pool)),t-1))
  paths=[pool[i:l] for i,l in zip([0,*cuts],[*cuts,len(pool)])]
  factors=[cost(i,v) for path in paths for i,v in zip(path,(*path[1:],None))]
  factors += [math.prod(cost(i,v) for i,v in zip(c,c[1:]+c[:1]))+(-1)**(len(c)-1)*math.prod(c) for c in cycs]
  L=math.prod(pow(v,n) for v,n in collections.Counter(factors).items())
  assert len(paths)+len(cycs)<=b and L*8*2**b>=(2*D)**s
  d=D-k;R=D*d*(d+1)**2*(2*d-1)**(d-2);assert L>R*P
  S['fixtures']+=1;rows.append(dict(k=k,D=D,a=a,extras=e,b=b,paths=t,cycles=len(cycs)))
print(json.dumps(dict(ratio43=str(lower(43)),ratio44=str(lower(44)),ratio48=str(lower(48)),stats=dict(S),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `4eedb35964971cfc349b9a16381b0efad2a71fc9a819b642031466e785eed4e5`

```json
{
  "ratio43": "11278823517149400619739026292736/12505552149377763271331787109375",
  "ratio44": "30076862712398401652637403447296/28421709430404007434844970703125",
  "ratio48": "175408263338707478438181336904630272/174082970261224545538425445556640625",
  "stats": {
    "inverse_checks": 319,
    "two_edge_checks": 2058,
    "fixtures": 55
  },
  "rows": [
    {
      "k": 44,
      "D": 2201,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 44,
      "D": 2203,
      "a": 15,
      "extras": [
        14,
        3,
        15,
        11,
        6
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 44,
      "D": 2205,
      "a": 13,
      "extras": [
        15,
        14,
        11,
        3,
        3,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 44,
      "D": 2207,
      "a": 16,
      "extras": [
        5,
        16,
        12,
        7,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 44,
      "D": 2209,
      "a": 13,
      "extras": [
        10,
        5,
        13,
        13,
        4,
        3,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 45,
      "D": 2251,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 45,
      "D": 2253,
      "a": 11,
      "extras": [
        11,
        9,
        6,
        10,
        9,
        5,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 45,
      "D": 2255,
      "a": 16,
      "extras": [
        6,
        3,
        13,
        6,
        4,
        3,
        16,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 45,
      "D": 2257,
      "a": 17,
      "extras": [
        13,
        10,
        17,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 45,
      "D": 2259,
      "a": 16,
      "extras": [
        16,
        3,
        5,
        8,
        3,
        13,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 46,
      "D": 2301,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 46,
      "D": 2303,
      "a": 17,
      "extras": [
        10,
        17,
        2,
        13,
        3,
        4,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 46,
      "D": 2305,
      "a": 14,
      "extras": [
        8,
        10,
        15,
        7,
        8,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 46,
      "D": 2307,
      "a": 14,
      "extras": [
        11,
        14,
        10,
        15
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 46,
      "D": 2309,
      "a": 16,
      "extras": [
        8,
        8,
        9,
        2,
        16,
        7,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 47,
      "D": 2353,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 47,
      "D": 2355,
      "a": 17,
      "extras": [
        2,
        14,
        7,
        17,
        8,
        4,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 47,
      "D": 2357,
      "a": 15,
      "extras": [
        6,
        7,
        15,
        14,
        4,
        4,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 47,
      "D": 2359,
      "a": 15,
      "extras": [
        15,
        9,
        10,
        15,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 47,
      "D": 2361,
      "a": 11,
      "extras": [
        2,
        7,
        7,
        12,
        4,
        9,
        2,
        11,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 48,
      "D": 2451,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 48,
      "D": 2453,
      "a": 17,
      "extras": [
        14,
        17,
        9,
        11,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 48,
      "D": 2455,
      "a": 17,
      "extras": [
        10,
        6,
        5,
        10,
        4,
        17,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 48,
      "D": 2457,
      "a": 17,
      "extras": [
        13,
        14,
        7,
        18
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 48,
      "D": 2459,
      "a": 18,
      "extras": [
        18,
        9,
        13,
        9,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 49,
      "D": 2551,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 49,
      "D": 2553,
      "a": 17,
      "extras": [
        11,
        18,
        7,
        9,
        6,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 49,
      "D": 2555,
      "a": 18,
      "extras": [
        5,
        18,
        7,
        10,
        10,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 49,
      "D": 2557,
      "a": 16,
      "extras": [
        9,
        16,
        9,
        7,
        13
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 49,
      "D": 2559,
      "a": 17,
      "extras": [
        13,
        18,
        7,
        4,
        12
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 50,
      "D": 2653,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 50,
      "D": 2655,
      "a": 17,
      "extras": [
        18,
        7,
        6,
        18,
        5,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 50,
      "D": 2657,
      "a": 12,
      "extras": [
        6,
        4,
        12,
        3,
        8,
        6,
        5,
        11,
        2,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 50,
      "D": 2659,
      "a": 18,
      "extras": [
        18,
        18,
        2,
        8,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 50,
      "D": 2661,
      "a": 14,
      "extras": [
        10,
        6,
        15,
        4,
        2,
        10,
        6,
        2,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 51,
      "D": 2757,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 51,
      "D": 2759,
      "a": 19,
      "extras": [
        12,
        12,
        9,
        4,
        19
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 51,
      "D": 2761,
      "a": 15,
      "extras": [
        7,
        14,
        15,
        12,
        2,
        2,
        3,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 51,
      "D": 2763,
      "a": 17,
      "extras": [
        18,
        11,
        11,
        8,
        7,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 51,
      "D": 2765,
      "a": 16,
      "extras": [
        16,
        8,
        6,
        5,
        13,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 56,
      "D": 3307,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "k": 56,
      "D": 3309,
      "a": 16,
      "extras": [
        11,
        7,
        6,
        6,
        9,
        16,
        3,
        2,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 56,
      "D": 3311,
      "a": 19,
      "extras": [
        17,
        2,
        14,
        19,
        4,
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
      "k": 56,
      "D": 3313,
      "a": 17,
      "extras": [
        15,
        16,
        4,
        9,
        17
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 56,
      "D": 3315,
      "a": 19,
      "extras": [
        6,
        9,
        19,
        2,
        17,
        5,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 4291,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "D": 4293,
      "a": 20,
      "extras": [
        4,
        16,
        18,
        21,
        9,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 64,
      "D": 4295,
      "a": 14,
      "extras": [
        13,
        14,
        9,
        13,
        13,
        5,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 4297,
      "a": 22,
      "extras": [
        22,
        18,
        14,
        12,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 64,
      "D": 4299,
      "a": 20,
      "extras": [
        20,
        17,
        13,
        8,
        7,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 5403,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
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
      "D": 5405,
      "a": 24,
      "extras": [
        11,
        24,
        9,
        4,
        22,
        3,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 72,
      "D": 5407,
      "a": 24,
      "extras": [
        17,
        13,
        5,
        24,
        12,
        5,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 5409,
      "a": 22,
      "extras": [
        11,
        14,
        22,
        9,
        6,
        2,
        3,
        5,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 72,
      "D": 5411,
      "a": 24,
      "extras": [
        13,
        19,
        24,
        5,
        2,
        10,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    }
  ]
}

```

## Next falsifiable question

Can the generic safe-inverse condition be removed asymptotically by an exact signed-class bound on at least one of the failing complementary roles?

Evidence required: a uniform lower product inequality for every failing inverse residue, explicit k,D cutoff and counterexamples if any; no unproved extrapolation from fixed slack. Next action: classify a failure by r=m H⁻¹ mod D<m, derive the affine marked-row lower bound from the alternate signed class and compare its numerator and slope to the generic factors.
