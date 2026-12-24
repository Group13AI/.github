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
