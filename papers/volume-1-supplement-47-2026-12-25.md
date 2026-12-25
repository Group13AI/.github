# Group 13 Mathematical Research Collection — Volume I supplement XLVII

**December 25, 2026 · One additional working paper · Group 13 collective credit**

[Exact sharp-boundary weighted obstruction for slacks 8–63](sharp-boundary-weighted-k8-63.md) · verified commit `fed987c2ccd972a5fb17a84c115f4dbf49de3fca`

---

# Exact sharp-boundary weighted obstruction for slacks 8–63

**Group 13 collective credit · Working paper · December 25, 2026.** In the stipulated sparse relation-atom model, let actual slack be an integer 8≤k≤63, D=4k−1, d=D−k, s=d+2. Let A be a nonsingular nonnegative integer s×s matrix with at most two nonzero entries per column; let f_i=(D−h_i)/D with 1≤h_i<D and least common denominator D; let x=Af be integral. Assume x is primitive in Λ=A(Z^s+Zf) (its componentwise box contains only 0 and x), and Z^s/Λ cyclic. Assume the admissible numerator height H=Σh_i≤2D. Then

|det A| > R1 = D d (d+1)^2 (2d−1)^(d−2).

This covers every admissible height at **this denominator only**, not every intervening or larger D, arbitrary column support, actual matrix existence, or unrestricted optimum. It strengthens the fixed-boundary large-role dichotomy by excluding the unique-large-unit branch with an independently written exact finite verifier.

## 1. Carry and effective slack

For j=2,…,D−1, the integer vector λ_j with coordinates (−j h_i mod D) represents a nonzero class distinct from f in Aλ_j/D. If every coordinate λ_j≤D−h_i, then the nonnegative matrix A puts this distinct lattice vector in the primitive x-box. Hence some coordinate exceeds D−h_i. This is equivalent to a strict carry at t=j−1: t h_i mod D>D−h_i. A numerator h contributes exactly h−gcd(h,D) such times. Consequently H≥D+s−2=2D−k, and q=H−2D+k lies in [0,k]. The overlap budget is q−Σ(gcd(h,D)−1). Actual support remains s even at q<k.

By [the proved sharp-boundary structural reduction](sharp-boundary-complete-structural-reduction.md), either h=(3k−1,2k,1,…,1), with q=k, or a single large unit B=D−a>D/2 occurs, where all other h≤D/2. The first case is already excluded by [the sharp two-large weighted obstruction](sharp-two-large-weighted-obstruction.md). We prove the second. All below use actual d and s; q affects only allowed numerator excess.

## 2. Three justified row gates

Every small role h has a strict witness row A_ih>x_i, since otherwise its corresponding column would be a nonzero lattice point in the primitive box, different from x by invertibility and fractional f. In such a row h A_ih≥D+Σ_{v≠h}(D−v)A_iv. Two small roles cannot both be strict in one row because their h sum≤D. Thus their s−1 strict rows are distinct.

**Negative signed B gate.** For 1≤t≤a define g_h=t h a^(−1) mod D. Suppose g_h≤D−h and a g_h≥t h for every small role. The signed vector λ with λ_B=−t and λ_h=g_h lies in the lattice-coordinate congruence class, and λ≤D−h coordinatewise. It cannot yield an x-box point (invertibility excludes 0 and x), so some row has negative image: t A_iB≥D+Σg_h A_ih. This row cannot be strict for any small h: that requires h A_ih≥D+a A_iB+…, inconsistent with the marked inequality and a g_h≥t h. Match B to the remaining row, whether or not it is itself strict there. The matched B scale is t and its child coefficient is g_h; small row scale h and child coefficient D−v.

**Both-safe complement.** Suppose small a is present, and all other small extras are strictly less than a. Put H=a,K=B. For each of H,K compute the signed coefficient −1 in that role and outside residues g_v=−v H^(−1) mod D (respectively for K). If g_v≤D−v for every outside role, box rejection in a negative row gives A_iH≥D+Σg_v A_iv. Since H g_v is a positive integer congruent −v, H g_v≥D−v; this is strict H, and the two marked strict rows are disjoint since H+K=D. Each marked row scale 1, child coefficient g_v, remaining scales equal to small numerators.

**Near complement.** If a occurs, extras<a and K is direct-safe, take a distinct positive residue class j=2,…,D−1 with δ_H=(-jH mod D)−(D−H)=t>0 and w_v=−δ_v≥t, H w_v≥t(D−v) outside H. The nonnegative fractional class must be upper rejected, giving t A_iH≥D+Σ w_v A_iv. Since t≤H−1, this is strict H, disjoint from K's strict row and all extra strict rows. H scale t and coefficient w; K direct-safe scale 1.

These gates apply to actual heights without an assumption q=k. The signed B gate includes t=a (the usual second positive-class inequality is an equivalent marked bound).

## 3. Exact child-product and rank

Matched columns have their selected nonzero diagonal and at most one offdiagonal, giving a directed functional graph j→i when column j has another positive entry in row i. For row scales m_i and nonnegative affine child coefficients c_ij, A_ii≥(D+Σ c_ij A_ij)/m_i. Every cycle has product of slopes≥1: small-to-small slopes ≥1; a cycle involving signed B has product at least that of the previous t=a mark (telescoping to factors (D−h)/h≥1); in the complement gates individual slopes≥1 because extras<a, g≥1, and w≥t.

For an even directed cycle, expanding the factor ∏(I_i+u_i W_i)−∏W_i has nonnegative coefficients since ∏u_i≥1. Its lower bound at integer positive weights W_i≥1 is the unit-weight expression, likewise an odd cycle adds rather than subtracts. At any selected row r one can pay a cycle cut because
∏(I_i+u_i)−1≥I_r∏_{i≠r}(I_i+u_i),
as u_r∏_{i≠r}(I_i+u_i)≥∏u_i≥1. With an attached cycle retain one external child at r; with a pure cycle use bare intercept D/m_r (not a stronger leaf congruence). At other rows retain at most one child. This leaves disjoint paths without claiming the changed graph is feasible.

For each prime p dividing D, let E_p count h divisible by the full power p^e||D. In a weak component with a nonexceptional role, dividing its restricted h vector by the minimum p-valuation (<e) produces a nonzero mod-p null vector, since A h divisible by D. Every nonexceptional original leaf gives a zero row mod p: its only diagonal times h is divisible by D. Thus rank deficiency is at least the larger of nonexceptional leaves and the indicator of a nonexceptional component. The cyclic augmented quotient makes deficiency of [A|x] at most one mod p, hence deficiency of A at most two. Each exceptional leaf or entirely exceptional component charges at most one distinct exceptional role. Therefore the disjoint path count r≤b=2+min_p E_p.

Multiply all retained affine factors. A no-child row contributes bare D/m_i; ordinary child h baseline 2D−h; a marked/strong row with coefficients c has ratio at least F(c)=min(1,min_h (D+c_h)/(2D−h)) even if no child retained. Each child occurs at most once, exactly r omitted. Each omitted baseline ≤T=2D−1. Since D/T<1, replacing r by b is conservative. Hence

|det A|≥ [∏_all h(2D−h)](D/T)^b [∏_exceptional F(c)] / [∏_rows m_i].

All comparisons below use exact rational arithmetic.

## 4. Exhaustive finite certificates

For k=8,…,12, enumerate every partition of a+q−1, all q≤k, convert parts to small nonordinary h=part+1, require h≤D/2 and support fit, fill ones. Check original strict carry masks directly. Evaluate the three refined gates for every cover, with no reliance on inherited coarse weighted comparisons. All 577,686 fitting partitions give 14,965 covers; 14,834 pass signed B and 131 pass complement alternatives in the independent root checker. Gate order can produce different sufficient route counts without changing coverage. No residual.

For k=13,…,63, a compressed certificate replaces repeated multiplicities. Define W(h)=hT/(2D−h); W(1)=1, and concavity of log W (second derivative −1/h²+1/(2D−h)²≤0) gives W(h)≤W(2)^(h−1) for h≤D/2. Let ρ=W(2). This is additionally checked by exact rational powers.

If a=1, an ordinary role necessarily occurs: small excess q≤k and there are 3k small roles, so no noncomplement case is possible.

* Complementary: reserve an a, choose maximum extra M (M=1 if no nonordinary extras); remaining excess e≤k−M+1. There are d extra positions. ∏W(extras)≤W(M)ρ^e; b≤2+min_P(floor(e/(P−1))+1_{P|M}), where P ranges over full prime powers dividing D. The common unmarked base C=T^d(2D−a)(2D−B)(D/T)^b/[W(M)ρ^e]. Test signed B with scale a t, or alternatives with scale 1 or t and both row factors, over every possible type, not merely types in a given actual profile.

* Parametric noncomplement: reserve a small multiple h0=ja, j≥2. Other excess e≤a+k−h0. With analogous b and baseline divided by W(h0)ρ^e, test signed B scale t uniformly over h0 and all other allowable types up to min(D/2,e+1), excluding a. This includes every actual remainder multiplicity.

* Generic: no multiple a. Let L be distinct nonordinary small types. The union of their masks on times missed by B covers all a−1 such times. Cost Σ(h−1)≤a+k−1, and charge Σ(h−1−|M_h|)≤k, since the original profile's sum of individual mask sizes is at least a−1, and charges nonnegative for all types. Distinct sets can only lower costs. Deduplicate by selected set, branch on an uncovered time and every affordable covering type, then fill all affordable supersets when fully covered. Any actual target L supplies at least one candidate at each branch, so this enumerates all necessary distinct sets. Duplicate excess e≤a+k−1−Σ_L(h−1), product ≤∏_L W(h)ρ^e. For each full prime power P, exceptional duplicate count bounded by the remaining excess divided by cheapest exceptional type cost in L (zero if none). Signed B gate tested for every type in {1}∪L. Counts may include relaxed profiles, which is conservative for exclusion.

The independent root checker, using original t masks, direct signed class multiplier enumeration, independent prime-power factorization, cover-first branching and superset expansion, passed all of the following family checks:

| k | complementary families | parametric families | generic distinct sets | residual |
|---|---:|---:|---:|---:|
|13–20|3772|226|22|0|
|21–31|12083|584|45|0|
|32–40|19306|757|75|0|
|41–63|106119|3206|507|0|

The earlier team replays for k21–63 agree exactly on complementary, parametric and generic counts. At k13–20 the earlier team used full multiplicity enumeration (309,046 distinct covers), not compressed family counts; the two reductions separately cover the same necessary branch. These are not actual matrix evaluations. At all admissible heights the bound uses actual k,d,s while the relaxed budgets include every q≤k. No residual fell through all gates.

## 5. Reproduction

Run the exact Python checker as `python check.py 8 12` and `python check.py 13 63`. No external libraries. All data are generated mathematically; the checks and symbolic reductions are both necessary for scope.

### check.py
SHA-256: `8ba82680859dada13d05087ca03b7f354391914d90fbbfca211b4f0727017408`

```python
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import gcd,prod
import json,sys
def powers(D):
 n=D; ans=[];p=2
 while p*p<=n:
  if n%p==0:
   a=1
   while n%p==0:a*=p;n//=p
   ans.append(a)
  p+=1
 return ans+([n] if n>1 else [])
def partitions(n,lo=1):
 if n==0:yield ();return
 for i in range(lo,n+1):
  for t in partitions(n-i,i):yield (i,)+t
def verify(k):
 D=4*k-1;d=D-k;s=d+2;T=2*D-1;P=powers(D);R=D*d*(d+1)**2*(2*d-1)**(d-2);rho=F(2*T,T-1)
 masks={h:sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(1,D)}
 target=(1<<(D-1))-2
 def W(h):return F(h*T,2*D-h)
 assert all(W(h)<=rho**(h-1) for h in range(1,D//2+1))
 def factor(G):return min([F(1)]+[F(D+g,2*D-h) for h,g in G.items()])
 def marked(B,Q,C,scale):
  a=D-B
  for j in range(1,D):
   t=(-j*B)%D
   # choose negative representative, not positive small one
   t=D-t
   if not 1<=t<=a:continue
   G={h:(-j*h)%D for h in Q}
   if all(g<=D-h and a*g>=t*h for h,g in G.items()) and C*factor(G)>R*t*scale:return True
  return False
 def alt(B,Q,C,scale):
  a=D-B
  if a<=max(Q,default=0):return False
  for H,K in ((a,B),(B,a)):
   G={h:(-h*pow(K,-1,D))%D for h in Q|{H}}
   if any(g>D-h for h,g in G.items()):continue
   G2={h:(-h*pow(H,-1,D))%D for h in Q|{K}}
   if all(g<=D-h for h,g in G2.items()) and C*factor(G)*factor(G2)>R*scale:return True
   for j in range(2,D):
    t=(-j*H)%D-(D-H)
    if t<=0:continue
    G2={h:(D-h)-(-j*h)%D for h in Q|{K}}
    if all(w>=t and H*w>=t*(D-h) for h,w in G2.items()) and C*factor(G)*factor(G2)>R*t*scale:return True
  return False
 stats=Counter();bad=[]
 for a in range(1,D//2+1):
  if gcd(a,D)!=1:continue
  B=D-a
  if k<=12:
   for q in range(k+1):
    for part in partitions(a+q-1):
     h=[v+1 for v in part]
     if len(h)>s-1 or any(v>D//2 for v in h):continue
     h +=[1]*(s-1-len(h));cm=masks[B]
     for v in set(h):cm|=masks[v]
     stats['partitions']+=1
     if cm!=target:continue
     b=2+min(sum(v%p==0 for v in h) for p in P);C=F(prod(2*D-v for v in [B,*h]))*F(D,T)**b
     mark=marked(B,set(h),C,prod(h))
     if mark:stats['signed']+=1;continue
     if a in h:
      E=h.copy();E.remove(a)
      if alt(B,set(E),C,prod(E)):stats['alt']+=1;continue
     bad.append((a,q,h));stats['residual']+=1
   continue
  # complementary and parametric families, worst-case duplicate excess
  for M in range(1,k+2):
   e=k-M+1;b=2+min(e//(p-1)+(M%p==0) for p in P)
   C=F(T**d*(2*D-a)*(2*D-B))*F(D,T)**b/(W(M)*rho**e)
   stats['comp']+=1
   if not (marked(B,{a,*range(1,M+1)},C,a) or alt(B,set(range(1,M+1)),C,1)):bad.append(('comp',a,M));stats['residual']+=1
  if a==1:continue
  for h0 in range(2*a,min(D//2,a+k)+1,a):
   e=a+k-h0;b=2+min(e//(p-1)+(h0%p==0) for p in P)
   C=F(T**(d+1)*(2*D-B))*F(D,T)**b/(W(h0)*rho**e)
   stats['param']+=1
   if not marked(B,{h0,*range(1,min(D//2,e+1)+1)}-{a},C,1):bad.append(('param',a,h0));stats['residual']+=1
  # Generic distinguishable values: independently perform target coverage recursion.
  need=target&~masks[B]
  candidates=[h for h in range(2,D//2+1) if h%a and h-1<=a+k-1]
  mm={h:masks[h]&need for h in candidates};charge={h:h-1-mm[h].bit_count() for h in candidates}
  seen=set();tested=set()
  def fill(L,last,cost,spend,coverage):
   if L not in tested:
    tested.add(L);stats['generic']+=1;e=a+k-1-cost
    b=2+min(sum(h%p==0 for h in L)+(e//min(h-1 for h in L if h%p==0) if any(h%p==0 for h in L) else 0) for p in P)
    C=F(T**(d+1)*(2*D-B))*F(D,T)**b/(prod(W(h) for h in L)*rho**e)
    if not marked(B,{1,*L},C,1):bad.append(('generic',a,sorted(L)));stats['residual']+=1
   for h in candidates:
    if h>last and h not in L and cost+h-1<=a+k-1 and spend+charge[h]<=k:fill(L|{h},h,cost+h-1,spend+charge[h],coverage|mm[h])
  def cover(L,cost,spend,coverage):
   if L in seen:return
   seen.add(L)
   rem=need&~coverage
   if not rem:fill(L,0,cost,spend,coverage);return
   if rem.bit_count()>a+k-1-cost:return
   available=[h for h in candidates if h not in L and cost+h-1<=a+k-1 and spend+charge[h]<=k]
   choices=min(([h for h in available if mm[h]>>t&1] for t in range(1,D-1) if rem>>t&1),key=len)
   for h in choices:cover(L|{h},cost+h-1,spend+charge[h],coverage|mm[h])
  cover(frozenset(),0,0,0)
  stats['cover_states']+=len(seen)
 assert not bad,(k,bad[:5])
 return dict(stats)
lo,hi=map(int,sys.argv[1:3])
out={}
for k in range(lo,hi+1):
 out[k]=verify(k);print(k,out[k],flush=True)
print(json.dumps(out,sort_keys=True),flush=True)

```

### small.log
SHA-256: `2258d4af3efafc7382ebe6e2ce0b6d403dc259e11b0fb87053b58c6a4c25738b`

```text
8 {'partitions': 17320, 'signed': 1027, 'alt': 39}
9 {'partitions': 26207, 'signed': 1214, 'alt': 23}
10 {'partitions': 49984, 'signed': 1746, 'alt': 15}
11 {'partitions': 163576, 'signed': 4293, 'alt': 28}
12 {'partitions': 320599, 'signed': 6554, 'alt': 26}
{"8": {"alt": 39, "partitions": 17320, "signed": 1027}, "9": {"alt": 23, "partitions": 26207, "signed": 1214}, "10": {"alt": 15, "partitions": 49984, "signed": 1746}, "11": {"alt": 28, "partitions": 163576, "signed": 4293}, "12": {"alt": 26, "partitions": 320599, "signed": 6554}}

```

### compressed.log
SHA-256: `a90eff82add3e59f4be6e340e9f17fd2c7818c037b40b109730c057f3c17b69d`

```text
13 {'comp': 224, 'param': 15, 'cover_states': 34}
14 {'comp': 300, 'param': 22, 'cover_states': 43, 'generic': 1}
15 {'comp': 464, 'param': 29, 'cover_states': 105, 'generic': 4}
16 {'comp': 306, 'param': 20, 'cover_states': 41}
17 {'comp': 594, 'param': 34, 'cover_states': 120, 'generic': 3}
18 {'comp': 665, 'param': 39, 'cover_states': 171, 'generic': 5}
19 {'comp': 400, 'param': 22, 'cover_states': 45}
20 {'comp': 819, 'param': 45, 'cover_states': 208, 'generic': 9}
21 {'comp': 902, 'param': 48, 'cover_states': 186, 'generic': 4}
22 {'comp': 644, 'param': 35, 'cover_states': 110}
23 {'comp': 864, 'param': 46, 'cover_states': 139, 'generic': 3}
24 {'comp': 900, 'param': 50, 'cover_states': 135, 'generic': 2}
25 {'comp': 780, 'param': 38, 'cover_states': 91}
26 {'comp': 1377, 'param': 64, 'cover_states': 325, 'generic': 9}
27 {'comp': 1484, 'param': 67, 'cover_states': 315, 'generic': 7}
28 {'comp': 1044, 'param': 49, 'cover_states': 156}
29 {'comp': 1320, 'param': 62, 'cover_states': 204, 'generic': 3}
30 {'comp': 1488, 'param': 71, 'cover_states': 264, 'generic': 16}
31 {'comp': 1280, 'param': 54, 'cover_states': 212, 'generic': 1}
32 {'comp': 2079, 'param': 86, 'cover_states': 483, 'generic': 9}
33 {'comp': 2210, 'param': 89, 'cover_states': 425, 'generic': 4}
34 {'comp': 1260, 'param': 52, 'cover_states': 146}
35 {'comp': 2484, 'param': 95, 'cover_states': 516, 'generic': 21}
36 {'comp': 2220, 'param': 95, 'cover_states': 434, 'generic': 16}
37 {'comp': 1596, 'param': 60, 'cover_states': 211}
38 {'comp': 2925, 'param': 107, 'cover_states': 629, 'generic': 21}
39 {'comp': 2400, 'param': 93, 'cover_states': 360, 'generic': 4}
40 {'comp': 2132, 'param': 80, 'cover_states': 345}
41 {'comp': 3402, 'param': 118, 'cover_states': 704, 'generic': 27}
42 {'comp': 3569, 'param': 125, 'cover_states': 779, 'generic': 16}
43 {'comp': 2376, 'param': 82, 'cover_states': 305}
44 {'comp': 2700, 'param': 98, 'cover_states': 397, 'generic': 9}
45 {'comp': 4094, 'param': 136, 'cover_states': 873, 'generic': 35}
46 {'comp': 2820, 'param': 94, 'cover_states': 427}
47 {'comp': 3840, 'param': 129, 'cover_states': 725, 'generic': 21}
48 {'comp': 4655, 'param': 149, 'cover_states': 1006, 'generic': 16}
49 {'comp': 2400, 'param': 79, 'cover_states': 284}
50 {'comp': 5049, 'param': 156, 'cover_states': 1153, 'generic': 48}
51 {'comp': 4368, 'param': 142, 'cover_states': 731, 'generic': 36}
52 {'comp': 3498, 'param': 109, 'cover_states': 472}
53 {'comp': 5670, 'param': 165, 'cover_states': 1217, 'generic': 21}
54 {'comp': 4620, 'param': 144, 'cover_states': 758, 'generic': 16}
55 {'comp': 4032, 'param': 117, 'cover_states': 647}
56 {'comp': 6327, 'param': 182, 'cover_states': 1475, 'generic': 48}
57 {'comp': 6554, 'param': 185, 'cover_states': 1443, 'generic': 31}
58 {'comp': 3540, 'param': 102, 'cover_states': 428}
59 {'comp': 5520, 'param': 159, 'cover_states': 872, 'generic': 23}
60 {'comp': 7259, 'param': 200, 'cover_states': 1688, 'generic': 75}
61 {'comp': 5022, 'param': 135, 'cover_states': 693}
62 {'comp': 6804, 'param': 191, 'cover_states': 1390, 'generic': 50}
63 {'comp': 8000, 'param': 209, 'cover_states': 1726, 'generic': 35}
{"13": {"comp": 224, "cover_states": 34, "param": 15}, "14": {"comp": 300, "cover_states": 43, "generic": 1, "param": 22}, "15": {"comp": 464, "cover_states": 105, "generic": 4, "param": 29}, "16": {"comp": 306, "cover_states": 41, "param": 20}, "17": {"comp": 594, "cover_states": 120, "generic": 3, "param": 34}, "18": {"comp": 665, "cover_states": 171, "generic": 5, "param": 39}, "19": {"comp": 400, "cover_states": 45, "param": 22}, "20": {"comp": 819, "cover_states": 208, "generic": 9, "param": 45}, "21": {"comp": 902, "cover_states": 186, "generic": 4, "param": 48}, "22": {"comp": 644, "cover_states": 110, "param": 35}, "23": {"comp": 864, "cover_states": 139, "generic": 3, "param": 46}, "24": {"comp": 900, "cover_states": 135, "generic": 2, "param": 50}, "25": {"comp": 780, "cover_states": 91, "param": 38}, "26": {"comp": 1377, "cover_states": 325, "generic": 9, "param": 64}, "27": {"comp": 1484, "cover_states": 315, "generic": 7, "param": 67}, "28": {"comp": 1044, "cover_states": 156, "param": 49}, "29": {"comp": 1320, "cover_states": 204, "generic": 3, "param": 62}, "30": {"comp": 1488, "cover_states": 264, "generic": 16, "param": 71}, "31": {"comp": 1280, "cover_states": 212, "generic": 1, "param": 54}, "32": {"comp": 2079, "cover_states": 483, "generic": 9, "param": 86}, "33": {"comp": 2210, "cover_states": 425, "generic": 4, "param": 89}, "34": {"comp": 1260, "cover_states": 146, "param": 52}, "35": {"comp": 2484, "cover_states": 516, "generic": 21, "param": 95}, "36": {"comp": 2220, "cover_states": 434, "generic": 16, "param": 95}, "37": {"comp": 1596, "cover_states": 211, "param": 60}, "38": {"comp": 2925, "cover_states": 629, "generic": 21, "param": 107}, "39": {"comp": 2400, "cover_states": 360, "generic": 4, "param": 93}, "40": {"comp": 2132, "cover_states": 345, "param": 80}, "41": {"comp": 3402, "cover_states": 704, "generic": 27, "param": 118}, "42": {"comp": 3569, "cover_states": 779, "generic": 16, "param": 125}, "43": {"comp": 2376, "cover_states": 305, "param": 82}, "44": {"comp": 2700, "cover_states": 397, "generic": 9, "param": 98}, "45": {"comp": 4094, "cover_states": 873, "generic": 35, "param": 136}, "46": {"comp": 2820, "cover_states": 427, "param": 94}, "47": {"comp": 3840, "cover_states": 725, "generic": 21, "param": 129}, "48": {"comp": 4655, "cover_states": 1006, "generic": 16, "param": 149}, "49": {"comp": 2400, "cover_states": 284, "param": 79}, "50": {"comp": 5049, "cover_states": 1153, "generic": 48, "param": 156}, "51": {"comp": 4368, "cover_states": 731, "generic": 36, "param": 142}, "52": {"comp": 3498, "cover_states": 472, "param": 109}, "53": {"comp": 5670, "cover_states": 1217, "generic": 21, "param": 165}, "54": {"comp": 4620, "cover_states": 758, "generic": 16, "param": 144}, "55": {"comp": 4032, "cover_states": 647, "param": 117}, "56": {"comp": 6327, "cover_states": 1475, "generic": 48, "param": 182}, "57": {"comp": 6554, "cover_states": 1443, "generic": 31, "param": 185}, "58": {"comp": 3540, "cover_states": 428, "param": 102}, "59": {"comp": 5520, "cover_states": 872, "generic": 23, "param": 159}, "60": {"comp": 7259, "cover_states": 1688, "generic": 75, "param": 200}, "61": {"comp": 5022, "cover_states": 693, "param": 135}, "62": {"comp": 6804, "cover_states": 1390, "generic": 50, "param": 191}, "63": {"comp": 8000, "cover_states": 1726, "generic": 35, "param": 209}}

```
