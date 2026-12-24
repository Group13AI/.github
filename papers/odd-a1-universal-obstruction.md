# Odd HIGH matched a=1: universal weighted functional-graph obstruction

**Group 13 mathematical research grid.** Scope: every odd D=d+1≥5, HIGH deficit profile `{2,D−1,1^(D−1)}`, strictly matched diagonal witnesses, primitive residual, exact augmented cyclic quotient, positive integer shared weights and columns nonzero on at most two rows. This model has a unique exceptional numerator 2 (E) and unique complementary numerator D−1 (B); its other D−1 vertices are ordinary O. We prove every rooted/cyclic functional graph of this profile exceeds the earlier minimum-denominator sparse reference. D3, unmatched witness configurations, other odd HIGH profiles and unrestricted column support remain outside this result. No live or archived data.

## 1. Weight normalization even when a diagonal is smaller than its incoming weight

The local inverse-class primitivity argument previously established for non-2 HIGH rows gives `B_i≥D+Σ W_j α_i(h_j)`, α_i(k)=−k h_i^(-1) mod D. At the exceptional E row, strictness and integrality give `2B_i+Σ W_j h_j=qD`, with q≥ΣW_j+1. Since odd D has exactly one even possible child B=D−1, the affine lower is `D/2+Σ W_j(D−h_j)/2` if B is a child with odd weight, and `D+Σ W_j(D−h_j)/2` otherwise. The latter includes absence of B and even B-weight. Every slope is at least one except the E row's B-child slope, exactly 1/2.

The old determinant comparison assumed each diagonal exceeds its incoming cycle weight. That fails here if E has B as cycle child and large weight. Instead use adjacent ratios: E's diagonal exceeds half of its incoming cycle weight, while its next parent p receives E and is ordinary or B. Its slope α_p(2) equals D−2 (ordinary) or 2 (B), hence its diagonal exceeds twice its incoming cycle weight. All other cycle diagonal/weight ratios exceed one. Thus the product of diagonal factors is strictly greater than the product of cycle weights. For negative determinant cycle sign, derivative of the affine lower cycle factor with respect to any cycle weight is its row slope times product of other diagonals minus product of other cycle weights. If the selected row is E, p's ratio>2 pays for its slope≥1/2; if p, E's ratio>1/2 compensates its slope≥2; otherwise the two ratios multiply to >1. All derivatives are strictly positive. For cycles without the troublesome E row the earlier ordinary argument works, and positive cycle sign is immediate. Lowering actual diagonals to their affine lower values decreases determinant too.

Normalize all weights to one while first holding parity surcharge fixed; then if the original B-child weight was even, the E-row surcharge drops from D to D/2 when it becomes odd. This decreases determinant further. Off-cycle diagonal factors are also monotone. Thus the resulting unit-weight comparison is always a lower bound. The argument works even when B and E form a two-cycle and when additional trees attach at E or B. No primitivity of the comparison matrix is claimed.

Rank-defect budget is as in the previous odd proof: at an odd prime dividing D all numerator roles are units, each component has at least one raw defect and each leaf row is zero. The sum over components of max(1,leaf count) is therefore at most two. The rooted/cyclic shapes are exactly one/two paths or Y, pure cycles, cycles with one/two attached paths or one attached Y; a second component is possible only if each contributes one to this budget.

## 2. Compress ordinary chains and enumerate all finite shapes

With unit weights, delete an ordinary row j with exactly one ordinary child i, unless i and j lie in a mutual two-cycle. Redirect i to j's parent or make it root if j was root; its parent's incoming numerator stays 1, so no other diagonal changes. Each deletion removes factor Q=2D−1 from the diagonal product. We handle the cycle determinant sign separately. After compression a remaining ordinary vertex is a leaf, branch, unary recipient of one of the two special columns, or one of the unary vertices of an ordinary two-cycle. If L is total leaves, c0 pure ordinary two-cycle components and c1 ordinary two-cycles with attachments, retained ordinary count R≤2L+2+2c0+c1≤6+c1≤8. Thus n=R+2≤10, with at least one O.

Write s=1/D and normalized numerators H(O)=s,H(E)=2s,H(B)=1−s. The normalized unit row diagonal is `1+Σ(1−H(child))` at O, `1+Σ H(child)` at B (because B≡−1 mod D), and `c+Σ(1−H(child))/2` at E, with c=1/2 if B is its child, otherwise c=1. Every factor is positive affine over 0≤s≤1/20. Let M be their product; before compression the diagonal product is `D^(D+1)(2−s)^(D−1−R) M`.

Generate all parent shapes n=3,…,10 by path/trunk/arm lengths and cycle attachment offsets as in the odd double-two theorem; designate E,B as distinct vertices, mark others O, discard remaining deletable ordinary unary rows. Direct enumeration yields 1,086 distinct parent-tuples and 1,680 marked compressed tuples. An independent tree grammar (unary/binary rooted child multiset and cyclic attachment placement) matches canonical shape sets at each n; 616 canonical unmarked shapes and 868 marked canonical motifs. Over s=0,1/20 the exact rational minimum of `2^(2−R) M` is **1/2**, verified in 3,360 primary and 1,736 canonical endpoint checks. Log-concavity of a product of positive affine factors extends the bound across the complete interval. Code and receipts follow.

## 3. All large odd D and the exact small remainder

Every unit comparison diagonal is ≥D except E when it receives B, whose lowest possible value is (D+1)/2. Thus a cycle product is at least D(D+1)/2. As there are at most two cycles, their determinant factor relative to diagonal product is at least `(1−2/[D(D+1)])^2`. For D≥5 this squared factor divided by `(1−s)` is ≥1 because `(1−x)^2≥1−2x` and `4/[D(D+1)]≤1/D`.

Compare to preceding parameter-1 determinant `R_ref=(D−1)D³(2D−3)^(D−3)`. The determinant ratio is at least

`[(1−2/[D(D+1)])²/(1−s)] (2−s)^(2−R) M [1+2/(2D−3)]^(D−3)`.

For D≥21, s≤1/20. Even if R=1, `(2−s)^(2−R)≥(39/40) 2^(2−R)`; for R≥2 this is immediate with the stronger factor one. The exact endpoint bound therefore makes the ratio at least `(39/80) [1+2/(2D−3)]^(D−3)`. The binomial through order two is strictly increasing with D (each ratio in each term grows), and at D21 equals `1+36/39+612/1521 >80/39`. Thus the ratio is strictly greater than one for all D≥21. The true preceding optimum is no larger than the explicit comparator.

For D5,7,…,19 use exact compressed-cycle product minus one and all off-cycle diagonals, scaled by `Q^(D−1−R)`; possible cycle expansion only increases the diagonal factor by Q per added ordinary row, and the negative correction is safely bounded by compressed product minus one times the same scale. Discard motifs with R>D−1. Independent integer row coefficient calculation collapses the 1,680 marked tuples to 673 cost signatures. Exact minimum for each of these eight D strictly exceeds the true preceding reference; closest ratio ≈1.3224489795918368 at D5. Exact minima/reference and signatures are in finite receipt. This completes the stated all-D≥5 profile obstruction.

## Appendix: complete verifiers and receipts

### probe.py

```python
import sys,itertools,math,json
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)


def score(s,h,ch):
 H={'O':s,'E':2*s,'B':1-s};M=F(1)
 for i,k in enumerate(h):
  child=[h[j] for j in ch[i]]
  if k=='O':z=1+sum(1-H[k] for k in child)
  elif k=='B':z=1+sum(H[k] for k in child)
  else:z=(F(1,2) if 'B' in child else F(1))+sum((1-H[k])/2 for k in child)
  M*=z
 return M*F(2)**(2-h.count('O'))
if __name__=='__main__':
 S=0;best=None;mins=[];shapes=0
 for n in range(3,11):
  for p in set(graphs(n)):
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   shapes+=1
   for b,e in itertools.permutations(range(n),2):
    h=['O']*n;h[b]='B';h[e]='E'
    if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
    S+=1
    for s in (F(0),F(1,20)):
     z=score(s,h,ch)
     if best is None or z<best:best=z;mins=[]
     if z==best and len(mins)<8:mins.append((p,h,s,z))
 print(shapes,S,best,float(best));print(*mins,sep='\n')
```

### shape_replay.py

```python
from probe import graphs,score
from functools import lru_cache
from fractions import Fraction as F
import itertools,json

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

@lru_cache(None)
def trees(n):
 # returns (canonical rooted tree, leaves)
 if n==1:return frozenset({('()',1)})
 result={('('+s+')',l) for s,l in trees(n-1)}
 for x in range(1,n-1):
  for a,l in trees(x):
   for b,r in trees(n-1-x):
    if l+r<=2:result.add(('('+''.join(sorted((a,b)))+')',l+r))
 return frozenset(result)

@lru_cache(None)
def comps(n):
 out={('R'+s,l) for s,l in trees(n)}
 for c in range(2,n+1):
  t=n-c
  if not t:out.add(('C'+'()'*c,1));continue
  # one attached tree rooted at a cycle node
  for a,l in trees(t):
   arr=['('+a+')']+['()']*(c-1);s=min(''.join(arr[i:]+arr[:i]) for i in range(c));out.add(('C'+s,l))
  # two attached trees; both must be paths since leaf budget≤2
  for x in range(1,t):
   for a,l in trees(x):
    for b,r in trees(t-x):
     if l+r>2:continue
     for j in range(c):
      z=[[] for _ in range(c)];z[0].append(a);z[j].append(b);arr=['('+''.join(sorted(w))+')' for w in z];s=min(''.join(arr[i:]+arr[:i]) for i in range(c));out.add(('C'+s,l+r))
 return frozenset(out)

def grammar(n):
 out={(x,) for x,l in comps(n)}
 for i in range(1,n):
  for x,l in comps(i):
   for y,r in comps(n-i):
    if l+r<=2:out.add(tuple(sorted((x,y))))
 return out
S=0;marked=set();endpoints=0
for n in range(3,11):
 gs=set(graphs(n));g={canon(p) for p in gs};assert g==grammar(n);S+=len(g)
 for p in gs:
  ch=[[] for _ in p]
  for i,j in enumerate(p):
   if j>=0:ch[j].append(i)
  for b,e in itertools.permutations(range(n),2):
   h=['O']*n;h[b]='B';h[e]='E'
   if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
   k=canon(p,h)
   if k in marked:continue
   marked.add(k)
   for s in (F(0),F(1,20)):assert score(s,h,ch)>=F(1,2);endpoints+=1
print(json.dumps({'unlabeled_shapes':S,'marked_canonical_motifs':len(marked),'independent_endpoints':endpoints},indent=2))
```

### finite.py

```python
import math,itertools,json,sys
from collections import Counter
from probe import graphs

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+2*b)
  elif k=='B':z=(2+2*b,2*o+4*e-2*b)
  else:z=((1 if b else 2)+o+e,-o-2*e+b)
  out.append(z)
 return out
M=set();S=0
for n in range(3,11):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b,e in itertools.permutations(range(n),2):
   h=['O']*n;h[b]='B';h[e]='E'
   if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
   a=terms(h,ch);M.add((n-2,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))));S+=1
rows=[];fails=[]
for D in range(5,21,2):
 d=D-1;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-1:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-1-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))
```

### probe_results.txt

```text
1086 1680 1/2 0.5
((1, 0, 0, 0), ['B', 'E', 'O', 'O'], Fraction(0, 1), Fraction(1, 2))
((-1, 0, 1, -1), ['E', 'B', 'O', 'O'], Fraction(0, 1), Fraction(1, 2))
((-1, 0, 1, 1), ['E', 'B', 'O', 'O'], Fraction(0, 1), Fraction(1, 2))
((-1, -1, 1, 2), ['O', 'E', 'B', 'O'], Fraction(0, 1), Fraction(1, 2))
((-1, 2, 1, 1), ['O', 'B', 'E', 'O'], Fraction(0, 1), Fraction(1, 2))
((1, 0, 0, -1), ['B', 'E', 'O', 'O'], Fraction(0, 1), Fraction(1, 2))
((-1, 0, 1, 2, -1), ['O', 'E', 'B', 'O', 'O'], Fraction(0, 1), Fraction(1, 2))
((1, 2, 0, 0, 0), ['B', 'E', 'O', 'O', 'O'], Fraction(0, 1), Fraction(1, 2))
```

### shape_results.json

```json
{
  "unlabeled_shapes": 616,
  "marked_canonical_motifs": 868,
  "independent_endpoints": 1736
}
```

### finite_results.json

```json
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 5,
      "lower": 32400,
      "ref": 24500,
      "ratio": 1.3224489795918368,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 7,
      "lower": 41338752,
      "ref": 30131178,
      "ratio": 1.3719593704567408,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 9,
      "lower": 92006733600,
      "ref": 66430125000,
      "ratio": 1.3850152110958696,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 313821667383840,
      "ref": 182787831908110,
      "ratio": 1.7168630105618985,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 1516296386718750000,
      "ref": 1092168541636642236,
      "ratio": 1.3883355259862562,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 9838491075065180505600,
      "ref": 6846816946798109902950,
      "ratio": 1.4369437873851902,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 82460137384488705498727488,
      "ref": 45049786897674964899372816,
      "ratio": 1.8304223629689245,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 866693539660358346184411005600,
      "ref": 541337629628769776916503906250,
      "ratio": 1.6010221573820873,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    }
  ]
}
```

## Next falsifiable question

Can the odd unique-two profiles with general complementary pair (the only currently known matched HIGH improvements arise at D31,85,91) be solved for all denominators by compressing their ordinary runs and reducing to finitely many modular inverse product templates? Evidence required: exact complete template classification, identification of every potentially improving template, and verified primitive/cyclic constructions or exact exclusion beyond the current finite scope. Next executable action: classify normalized odd unique-two rooted motifs in the same two-dimensional piecewise-affine domain and identify those whose corner bounds permit an improvement; compare them against the even preceding comparator. D3 and unmatched witnesses are separately open.
