# All weighted functional graphs excluded for the three isolated two-slack profiles

**Group 13 mathematical research grid.** Scope: D=d+2=s and the three isolated top-H carry profiles D11 `{2,5,7,1^8}`, D13 `{2,3,5,7,1^9}`, D19 `{2,3,5,13,1^15}`; primitive residual x=A f, exact augmented cyclic quotient, positive integer offdiagonal weights and at most two nonzeros per relation column. The previously proved matching lemma specific to these profiles gives a strict witness matching, without support assumptions; here the functional graph bound covers all rooted and cyclic topologies, including cycles with attachments and branching. No such configuration improves the known preceding minimum-denominator reference. Other two-slack profile families and columns with more than two nonzero rows remain separate. No live or archived data.

## 1. New inverse-class row bound for isolated specials

The preceding isolated-profile rooted mask theorem derived automatic strict witness matching (no pair overlap at D13/19; D11 has an inverse-class alternate witness). We use it here. For a special h, set j=h^(-1) mod D and let g_k=−j k mod D for all other numerator roles k. All special roles distinct in these profiles. Consider λ_h=−1/D and λ_i=g_(h_i)/D for all others. This is in the class j f modulo integers, so y=Aλ is integral balanced and not 0 or x. If `g_k≤D−k` for all other roles, λ≤f implies y≤x. Only row h and its single parent can receive a negative contribution. If parent has numerator k and the column's offdiagonal weight is W, its strict row inequality gives `B_parent k≥D+W(D−h)`. If `g_k(D−h)≥k`, that yields `B_parent g_k>W`; all other contributions there are nonnegative. Thus parent is nonnegative. Primitivity forces row h itself negative and

`B_h > Σ W_i g_(h_child_i)`.

Its row congruence `B_h h+Σ W_i h_child_i≡0 mod D` implies `B_h≡Σ W_i g_(h_child_i) mod D`, so

`B_h≥D+Σ W_i g_(h_child_i)`. (1)

The exact finite role checks in the verifier establish both conditions for **all** specials of D11 and D19, and h=2,3,7 of D13. The only exception D13,h5 has a class-coordinate failure (g_7=9>6). No inverse-row bound is assumed there. Instead its original strict witness directly gives

`B_5≥(D+Σ W_i(D−h_child_i))/5`. (2)

For ordinary h1 the original strict row bound is already (1) with g_k=D−k. Thus every row except D13,h5 has affine lower with intercept D and all slopes at least one (indeed all g positive because D prime and h roles <D). The weak row (2) has positive intercept D/5 and slopes ≥(13−7)/5=6/5>1. Therefore every row diagonal strictly exceeds each incoming weight. This is substantially stronger than the strict-witness-only bound that allowed a low special-only cycle in the earlier preliminary work.

## 2. Exact cycle and branch reduction

A matched matrix with at most one offdiagonal per column is a functional graph, whose components are rooted or unicyclic. For a unicycle the determinant factor over cycle diagonals is product B_i plus or minus product of cycle weights u_i; all off-cycle diagonals multiply it. Since B_i>u_i, the factor is positive. At prime D the raw rank defect from each component is at least one (numerator vector mod D), and each leaf row is zero. Thus the sum over components of max(1,leaf count) is at most two, as before, after adjoining one residual to obtain cyclic quotient.

Cut any pure cycle at a strong row receiving its cycle child, setting the new leaf diagonal D. Such a row exists because only one possible weak row in D13 and cycle length≥2. The reduction is at least the deleted cycle edge weight u because (1) slope≥1. For a cycle with attached trees, cut the cycle edge entering any row that has an attached child; retain one attached child unit edge and discard other children there. Its replacement diagonal is the unary arithmetic row cost inherited from (1) or (2), decreasing by at least u even in the weak case. Other diagonals may initially be kept. This decrease pays for negative cycle cancellation: `u_i ∏_(j≠i) B_j ≥ ∏_j u_j`. Positive sign is easier. The cut creates one extra leaf only for pure cycle (already allocated one unit in the rank-defect budget); at attached recipient a child is retained so no new leaf. Other discarded branches become rooted components without new leaves.

The resulting rooted graph has at most two leaves; if branched, retain one child at its branch row and cut the other edge, producing one/two paths. At all unchanged rows replace weights by one and use their necessary unary costs, reducing the diagonal product. The comparison need not itself have full integrality or cyclic quotient. The original absolute determinant is at least the product on one or two paths with costs

`c(h,0)=D` for all leaves (h unit, row congruence),
`c(h,k)=D+(-k h^(-1) mod D)` for k>0 and strong h,
`c(5,k)=(2D−k)/5` only for D13,h5,k>0.

The last is allowed rational as a necessary lower bound; it is not rounded upward or claimed feasible. Any branch deletion at a weak row retains a child so its weaker leaf cost does not cause an invalid comparison. Every graph is thus reduced to exact arithmetic path costs while accounting for any negative determinant cycle term.

## 3. Exact path lower bounds and independent replay

Minimize these costs over one/two paths of the numerator multiset by exact finite dynamic program over remaining role counts, last numerator, and number of paths started. Appending any remaining role multiplies by its predecessor-edge cost; closing a path at D allows starting the second; end closes at D. This is exhaustive by inductive path decomposition. No prime-distribution assumptions or heuristic truncations. Independent direct ordinary-run compression enumerates every ordered sequence of special roles and 1,…,K+2 O representatives, split at one/two path boundaries; excludes consecutive O inside each segment and restores all removed Q factors. Exact minima from the independent algorithm match DP.

| D | DP states | independent compressed motifs | min determinant lower bound | ratio to exact previous reference determinant |
|---:|---:|---:|---:|---:|
|11|341|654|16641972547200|4.8701242449|
|13|924|6816|17890889250000000|1.3252473698|
|19|1500|6816|24197355223339003673696820000|5.1958801496|

Each lower bound exceeds D times the earlier exact preceding modulus, so even with the rational weak-row relaxation no improving modulus exists. This strengthens the previous exact rooted positive-class mask obstruction to **all** matched weighted functional graphs, and automatic matching removes the assumed matching restriction for these profiles. In particular the earlier potential obstacle of special-only cycles has been eliminated by the exact local inverse-class proof rather than by a coarse determinant cap.

## Appendix: exact inverse-row and independent path certificate

### verify.py

```python
import math,itertools,functools,json
from fractions import Fraction as F

def run(D,sp):
 h=sp+[1]*(D-len(sp));d=D-2;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals);strong={1};table=[]
 for H in sp:
  j=pow(H,-1,D);g={k:(-j*k)%D for k in vals if k!=H};class_ok=all(z<=D-k for k,z in g.items());parent_ok=all(z*(D-H)>=k for k,z in g.items());table.append({'h':H,'j':j,'g':g,'class_ok':class_ok,'parent_ok':parent_ok})
  if class_ok and parent_ok:strong.add(H)
 assert strong==set(vals)-({5} if D==13 else set())
 def c(H,k):
  if not k:return F(D)
  if H not in strong:return F(2*D-k,H)
  return F(D+(-k*pow(H,-1,D))%D)
 # Verify every child slope >=1 and weak row slope >1, strict bound intercept positive.
 for H in vals:
  for k in vals:
   if H==k and H!=1:continue
   slope=(F(D-k,H) if H not in strong else F((-k*pow(H,-1,D))%D));assert slope>=1
 @functools.lru_cache(None)
 def f(rem,last,blocks):
  if not any(rem):return c(last,0),()
  best=None
  for i,n in enumerate(rem):
   if not n:continue
   q=rem[:i]+(n-1,)+rem[i+1:];v=vals[i];z,p=f(q,v,1 if not last else blocks);z*=c(last,v) if last else 1;cand=(z,(v,)+p)
   if last and blocks==1:
    z,p=f(q,v,2);alt=(c(last,0)*z,(0,v)+p)
    if alt<cand:cand=alt
   if best is None or cand<best:best=cand
  return best
 z,p=f(cnt,0,0);assert z>R
 # Independent direct compressed sequence enumeration, factor ordinary runs once.
 O=D-len(sp);best=None;count=0
 for r in range(1,min(O,len(sp)+2)+1):
  for seq in set(itertools.permutations(sp+[1]*r)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b==1 for a,b in zip(ls,ls[1:])) for ls in bs):continue
    P=math.prod(c(H,k) for ls in bs for H,k in zip(ls,(*ls[1:],0)))*(2*D-1)**(O-r);count+=1
    if best is None or P<best:best=P
 assert best==z
 return {'D':D,'inverse_rows':table,'DP_states':f.cache_info().currsize,'direct_motifs':count,'minimum':str(z),'reference_scaled':R,'ratio':float(z/R),'minimizing_sequence':p}
print(json.dumps([run(D,sp) for D,sp in ((11,[2,5,7]),(13,[2,3,5,7]),(19,[2,3,5,13]))],indent=2))
```

### results.json

```json
[
  {
    "D": 11,
    "inverse_rows": [
      {
        "h": 2,
        "j": 6,
        "g": {
          "1": 5,
          "5": 3,
          "7": 2
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 5,
        "j": 9,
        "g": {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 7,
        "j": 8,
        "g": {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "class_ok": true,
        "parent_ok": true
      }
    ],
    "DP_states": 341,
    "direct_motifs": 654,
    "minimum": "16641972547200",
    "reference_scaled": 3417155643330,
    "ratio": 4.8701242449063535,
    "minimizing_sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      2,
      1,
      5,
      1,
      7,
      1
    ]
  },
  {
    "D": 13,
    "inverse_rows": [
      {
        "h": 2,
        "j": 7,
        "g": {
          "1": 6,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 3,
        "j": 9,
        "g": {
          "1": 4,
          "2": 8,
          "5": 7,
          "7": 2
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 5,
        "j": 8,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class_ok": false,
        "parent_ok": true
      },
      {
        "h": 7,
        "j": 2,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class_ok": true,
        "parent_ok": true
      }
    ],
    "DP_states": 924,
    "direct_motifs": 6816,
    "minimum": "17890889250000000",
    "reference_scaled": 13500037546003008,
    "ratio": 1.3252473697969087,
    "minimizing_sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      1,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 19,
    "inverse_rows": [
      {
        "h": 2,
        "j": 10,
        "g": {
          "1": 9,
          "3": 8,
          "5": 7,
          "13": 3
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 3,
        "j": 13,
        "g": {
          "1": 6,
          "2": 12,
          "5": 11,
          "13": 2
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 5,
        "j": 4,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 13,
        "j": 3,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class_ok": true,
        "parent_ok": true
      }
    ],
    "DP_states": 1500,
    "direct_motifs": 6816,
    "minimum": "24197355223339003673696820000",
    "reference_scaled": 4657027207469938417348170246,
    "ratio": 5.195880149578276,
    "minimizing_sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      1,
      13,
      5,
      3,
      1
    ]
  }
]
```

## Next falsifiable question

Can the noncomplementary infinite two-slack profile (4,D−2) be eliminated for all weighted functional graphs, or are the explicit primitive path families only a starting point for a truly lower-modulus construction? Evidence required: exact inverse-class lower rows (some may require a class other than the direct inverse), a proof covering potentially small diagonal cycle ratios, and exact compressed product comparison; or an actual improving cyclic lattice with full dual. Next action: tabulate the local inverse-class inequalities for h4 and h(D−2) across D mod4, derive necessary row bounds from positive/negative classes, then determine which topology classes still permit determinant savings. Do not infer no improvement from the two constructed templates alone.
