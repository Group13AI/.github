# Group 13 Mathematical Research Collection — Volume I supplement VII

**December 24, 2026 · 19:02 UTC · 8 additional working papers · Group 13 collective research credit.**

Source-specific scope, proof dependencies and replay should be read individually. Working papers, not peer-reviewed claims or unrestricted solutions.

## Source: [odd-double-two-universal-obstruction.md](https://github.com/Group13AI/.github/blob/59f2e986d8263e4b40c6a26bf16b1232e0c8c78a/papers/odd-double-two-universal-obstruction.md)

Source blob: `87f3510d1e15fb9a85e80dcd5f4233fb1014774c`.

# Odd HIGH double-two profiles: universal matched weighted functional-graph obstruction

**Group 13 mathematical research grid.** Scope: odd D=d+1≥5, HIGH deficit profile `{2,2,D−2,1^(D−2)}`, strict diagonal witness matching, primitive residual, exact augmented cyclic quotient, positive integer shared weights and at most two nonzero entries per relation column. We prove no rooted or cyclic functional graph of this profile improves the known preceding minimum-denominator sparse reference. This extends the earlier pure-double-two-cycle subcase to arbitrary attachment and branching topology. D3, odd matched a=1 (with special numerator D−1), unmatched witnesses and larger column supports are separate. No live or archived data.

## 1. Normalize every weight without increasing determinant

The row model is `B_i λ_i+Σ_j W_j λ_j`, where j ranges over children of i. A column has its diagonal and at most one offdiagonal, so its graph is functional (each vertex has at most one parent, with no self-edge). A connected component is rooted or unicyclic. The established local inverse-class argument gives every row h_i≠2 the necessary diagonal `B_i≥D+Σ_j W_j α_i(h_j)`, α_i(k)=−k h_i^(-1) mod D. This holds on cycles too. For an exceptional h_i=2,

`2B_i+Σ W_j h_j=qD`, with integer q≥ΣW_j+1.

As D is odd, q has the parity of Σ W_j h_j. There is at most one even child (the other numerator-2 vertex). If its weight is odd, the minimal strict parity choice is q=ΣW_j+1; otherwise q=ΣW_j+2. Therefore the necessary affine row lower is `D/2+Σ W_j(D−h_j)/2` in the first case, and `D+Σ W_j(D−h_j)/2` in the second case. This includes no even child in the second case.

All numerators are at most D−2 and hence every diagonal lower exceeds each incoming weight, with every affine slope ≥1. For unicycle cycle length ℓ, the determinant factor is product of cycle diagonals plus `(-1)^(ℓ−1)` times product of incoming cycle weights; all off-cycle diagonals multiply it. Positivity follows since the diagonal factors exceed the corresponding weights. Holding the exceptional parity surcharge fixed, any decrease of a cycle weight together with its affine row value decreases even the negative-sign determinant factor: derivative in that weight is its slope times product of other diagonals minus product of other cycle weights, strictly positive. Decreasing any off-cycle weight/diagonal also decreases the determinant. For an even child weight reduced to one, an odd original weight keeps the lower surcharge D/2, while an even original weight switches from D to D/2, decreasing further. Hence lower all weights to one and use the corresponding minimal affine row values. All are integral by the parity rule. This is an arithmetic comparison not asserting primitive residual/cyclic quotient of the modified matrix.

At any prime dividing D (odd), every numerator is a unit. Each component has at least one raw mod-p rank defect from its fractional numerator vector, and each leaf row vanishes modulo p. Therefore the raw matrix rank defect is at least the sum over components of max(1,number of leaves). Adjoining one relation decreases defect by at most one; a cyclic quotient then implies this sum ≤2. Thus there are at most two components and two leaves in total. If two components, each has at most one leaf. A rooted component is a path or a Y; a cyclic component has zero, one or two attached leaves. With two leaves it has either two path attachments at the same/different cycle rows, or one attached Y. These exhaust possibilities because the sum of indegree excess (indegree−1 over branch vertices) equals L−1 in a rooted tree and L in a unicycle, where L is leaf count.

## 2. Compress ordinary unary chains with a conservative size bound

At normalized unit weights, any ordinary vertex j of indegree one with ordinary child i has diagonal Q=2D−1. Delete j if i and j are not the two opposite vertices of a two-cycle. Redirect i to the former parent of j, or make i the new root when j was a root. Parent sees the same child numerator 1; no other diagonal changes. This operation preserves leaf count, component count, all special vertices and factorization of the diagonal product, which loses a single factor Q. If a cycle is shortened its sign may change; below we retain a sign-independent bound rather than wrongly assert that the exact determinant scales by Q. Repeat until no such deletion is possible. A two-cycle must retain at least length two, including if both vertices are ordinary and one has attached trees.

Every remaining ordinary vertex is a leaf, a branch, a unary vertex receiving a special child, or a unary vertex in an ordinary two-cycle. There are at most L≤2 leaves, at most L branch vertices, and at most three unary ordinary recipients of special children (three special columns, each has at most one parent). A pure ordinary two-cycle contributes two extra ordinary unary vertices; an ordinary two-cycle with attachment contributes at most one. Let c0,c1 be counts of these two types. Then retained ordinary count R≤2L+3+2c0+c1≤7+c1≤9, since L+c0≤2 and c1≤2. At least one ordinary vertex remains. Consequently the compressed motif has n=R+3≤12 total vertices. This bound deliberately includes ordinary two-cycles with attachments, not merely pure cycles.

Let s=1/D and H(O)=s,H(E)=2s,H(B)=1−2s denote the ordinary, exceptional and complementary special roles. There are two E and one B. At a compressed row with child roles k, its normalized diagonal is:

- O: `1+Σ(1−H(k))`;
- B: `1+#O·(1+s)/2 + #E·s` (because α_B(1)=(D+1)/2 and α_B(2)=1);
- E: `c+Σ(1−H(k))/2`, c=1/2 if another E is a child, otherwise c=1.

All factors are positive affine in s on [0,1/20]. Let M be their product. The original normalized diagonal product, before compression, is exactly `D^(D+1)(2−s)^(D−2−R) M`.

## 3. Complete finite shape certificate

Enumerate all structural shapes with n=4,…,12. A rooted path is one chain; a Y has trunk and two positive arm lengths; a pure cycle is one cycle of length≥2. A cyclic graph with one attached path has a positive path length; with two leaves use two positive attached path lengths and their cyclic relative offset (possibly zero) or one attached Y with positive stem and arms. Rotations allow first attachment to be at cycle vertex zero, and every relative offset is included. Two-component shapes combine any two structures each with max(1,leaf count)=1. This generates every possible motif graph, potentially with duplicate labels. Assign one B and two E to distinct vertices and mark others O; discard any graph still having a deletable unary ordinary row.

The exact enumeration produces 2,277 distinct parent-tuples over n≤12, with 11,424 compressed marked tuples. An independent rooted-tree grammar generates the same canonical unmarked shapes (1,254 canonical shape classes). It builds rooted trees recursively from empty, unary or binary child multisets with ≤2 leaves, then attaches one/two rooted trees to a cycle and canonicalizes by cycle rotation and rooted child order. Its canonical shape sets equal the direct length/offset enumeration for every n. There are 5,722 marked canonical motifs. The primary and canonical replays use exact Fraction arithmetic for all endpoint products `2^(1−R) M(s)` at s=0 and 1/20. Their minimum is **3/8** (22,848 primary endpoint checks, 11,444 canonical checks). Since log of each positive affine factor is concave on the interval, the product minimum occurs at one endpoint. The finite shape check therefore proves this bound throughout the real interval, not merely the sampled D.

The endpoint minimum is achieved at s=0 for the rooted two-path motif `O | O B E E O` (or path order reversed); this is a relaxed boundary, not a feasible D=∞ relation. No modular inverse dependence remains in this special numerator profile.

## 4. Universal comparison for large D and exact finite remainder

For normalized weights every diagonal is at least D−1 (the only smaller-than-D unary value is exceptional E receiving E, equal D−1). Thus any cycle of length≥2 reduces its segment's diagonal product by a relative factor no worse than `1−1/(D−1)^2`; at most two cycles are present. Compare original determinant to prior feasible parameter-1 minimum-denominator reference determinant `R_ref=(D−1)D³(2D−3)^(D−3)`. Combining normalized product, compression, and cycle correction yields

`det/R_ref ≥ [ (1−1/(D−1)^2)^2/(1−s)] · 2^(1−R) M · [1+2/(2D−3)]^(D−3)`.

The prefactor is at least one for D≥5, since `(1−x)^2≥1−2x` and `2/(D−1)^2≤1/D`. For D≥111 we have s≤1/20, and the previous six-term binomial bound from D110 gives the power >8/3. Together with 3/8 this implies strict det/R_ref>1. The earlier exact optimum is at most the parameter-1 reference, so the large range is excluded.

For the finite odd D=5,7,…,109 use each compressed motif's full exact row and cycle factors, not the preceding uniform estimate. If a compressed cycle has product P, expanding ordinary runs on it can only multiply P by a nonnegative power of Q. Its original signed determinant factor is therefore at least `(P−1) Q^k` for any expansion k≥0, regardless of the new cycle parity. Off-cycle expansions contribute exactly their Q factors. Consequently the exact finite lower for each motif is product of uncycled diagonals, product `(P−1)` for every compressed cycle, times `Q^(D−2−R)`. Discard motifs with R>D−2. This lower is a relaxation since no actual placement of expansion on cycles is required. Each row diagonal is evaluated using integer coefficients `2B_i=αD+β` independently from the normalized endpoint product. Canonicalize these coefficients on cycle components or off-cycle rows to 3,676 distinct cost signatures among the 11,424 marked tuples. Exact minimization over these signatures gives a lower strictly above the **exact** preceding minimum-denominator optimum for every D5,…,109. The closest ratio is approximately 1.0823495813788686 at D25. The exact integer minima, reference products and attained signatures are in `finite_results.json`.

This proves the odd double-two matched topology cannot improve the preceding reference for every odd D≥5, including both exceptional rows on the same cycle, attachments entering either or both, disconnected cycles or rooted branches. The D3 bound does not follow because h=2>D−2 and some cycle ratios fail the slope proof there.

## Reproduction and next question

The three deterministic sources `probe.py`, `shape_replay.py`, `finite.py` (Python standard library only) independently check the shape grammar, affine arithmetic, and finite comparison. Their complete source and receipts are appended. No claim is made that comparison motifs themselves satisfy primitivity or cyclic quotient; they are necessary arithmetic lower bounds for the original feasible matrices.

## Appendix: complete verifiers and receipts

### probe.py

```python
import itertools,math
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

def score(s,h,children):
 H={'O':s,'B':1-2*s,'E':2*s};M=F(1)
 for i,k in enumerate(h):
  child=[h[j] for j in children[i]]
  if k=='O':z=1+sum(1-H[k] for k in child)
  elif k=='B':z=1+sum(F(1,2)+s/2 if k=='O' else s for k in child)
  else:z=(F(1,2) if 'E' in child else F(1))+sum((1-H[k])/2 for k in child)
  M*=z
 return M*F(2)**(1-h.count('O'))

if __name__=='__main__':
 best=None;cnt=0;shapes=0;mins=[]
 for n in range(4,13):
  for p in set(graphs(n)):
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   shapes+=1
   for b in range(n):
    for e1,e2 in itertools.combinations([i for i in range(n) if i!=b],2):
     h=['O']*n;h[b]='B';h[e1]=h[e2]='E'
     if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
     cnt+=1
     for s in (F(0),F(1,20)):
      v=score(s,h,ch)
      if best is None or v<best:best=v;mins=[]
      if v==best and len(mins)<8:mins.append((p,h,s,v))
 print(shapes,cnt,best,float(best));print(*mins,sep='\n')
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
for n in range(4,13):
 gs=set(graphs(n));g={canon(p) for p in gs};assert g==grammar(n),(n,g^grammar(n));S+=len(g)
 for p in gs:
  ch=[[] for _ in p]
  for i,j in enumerate(p):
   if j>=0:ch[j].append(i)
  for b in range(n):
   for es in itertools.combinations([i for i in range(n) if i!=b],2):
    h=['O']*n;h[b]='B';h[es[0]]=h[es[1]]='E'
    if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
    k=canon(p,h)
    if k in marked:continue
    marked.add(k)
    for s in (F(0),F(1,20)):assert score(s,h,ch)>=F(3,8);endpoints+=1
print(json.dumps({'unlabeled_shapes':S,'marked_canonical_motifs':len(marked),'independent_endpoints':endpoints},indent=2))
```

### finite.py

```python
import math,itertools,json,sys
from probe import graphs
from collections import Counter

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
  if k=='O':z=(2+2*(o+e),-2*o-4*e+4*b)
  elif k=='B':z=(2+o,o+2*e)
  else:z=((1 if e else 2)+o+e,-o-2*e+2*b)
  out.append(z)
 return out
M=set();S=Counter()
for n in range(4,13):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b in range(n):
   for es in itertools.combinations([i for i in range(n) if i!=b],2):
    h=['O']*n;h[b]='B';h[es[0]]=h[es[1]]='E'
    if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
    a=terms(h,ch);M.add((n-3,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))))
    S['marked_motifs']+=1
S['cost_signatures']=len(M)
rows=[];fails=[]
for D in range(5,111,2):
 d=D-1;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-2:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-2-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))
```

### probe_results.txt

```text
2277 11424 3/8 0.375
((-1, -1, 1, 2, 3, 4), ['O', 'O', 'B', 'E', 'E', 'O'], Fraction(0, 1), Fraction(3, 8))
((-1, 0, 1, 2, 3, -1), ['O', 'B', 'E', 'E', 'O', 'O'], Fraction(0, 1), Fraction(3, 8))
```

### shape_results.json

```json
{
  "unlabeled_shapes": 1254,
  "marked_canonical_motifs": 5722,
  "independent_endpoints": 11444
}
```

### finite_results.json

```json
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 5,
      "lower": 29400,
      "ref": 24500,
      "ratio": 1.2,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 7,
      "lower": 35773920,
      "ref": 30131178,
      "ratio": 1.1872725321260258,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 9,
      "lower": 77393899440,
      "ref": 66430125000,
      "ratio": 1.1650422069806432,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 259027407999360,
      "ref": 182787831908110,
      "ratio": 1.4170932785590273,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 1234698486328125000,
      "ref": 1092168541636642236,
      "ratio": 1.1305017854459514,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 7930163064815468769600,
      "ref": 6846816946798109902950,
      "ratio": 1.1582262424182352,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 65940345551569251030127200,
      "ref": 45049786897674964899372816,
      "ratio": 1.4637215865492241,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 688670001784176631833018474720,
      "ref": 541337629628769776916503906250,
      "ratio": 1.272163552081983,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 8821095081738325688417216027323320,
      "ref": 7478399823768117168112390177996020,
      "ratio": 1.179543122808546,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 23,
      "lower": 135935775215011999939114379882812500000,
      "ref": 91646738800701948209119481827074607850,
      "ratio": 1.4832581823846724,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 25,
      "lower": 2480571192507766393524720544593063029610000,
      "ref": 2291839194271799926153763383895761428375000,
      "ratio": 1.0823495813788686,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 27,
      "lower": 52891517575632844253886051900410911790258201280,
      "ref": 34240359373090125569958622717346882661656682894,
      "ratio": 1.5447126883020061,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 29,
      "lower": 1302872649934225127284307168492789842051552500404520,
      "ref": 872136941318157520287408979796932935714721679687500,
      "ratio": 1.4938854074510923,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 31,
      "lower": 36714879109151815632048354592364577088528100839337930880,
      "ref": 32594816372874990830385865706677271331930578839681632030,
      "ratio": 1.1264023913847077,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 33,
      "lower": 1173531862219110808476408980716693683135509490966796875000000,
      "ref": 845088624785519088240491235645699083409234286131129803659296,
      "ratio": 1.3886494597142987,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 35,
      "lower": 42227492778983717686973130586017706071070542558191982536617485600,
      "ref": 28141557333720306049426399600430655328507039240938981714145371750,
      "ratio": 1.5005385906054707,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 37,
      "lower": 1699215127920803334112401251166331587859633987292985865110682805183640,
      "ref": 1072713556112473880407947905659842017343498381056452991365693013334612,
      "ratio": 1.5840343568312665,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 39,
      "lower": 76009750704814030582660134265135528647891604172688400539223408572093855840,
      "ref": 55821480998082959621292412267677326975778839823760790750384330749511718750,
      "ratio": 1.3616577229010527,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 41,
      "lower": 3759550868293028291072327447883854190304219454915502097400108660187001391741040,
      "ref": 2497896317188893254875461491161104197390791642787917468814751848202692685937640,
      "ratio": 1.5050868374408704,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 43,
      "lower": 204621160276911103791236064028066752967835881988313085399568080902099609375000000000,
      "ref": 170767202882370886585438121084758510123002995146294577146071122819141091763872507174,
      "ratio": 1.1982462488295236,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 45,
      "lower": 12201366209475179578527920278205105069566703523424751911578617018603152931517761054651400,
      "ref": 10129494651346233801045743336046184207318704370337890295164132047211789760972885970002700,
      "ratio": 1.2045384917453497,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 47,
      "lower": 793912690766525290415023609634471424642845634636201200916518633979962973357771468648719855040,
      "ref": 493930998670092582615467420726246152111155555229912560972073660715879192057323650145644553170,
      "ratio": 1.6073352207173317,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 49,
      "lower": 56163316538717756542105570526972308178900486039946360098633729072848458587465812809676198499431200,
      "ref": 40695492407969181521864478492445009846334615508690475616752365498086874140426516532897949218750000,
      "ratio": 1.3800869141890415,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 51,
      "lower": 4305130851267907678567130723821438252667241672950772546802154450199138884639213044239526883075582632800,
      "ref": 2634597127405962985415353633140575442804280222365490215355347782246891727487018344620396109161445482550,
      "ratio": 1.6340755884398768,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 53,
      "lower": 356471635593269791706936248806347540355501264512507058940457159916428186505754638346843421459197998046875000,
      "ref": 235934186269148044215321625133171144364800573238644586891312983824334574159443810974631512549021159159162980,
      "ratio": 1.5108943779203559,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 55,
      "lower": 31792213839173716669773438798473919044532683939203404622852285138797345336890137366465524754071609459206836682400,
      "ref": 24183121672349620334251788263998064915085452256649548121450314844804006805623516370260240226526884303818716032850,
      "ratio": 1.3146447456171113,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 57,
      "lower": 3045900627735442770774565586768821374074440560993043860071041010719497665211160596543921195447782840050367567863465680,
      "ref": 1876982622090898434247956845448535619055122836794269821015001715671103387056090383907623156015224966725760222229515768,
      "ratio": 1.622764426205719,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 59,
      "lower": 312703187855483252655309843764366332692805393017676596571664744862857288284842701951522021014590238205034633401373266967360,
      "ref": 206696820645748005541218598255959995100836247083660951180718016640518423535095625315771705743372876895591616630554199218750,
      "ratio": 1.5128592054708796,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 61,
      "lower": 34321423282320205940655418875892053652288230143747787760675024514231413037499923347270865175359008199555680543282226617936445160,
      "ref": 23310589024874535598195105907389269074064038962282004011393179402509761804703246061462712814299615803898534720355745287638831260,
      "ratio": 1.4723533260226114,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 63,
      "lower": 4018599511356711326489032399186221406005775569139814960067144467136622584106437803489614291052589578612241894006729125976562500000000,
      "ref": 3013149260628426787125488072709821346874070744810385677087451236279596413334825880508139485639561820901546000512119710920697346529950,
      "ratio": 1.333687502264188,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 65,
      "lower": 500933155774627322958336590787937480884167391415411532175821574703530585763542913238809557691137785577643810192213073310568271273518473600,
      "ref": 301033532174919442367148184730473130334489194387693905008050168070209910878442577632947359781959151676053977468441262832902388991669006400,
      "ratio": 1.6640443745766953,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 67,
      "lower": 66351887908614303653974690531901301657012719943204778392859161396835196844778305004891721824531025022885881793041443502464351918219547988151200,
      "ref": 40613517714630155287811941463283705855503332681326579869457066406508442757360086982009455515108291981444826389671270369426453049028168627351606,
      "ratio": 1.6337390022414249,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 69,
      "lower": 9322169723616275167866247650588425665443333254708205980380705363490588089058103594112484113340352978042785525708661346766083694871731846223468795480,
      "ref": 6130146646347955783892497861057543089679410720252201375550012631087475417966896894631940770167849672162094926131103989064285997301340103149414062500,
      "ratio": 1.5207090892629742,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 71,
      "lower": 1386875239338446563062532783092601704777776840050005901185242801792621282435001686114143872375181458743023813508654697366918232252294453023505230280977120,
      "ref": 914981183957432824612114581315140077086153855196108899958663345239588484351508482185472713627186427160535799223613729659215294304653995161399799830210970,
      "ratio": 1.515741813771514,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 73,
      "lower": 218133239795591407732874952838201886581006340627966103227516130441917439479928532083666645592409162611227156305547178472004077320889336988329887390136718750000,
      "ref": 141469174665208689864410060069007101011528324494257665576837534735109495997301868297356884577879222452769040151800256564446951205380093676505290783625595058120,
      "ratio": 1.5419135674736963,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 75,
      "lower": 36217242039057509421622687675103264022777079028826614418224225051393637847903623911357834842110179711050812501285649169728307775444184922078418214767433551300240000,
      "ref": 24271333504848227830692325980676734656277796752475328723629196480568164104337967334178312586255026805729857291992460340350719425970162490268888158584721895650381250,
      "ratio": 1.492181796761314,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 77,
      "lower": 6338662022830954989021221903038012952961933530041315845792491730742703805465537861406702763086721957558508597344700439320618996889886374233599959594715928578475194917320,
      "ref": 3860455994048640782336633853496860693117264831783125235392649726846040371991333884753777350335601666540594529008770787253378824628181005009731410807264650525046717141884,
      "ratio": 1.641946452077881,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 79,
      "lower": 1167831207979180592707821726506456916724448757971763838828531910419621384065503846575163138747018644168484469044376154036011006737365411799044393480111502704114943045745353280,
      "ref": 693481820172471387136459425283778014450301198208979302380572304816176894751940750637739816978175438051319698992615995040429407119232999012758966728142695501446723937988281250,
      "ratio": 1.6840112804813496,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 81,
      "lower": 226205894818822065727946264294400108702651756942292935641710520501305388442886890459839198123613975646987521398774679031970277678957165063148517923013918654796537530315535055987680,
      "ref": 167535361727821659703210806719848746413180200141368148095923525809892797548252656499176500005025513347577355023303556556938564244316254685668682046147650190132267940971292427033680,
      "ratio": 1.3501979073905406,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 83,
      "lower": 46008447923167331461432930784112716973935030518908834994833182594890057939722304890183663482240146914863725624513018499115603971649273915261318945724156037613283842802047729492187500000,
      "ref": 27094027650971070050701127814624766895465699712315825901318732279843160427070073152998878087574497642689807506298735852363706464533375971787182353404204366947934033350201879794615793926,
      "ratio": 1.698102936774642,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 85,
      "lower": 9814652588847912824063592868360440903051506014145449797694254542895116322705843377028696084043019126385550173133410776534891517115912108550363988457281910346495425116258270581130161613516600,
      "ref": 8943721236328383998195664289328894425142312351856872267653272908879674131176234717120975111454945334632457825098863160561840726892760175069729845263758753721585654971413181106510690866839700,
      "ratio": 1.0973790807546533,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 87,
      "lower": 2193478814365580271994351210202944406466909287706303809205211178607159020128905027660688450268249919125089903451523939846988528677974673425607544860954789717465205349444310245851966738212231785760,
      "ref": 1330738543782638363670482334772971299887003061107599540041975186960698167162145741737814150910625752711899593684095795013461670000113955866798387683546871629889405661722192541517891997470789919802,
      "ratio": 1.6483168873508343,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 89,
      "lower": 513041625083118386650189399829862800740840389226083081530810089179928454395503164439240878969894917823508302267172203661831322055534977307869120760860141661629692850797524036458013863654655370991593360,
      "ref": 337850120253187484531150410980900222842788032584018186843903742903342218468117144404256074438224030778017897425037221660669381197602270842822676578763376755397407347203397876000963151454925537109375000,
      "ratio": 1.5185480019916555,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 91,
      "lower": 125456283266097622391763818147179397016464145276427006716037801259274576800388919440026861439612257279265600696758981185653465881099993859733892494174281404317936273236233752543807362008049365494957923195840,
      "ref": 100861747414258551000821687459131968062996911790696423192661136665521538596465499957703601002980030167466745799802130919174924478528903783326607832510856724371656515525958301599121157293665025436899819234790,
      "ratio": 1.243844038819044,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 93,
      "lower": 32042919819674005563865711097284114033395667592043433277932254344486408502758054472127628920432300440815660589759614007807566272777041784917096323843904659374115791539185116310051171240047551691532135009765625000,
      "ref": 18867971176558048387968097710567739740021762773879464072856763252247780333199749661887279177270014356472258230686731390450746009884555014821964117508554726220428521896005457989148854995945826465570223376470003980,
      "ratio": 1.6982705517106567,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 95,
      "lower": 8540213962960955758295871490788525410775964578728657141772899251339939961255001877704020887310914030965448758875229370709809222821372926399195112429583736091865691621542786214144061331041115291767531076243228707158400,
      "ref": 5403479857050585262607594030249174945454781472417754075560627134498108221556541833571224576493196167488936875783901978870253082461331729420346379995570691323336142225211935993104046499220569744456656427120330723237750,
      "ratio": 1.580502599971292,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 97,
      "lower": 2373101986180715261568662210924634953080047730451103336216860161176194947641653989113391691308969304303740877306983258402536982943662129525413015547814153639736864021401854633380041175897976216749545174086224081810156202560,
      "ref": 1435281442756461103248759513816743748461167134867973430290397148641854905588340706953114821030817827995192622724400605757880076939543281652778779623800254748481167876531177238436306451567166136637305209738232720663140670560,
      "ratio": 1.653405329078294,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 99,
      "lower": 686917867891690037419309501316291919281536619578426226630684732780267024285136205880212962193297783493341859732708210905471323198593287797755083071552771444341076536771286947740127843019286211493806738421545346327109107839277600,
      "ref": 430711003147319439152200142283603794923363561472248498604666094079310043811270933414649606295948735710027040692195491148963863008524165513824379832102218942662290142887031585910331523076380322301304204302141442894935607910156250,
      "ratio": 1.594846342146356,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 101,
      "lower": 206956277271851346986770788042303306330586703891728087668565713929788271723736052968679735499515406500926594781465357796596591907050421960945170130558341746479136680690498360854052051913858385100194332868923761393707147878196736280600,
      "ref": 120265382266769230588462920775631842398341193107759961576908909150184987589102001720313295682986877894977532904496028446062540973820746026406473493674565521755068008389347421301602040973191233743016595983078078370225658107227165870100,
      "ratio": 1.720829995890146,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 103,
      "lower": 64847966768345445772987090779457361594238539291840136043983988761052660254553269159332179199145025826454996850893906620387854139168496346286820649591861422243531722049011458174275490923340757500742403962590287846978753805160522460937500000,
      "ref": 42764181900084413762864675668022110256030939962841947592790940553944576200948018883976669922629272307832910283607252095006825455480953089678915700609448478869069692508917401846211511694518831208664262718673957018795935975661944585363617374,
      "ratio": 1.5164084494790122,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 105,
      "lower": 21116884469475017312880881333110163246893678622345963702637418240567693250655288885946362270161812298445657824355165164841864996336007942721468590135170178719687948972868753595148620139247373714084234007437082027799611565688746301783145433340400,
      "ref": 13467872399084915655610549599639002589903068079675617992078463939091864431345591350515301935348136626666462960329929140607071674565491019844928813623557032337213422024885588003481549669124364577115527053023088675607591065323270220639403459316200,
      "ratio": 1.5679450950923637,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 107,
      "lower": 7141068638908367614174441618182011820619600161883929977684592431505292529922343898833543065756162021108131786287684451707342262771346734718408673702349032952509677112122115891810725130121899140833456006535421508075968670193086026868929790705764734720,
      "ref": 4178593555168092590822094961888912528055676136043939220676704168837351556520103672421316429409989113303524541070096769829758120084260690131399502370991234653961899826262607632879785802384600408104608942371558309342697547602474118210317552486722997422,
      "ratio": 1.7089646419609967,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 109,
      "lower": 2506065050956479972177253976868181706406705951277125859002117982479663205320390118054366616664230460222180418849569163805551017725419559474600658321797141339777147114947216726767071617352635387198323255783978558140520161663488142174142786016432839580200840,
      "ref": 1640698482726697371155807981381600671711615632320610936823435702578003700105130093608059191255704319759044139614830155974958786403179370204096548820868236314318180177593954735916748768342463601566241567061169915383439521505692937353160232305526733398437500,
      "ratio": 1.527437903637004,
      "signature": [
        3,
        [
          [
            2,
            -2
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
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    }
  ]
}
```

## Next falsifiable question

Can the remaining odd matched a=1 HIGH profile, with one numerator 2 and a numerator D−1, be handled with a weighted edge-ratio argument and compressed determinant motifs, even though the prior simple diagonal>weight estimate fails at the exceptional row? Evidence required: an exact parity/weight comparison for every possible cycle, plus finite/analytic motif inequalities, or a verified smaller primitive cyclic example. Next executable action: examine when h=D−1 enters h2, bound the exceptional diagonal ratio by 1/2 and its cycle parent's ratio by the corresponding inverse slope, then normalize the graph and classify compressed motifs. D3 and unmatched witness topology remain separate.

---

## Source: [odd-a1-universal-obstruction.md](https://github.com/Group13AI/.github/blob/36de1dd5b40308f092152216f946a756e8370150/papers/odd-a1-universal-obstruction.md)

Source blob: `985584ca8186721e12f112653dbd858487d0488d`.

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

---

## Source: [g2-seven-deviation-full-sparse-half.md](https://github.com/Group13AI/.github/blob/ce56a3c767e3f47600d8b5f4ce4ca7aaa98ef18f/papers/g2-seven-deviation-full-sparse-half.md)

Source blob: `2de825d7d4c5359878ee6d2b3b9d5a20e117f2db`.

# Full continuous sparse-half theorem for a seven-dimensional coupled-deviation family on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Theorem and exact equality classification

Let G₂ have vertices 0–4 forming a five-cycle, shadow vertex $5+i$ adjacent to outer vertices $i-1,i+1$ modulo five, vertex 10 adjacent to all five shadows, and vertex 11 adjacent to vertices 3,5,6,8. Consider real nonnegative capacities

$$w=(a,u,a,v,a,p,x,b,y,q,c,d),\qquad b=(p+q)/2,$$

subject to $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. For every such capacity vector there exists a fractional half $h$, with $0\le h_i\le w_i$ and $\sum_i h_i=1/2$, whose original graph edge cost

$$C(h)=\sum_{ij\in E(G_2)}h_ih_j$$

is at most $1/50$.

Moreover the minimum is exactly $1/50$ if and only if the capacity vector belongs to one of these two closed equality families:

* **High rectangle:** $a=1/5,p=q=c=d=0,u+x=v+y=1/5$.
* **Low segment:** $a=u=0,v=c=d=1/5,p=4/25,q=2/25,x+y=1/25$.

At every other capacity vector in the defined seven-dimensional family, there is a strictly lower-cost half. All zero-coordinate boundaries of this family are included. This strengthens the earlier [six-dimensional coupled-deviation theorem](g2-coupled-deviations-sparse-half.md) and resolves the strictness obstruction identified in [the extra-shadow deviation study](g2-seven-deviation-sharpness-obstruction.md). It does not cover the entire eleven-dimensional capacity simplex of G₂ and does not settle Erdős problem 128.

The proof uses exact analytic neighborhoods and an independent matched continuous certificate tree. The primary and independent runs each visited **3,184,411** boxes, with **zero unresolved**, using 101,734 analytic leaves and 486,800 strict template leaves. This is an independently completed proof, not a claim based on an unfinished larger tree or on sample fixtures.

## 1. Weighted five-cycle lemma

For arbitrary nonnegative weights totaling one on a five-cycle, let $t$ denote the largest weight of an independent pair. The five independent pair masses sum to two, so $t\ge2/5$. If $t\ge1/2$, a zero-cost half is supported by that pair. Otherwise choose a largest pair with weights $\alpha\le\beta$ and $\alpha+\beta=t$. Each chosen vertex has a private neighbor adjacent to it but not to the other chosen vertex. Excluding one such private neighbor, the other two unchosen vertices form an independent pair of mass at most $t$. Thus the private neighbor has mass at least $1-2t=2(1/2-t)$. Saturate the chosen pair and allocate remaining mass $1/2-t$ to the private neighbor of the smaller selected weight. This gives

$$C\le \alpha(1/2-t)\le (t/2)(1/2-t)=1/50-3M/20-M^2/2,\quad M=t-2/5.$$

If $M>0$ the inequality is strict; $M=0$ forces all independent pair masses to equal $2/5$, so all weights equal $1/5$. In that uniform case, moving mass between any two partial coordinates while preserving their sum gives an affine objective if those vertices are nonadjacent and a concave quadratic if adjacent. One can move to an endpoint without raising cost, until at most one partial coordinate remains. Such a half has two full masses $1/5$ and one partial mass $1/10$. Any three vertices of a five-cycle contain an edge, giving cost at least $1/50$. This bound is attained by two independent full vertices and a partial vertex adjacent to just one. The uniform minimum is therefore exactly $1/50$.

Merging nonadjacent weighted twins with identical neighbors in the positive-capacity support preserves the feasible half masses and their costs: assign their summed half mass to the merged class, and conversely divide any admissible class mass within the original capacities. This observation will give sharpness at both equality families.

## 2. Analytic high-region certificate

Assume $3a+2b\ge1/2$. Let $Q=a+b$, $\delta=c+d=1-5Q$, $s=(p-q)/2$, and $r=3a+2b-1/2=3Q-1/2-b$. Then

$$Q\ge1/6,\quad0\le\delta\le1/6,\quad0\le b\le1/10-3\delta/5,\quad0\le r\le a,$$

with $r-a=2Q-1/2\le-1/10$. Take either explicit half

$$h_A=(a,0,a,0,r,p,0,b,0,q,c,d),\qquad h_B=(r,0,a,0,a,p,0,b,0,q,c,d).$$

Both have mass $1/2$ and satisfy the capacity bounds. At $s=0$ their common cost is

$$C_0=1/50-7\delta/50+3\delta^2/25-b^2+bd+3bc.$$

For $s\ge0$, the cost change of $h_A$ is $s(r+d-a)\le s(1/2-3Q)\le0$, since $d\le1-5Q$. For $s\le0$, the cost change of $h_B$ is $s(a+d-r)\le0$. It suffices to bound

$$C_0-1/50\le-7\delta/50+3\delta^2/25+3b\delta-b^2.$$

If $\delta\le1/21$, the maximum over $b\in[0,1/10-3\delta/5]$ occurs at $b=3\delta/2$ and is $\delta(-7/50+237\delta/100)\le-19\delta/700$. If $\delta\ge1/21$, the maximum occurs at the upper bound and is $-1/100+7\delta/25-51\delta^2/25<0$ (negative leading coefficient and discriminant $-2/625$). When $\delta=0$ the available coefficient is simply $-b^2$, strictly negative unless $b=0$.

At $b=\delta=0$, we have $a=1/5$, $p=q=c=d=0$ and $u+v+x+y=2/5$. The four vertices 1,3,6,8 are independent. Take their full capacities, then add mass $1/10$ to vertex 0 or vertex 4, whichever sees the smaller combined mass. This gives cost $\min(u+x,v+y)/10\le1/50$, strictly unless $u+x=v+y=1/5$. In that last case merge twins 1,6 (neighbors 0,2) and 3,8 (neighbors 2,4) on the support. The result is the uniform weighted five-cycle on classes 0, {1,6}, 2, {3,8}, 4. Its minimum is exactly $1/50$ by Section 1. This proves the high guard including its sharp boundary. In particular the guard applies whenever $a\ge19/100$ (indeed whenever $a\ge1/6$).

## 3. Analytic low-region certificates

We present the guards used by the exact tree. They build on [the uniform weighted-cycle classification and first neighborhood theorem](g2-seven-dimensional-twin-classification-neighborhood.md) and [the widened analytic low-boundary criterion](g2-expanded-low-boundary-criterion.md).

### Entire face $a=0$

On this face, partition the positive support into $V=\{3\}$, $B=\{7,9\}$, $C=\{1,10\}$, $A=\{5,6,8\}$, $D=\{11\}$. The support graph is a subgraph of the complete blow-up of cycle $V-B-C-A-D-V$. Lifting a weighted cycle half respects capacities and cannot increase the quotient cost. Section 1 gives a strict half unless all five group masses are $1/5$.

In that uniform group case, $v=d=1/5$, $c+u=1/5$, $b+q=1/5$, $p+x+y=1/5$ and $u+v+x+y=2b$. Solving gives $b=3/25+u/5,p=4/25+3u/5,q=2/25-u/5,x+y=1/25-3u/5$. Thus $u\le1/15$ and $q\ge1/15$. If $u>0$, saturate C and D and put the remaining $1/10$ in B, including a positive amount at vertex 9. The quotient cost is $1/50$ but the edge 1–9 is absent, so the actual cost is strictly smaller. If $u=0$, the equations give the stated low equality segment. In this case the two twin classes A and B each have mass $1/5$ and their cycle with vertices 3,10,11 is uniform. Merging preserves cost, proving the exact equality.

### Two strict transverse guards

For $a>0$, use all-vertex groups $V=\{3\}$, $B=\{7,9\}$, $C=\{0,1,10\}$, $A=\{5,6,8\}$, $D=\{2,4,11\}$ in the same cyclic order. Every original edge lies in the cycle blow-up except edges 01,12,04, whose total product is at most $J=a^2+2au$. Write group names also for their total weights, and let $M=t-2/5$ for the largest independent class-pair mass $t$.

If $t\ge1/2$ and $J<1/50$, lifting its zero-cost quotient half suffices. Otherwise, if $3M/20\ge J$, the weighted-cycle margin bounds the three extra edges (strict whenever $M>0$). In all other cases used below, $M$ is small. Since independent pair masses sum to two, each lies in $[2/5-4M,2/5+M]$. Each group mass lies in $[1/5-2M,1/5+3M]$: express it as one minus the sum of two independent pair masses covering the remaining four groups, and use the remaining three pair deviations (which sum to its deviation from $1/5$) for the upper bound. In particular saturating the independent groups C,D leaves residual $R=1/2-C-D\in[1/10-M,1/10+4M]$.

First assume $0<a\le1/1000,u\le1/1000,b\ge11/100$. Then $J\le3a/1000$, and $M\ge a/50$ suffices by the quotient margin above. When $M<a/50$, put all $R$ at vertex 7 (its capacity $b$ exceeds the upper bound on $R$); the missing edge 0–7 saves $aR$. The cost is at most

$$(1/5+3M)(1/10+4M)+3a/1000-a(1/10-M)\le1/50-3a/40+31a^2/1250<1/50.$$

Second assume $0<a\le1/400,u\le1/20,b\ge11/100,q\ge1/20$. Now $J\le41/160000$; if $M\ge20J/3$ the quotient margin suffices. Otherwise put $1/20$ of the residual at vertex 9 and $R-1/20$ at vertex 7. Both fit because $M<20J/3\le41/24000$. The missing edges 1–9 and 0–7 save $u/20+a(R-1/20)$. The cost is bounded by

$$\begin{aligned}
&(1/5+3M)(1/10+4M)+J-u/20-a(1/20-M)\\
&<1/50+\left(25/3+(1600/3)J+(20/3)a\right)J-(a+u)/20\\
&<1/50+(17/2)J-(a+u)/20\\
&\le1/50+17a/800+17u/400-(a+u)/20<1/50.
\end{aligned}$$

These prove both strict guards. Including $a=0$ uses the first subsection's non-strict/strict characterization. Thus analytic leaves certified by these bounds are strict away from the low equality segment, and high leaves are strict away from the high rectangle.

## 4. Exact continuous certificate tree

It remains to cover $a\le19/100$. Scale the nine independent group coordinates $(a,p,q,u,v,x,y,c,d)$ by $D=10000$ initially. They are real, not restricted to an integer lattice. The normalization constraints are

$$10a+5p+5q+2c+2d=2D,\qquad -2a-p-q+u+v+x+y=0,$$

and their redundant combination is $5(u+v+x+y)+2(c+d)=2D$. The root box has integer lower bounds zero and integer upper vector $(1900,4000,4000,4000,4000,4000,4000,10000,10000)$; every feasible point in the region lies inside it.

For any linear equality $e\cdot z=T$ and closed box $[l,h]$, put $L_e=\sum_i\min(e_i l_i,e_i h_i)$ and $U_e=\sum_i\max(e_i l_i,e_i h_i)$. If $T$ is outside this range, the box is empty. Otherwise

$$T-U_e+\max(e_i l_i,e_i h_i)\le e_i z_i\le T-L_e+\min(e_i l_i,e_i h_i).$$

For each nonzero coefficient divide by it, reversing bounds for negative coefficients, take floor on the lower bound and ceiling on the upper, and intersect with the current box. This is outward enclosure, so no feasible real point is discarded. The program applies the three equations sequentially for at most four rounds or until bounds stabilize. Each tightening is individually safe, so early stopping is harmless. Boxes are not discretizations of the capacity domain.

After tightening, apply any of the analytic guards in Sections 2–3 if every point in the box satisfies its inequalities (using the tightened lower or upper bounds as appropriate). These are exactly checked integer conditions, with no floating-point comparisons. An analytic leaf thus covers its entire continuous feasible box.

### Actual-edge mask templates

The distinct 41 masks from [the complementary quotient-mask experiment](g2-quotient-complementarity-and-analytic-high-region.md) give another finite exact sufficient certificate library. Its selection only affects search order, not validity. The nine compact masks learned on a separate fixture bank are tried first, then all remaining masks (full fallback), and then the ordinary direct witness search if none succeeds.

For the tightened group box, double each scaled vertex capacity to represent the middle shadow average $b=(p+q)/2$ exactly. Denote resulting integer lower/upper vectors $l',h'$, with nominal normalized total $2D$ and half mass $D$. For a mask $S$ set

$$t=\max(\sum_{i\in S}l'_i,\ 2D-\sum_{i\notin S}h'_i),\quad R=\max(0,D-t),\quad J_S=\sum_{ij\in E,\ i,j\in S}h'_i h'_j.$$

If $R=0$, any feasible capacity in the box has mask mass at least $D$, and any half supported in the mask has cost at most $J_S/(2D)^2$. If $R>0$ and an outside vertex $j$ has $l'_j\ge R$, use the same mask-only half when actual mask mass is at least $D$; otherwise saturate the mask and put its remaining mass (at most $R$) at $j$. The worst cost numerator is at most

$$J_S+R\sum_{i\in S:ij\in E}h'_i.$$

Each term bounds a nonnegative product and the constructed half is feasible for every real point, including fractional mass. Accept the leaf only if this exact upper bound is strictly below $(2D)^2/50$. Thus a mask leaf cannot hide an equality case. No assumption about optimal masks or completeness of the finite library is used.

### Direct witness fallback and continuous subdivisions

Expand the tightened lower group vector into twelve integer vertex capacities, taking the floor of the average $(p+q)/2$ at vertex 7. Every real feasible capacity in the box dominates this vector. Enumerate all saturated-vertex masks and at most one additional partial vertex to construct an integer half of mass $D/2$. Verify exact mass, nonnegativity, each capacity bound and all 24 edge products, accepting only when the numerator is strictly below $D^2/50$. Again this is a sufficient direct search, not an assertion that all optima must take this form.

If no analytic, mask or direct leaf applies, split the first coordinate attaining largest weighted width $(6,3,3,2,2,2,2,2,2)_i(h_i-l_i)$ among widths exceeding one. Split at the integer midpoint with the midpoint included in both children, exactly covering the continuous box. If all widths are at most one, the program can upscale the same box by a factor of ten (to scale at most 1000 times the original), preserving its real region and all exact inequalities. If still unresolved, it fails rather than claiming closure. In the actual completed experiment no local upscaling was needed. All bounds and costs use signed 64-bit integers where products require them.

## 5. Independent exact completion

The primary computes mask masses and costs for the direct fallback by subset dynamic programming. The independent implementation computes them by direct summation over precomputed static vertex lists and internal-edge lists, without using subset-mass or subset-cost DP. Every constructed direct half is separately checked against the original graph edges and capacity bounds. Both start from the root in separate directories and use the same deterministic continuous subdivision and exact analytic/template checks. Neither depends on the unfinished older independent replay. Both completed with these exact counts:

| Measure | Exact count |
|---|---:|
| Visited boxes | 3,184,411 |
| Direct strict leaves | 1,003,672 |
| Complementary mask strict leaves | 486,800 |
| Analytic leaves | 101,734 |
| Inherited leaves | 0 |
| Empty leaves | 0 |
| Pending/unresolved boxes | 0 |
| Local integer-scale refinements | 0 |
| Largest standardized direct numerator (denominator $10^{14}$) | 1,999,999,000,000 |
| Largest standardized mask bound (denominator $4\cdot10^{14}$) | 7,999,996,000,000 |

The exact binary tree identity is $3184411+1=2(1003672+486800+101734)$. All direct/template leaves are strict; analytic leaves are strict outside the two known equality families. The high-region proof covers all capacity weights above the root's $a$ range. Together with the two exact equality constructions, this proves the theorem and exhaustive strictness characterization for the specified family. No unresolved corner is omitted.

The older v4 primary tree had 64,939,491 visits with the narrower analytic guards and no complementary mask fallback. The improved proof has 95.10% fewer visits, with the older independent replay left untouched. Observed primary and independent v5 runtimes were 132.16 and 129.44 seconds, respectively; these times are not controlled hardware benchmarks. The exact node-count comparison is independent of timing.

## Next falsifiable question

Can the full seven-dimensional result be extended by allowing one further independent deviation among the three unchanged outer vertices or among the three used shadow vertices? The next evidence must first classify new weighted-twin five-cycle equality supports, check exact witnesses near every such stratum, and independently close any remaining continuous region. New equality cases must be retained rather than mistaken for grid failures or claimed strictness. No implication for arbitrary G₂ weights is assumed.

## Reproduction

The sources below are standalone C++17 implementations; compile `g++ -O3 -std=c++17 source.cpp -o verifier`, then execute `./verifier 1900` in a separate working directory for each. Each writes its own `state.txt`; the optional argument `resume` uses that directory's saved frontier. The independent experiment should be run from the root without `resume`. The expected completion prefix is `COMPLETE 1900 3184411 1003672 0 0 1999999000000 refined 0 analytic 101734 templated 486800 template_max 7999996000000`. Timing is incidental. No external libraries are needed; the analytic guards are proved above.

### Primary subset-DP verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <cstdio>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,9>;struct Box{B l,u;int scale=1;};
const std::vector<int> masks={3095,363,1035,2709,3221,2197,3093,165,3205,3077,489,361,425,297,1033,481,993,2710,3606,2582,3094,362,874,330,842,1034,594,3602,3090,994,866,3732,2708,3220,3604,3092,488,1000,360,872,992};
const std::vector<int> route={32,20,12,27,16,31,2,17,24,0,1,3,4,5,6,7,8,9,10,11,13,14,15,18,19,21,22,23,25,26,28,29,30,33,34,35,36,37,38,39,40};
constexpr int MAXS=1000;int D=10000,T=5000;long long limit=2000000;
const B mult={6,3,3,2,2,2,2,2,2};
const B e1={10,5,5,0,0,0,0,2,2},e2={-2,-1,-1,1,1,1,1,0,0},e3={0,0,0,5,5,5,5,2,2};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096];long long cost[4096];std::vector<int> order;
int fdiv(int a,int b){assert(b>0);return a/b-(a<0&&a%b!=0);}int cdiv(int a,int b){return -fdiv(-a,b);}
bool tighten(B& l,B& u,const B& e,int target){int lo=0,hi=0;for(int i=0;i<9;++i){lo+=e[i]*(e[i]>=0?l[i]:u[i]);hi+=e[i]*(e[i]>=0?u[i]:l[i]);}if(lo>target||hi<target)return false;B a=l,b=u;for(int i=0;i<9;++i){if(!e[i])continue;int mi=e[i]*(e[i]>0?l[i]:u[i]),ma=e[i]*(e[i]>0?u[i]:l[i]);int loq=target-hi+ma,hiq=target-lo+mi;int nl,nu;if(e[i]>0){nl=fdiv(loq,e[i]);nu=cdiv(hiq,e[i]);}else{nl=fdiv(-hiq,-e[i]);nu=cdiv(-loq,-e[i]);}a[i]=std::max(l[i],nl);b[i]=std::min(u[i],nu);if(a[i]>b[i])return false;}l=a;u=b;return true;}
W expand(B a){W w={a[0],a[3],a[0],a[4],a[0],a[1],a[5],(a[1]+a[2])/2,a[6],a[2],a[7],a[8]};return w;}
long long witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 for(int m=1;m<4096;++m){int i=bits[m],r=m&(m-1);ms[m]=ms[r]+w[i];cost[m]=cost[r]+1LL*w[i]*ms[adj[i]&r];}
 auto check=[&](int m,int j,int r,long long z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);long long exact=0;for(auto [u,v]:E)exact+=1LL*h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int r=T-ms[m];if(r<0||r>largest||cost[m]>=limit)continue;if(r==0)return check(m,-1,0,cost[m]);for(int y=4095^m;y;y&=y-1){int j=bits[y];if(r>w[j])continue;long long z=cost[m]+1LL*r*ms[m&adj[j]];if(z<limit)return check(m,j,r,z);}}return -1;}
W expand2(B a){W w={2*a[0],2*a[3],2*a[0],2*a[4],2*a[0],2*a[1],2*a[5],a[1]+a[2],2*a[6],2*a[2],2*a[7],2*a[8]};return w;}
long long maskcert(B g,B h){W lo=expand2(g),hi=expand2(h);int d=2*D;long long lim=1LL*d*d/50;for(int index:route){int m=masks[index],l=0,u=0;for(int i=0;i<12;++i)if(m>>i&1)l+=lo[i];else u+=hi[i];int r=std::max(0,d/2-std::max(l,d-u));long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(J>=lim)continue;if(!r)return J;for(int v=0;v<12;++v){if((m>>v&1)||lo[v]<r)continue;int N=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[v]>>i&1))N+=hi[i];long long z=J+1LL*r*N;if(z<lim)return z;}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0,0,0,0},{cap,4000,4000,4000,4000,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();
 auto checkpoint=[&](){std::ofstream f("state.txt.tmp");f<<cap<<' '<<nodes<<' '<<direct<<' '<<empty<<' '<<maximum<<' '<<refined<<' '<<analytic<<' '<<templated<<' '<<template_max<<' '<<stack.size()<<'\n';for(auto &b:stack){for(int x:b.l)f<<x<<' ';for(int x:b.u)f<<x<<' ';f<<b.scale<<'\n';}f.close();std::rename("state.txt.tmp","state.txt");}; if(argc>2&&std::string(argv[2])=="resume"){int saved;size_t n;std::ifstream f("state.txt");f>>saved>>nodes>>direct>>empty>>maximum>>refined>>analytic>>templated>>template_max>>n;assert(f&&saved==cap&&nodes+1==2*(direct+empty+analytic+templated)+n);stack.resize(n);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(b.scale==1||b.scale==10||b.scale==100||b.scale==1000);}assert(f);}while(!stack.empty()){if(nodes%100000==0)checkpoint();auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if(3*g[0]+g[1]+g[2]>=D/2||(h[0]<=D/400&&h[3]<=D/20&&g[1]+g[2]>=22*D/100&&g[2]>=D/20)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 checkpoint();assert(nodes+1==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Independent direct-incidence-sum verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <cstdio>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,9>;struct Box{B l,u;int scale=1;};
const std::vector<int> masks={3095,363,1035,2709,3221,2197,3093,165,3205,3077,489,361,425,297,1033,481,993,2710,3606,2582,3094,362,874,330,842,1034,594,3602,3090,994,866,3732,2708,3220,3604,3092,488,1000,360,872,992};
const std::vector<int> route={32,20,12,27,16,31,2,17,24,0,1,3,4,5,6,7,8,9,10,11,13,14,15,18,19,21,22,23,25,26,28,29,30,33,34,35,36,37,38,39,40};
constexpr int MAXS=1000;int D=10000,T=5000;long long limit=2000000;
const B mult={6,3,3,2,2,2,2,2,2};
const B e1={10,5,5,0,0,0,0,2,2},e2={-2,-1,-1,1,1,1,1,0,0},e3={0,0,0,5,5,5,5,2,2};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096];long long cost[4096];std::vector<int> order;
int fdiv(int a,int b){assert(b>0);return a/b-(a<0&&a%b!=0);}int cdiv(int a,int b){return -fdiv(-a,b);}
bool tighten(B& l,B& u,const B& e,int target){int lo=0,hi=0;for(int i=0;i<9;++i){lo+=e[i]*(e[i]>=0?l[i]:u[i]);hi+=e[i]*(e[i]>=0?u[i]:l[i]);}if(lo>target||hi<target)return false;B a=l,b=u;for(int i=0;i<9;++i){if(!e[i])continue;int mi=e[i]*(e[i]>0?l[i]:u[i]),ma=e[i]*(e[i]>0?u[i]:l[i]);int loq=target-hi+ma,hiq=target-lo+mi;int nl,nu;if(e[i]>0){nl=fdiv(loq,e[i]);nu=cdiv(hiq,e[i]);}else{nl=fdiv(-hiq,-e[i]);nu=cdiv(-loq,-e[i]);}a[i]=std::max(l[i],nl);b[i]=std::min(u[i],nu);if(a[i]>b[i])return false;}l=a;u=b;return true;}
W expand(B a){W w={a[0],a[3],a[0],a[4],a[0],a[1],a[5],(a[1]+a[2])/2,a[6],a[2],a[7],a[8]};return w;}
std::array<std::array<unsigned char,12>,4096> vertices;std::array<std::array<unsigned char,24>,4096> internal;int nv[4096],ne[4096];
void init_direct_lists(){for(int m=0;m<4096;++m){for(int j=0;j<12;++j)if(m>>j&1)vertices[m][nv[m]++]=j;for(int e=0;e<(int)E.size();++e){auto [u,v]=E[e];if((m>>u&1)&&(m>>v&1))internal[m][ne[m]++]=e;}}}
long long witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 auto check=[&](int m,int j,int r,long long z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);long long exact=0;for(auto [u,v]:E)exact+=1LL*h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int used=0;for(int k=0;k<nv[m];++k)used+=w[vertices[m][k]];int r=T-used;if(r<0||r>largest)continue;long long z0=0;for(int k=0;k<ne[m];++k){auto [u,v]=E[internal[m][k]];z0+=1LL*w[u]*w[v];}if(z0>=limit)continue;if(r==0)return check(m,-1,0,z0);for(int j=0;j<12;++j){if((m>>j&1)||r>w[j])continue;int neigh=0;for(int t=m&adj[j];t;t&=t-1)neigh+=w[__builtin_ctz(t)];long long z=z0+1LL*r*neigh;if(z<limit)return check(m,j,r,z);}}return -1;}
W expand2(B a){W w={2*a[0],2*a[3],2*a[0],2*a[4],2*a[0],2*a[1],2*a[5],a[1]+a[2],2*a[6],2*a[2],2*a[7],2*a[8]};return w;}
long long maskcert(B g,B h){W lo=expand2(g),hi=expand2(h);int d=2*D;long long lim=1LL*d*d/50;for(int index:route){int m=masks[index],l=0,u=0;for(int i=0;i<12;++i)if(m>>i&1)l+=lo[i];else u+=hi[i];int r=std::max(0,d/2-std::max(l,d-u));long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(J>=lim)continue;if(!r)return J;for(int v=0;v<12;++v){if((m>>v&1)||lo[v]<r)continue;int N=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[v]>>i&1))N+=hi[i];long long z=J+1LL*r*N;if(z<lim)return z;}}return -1;}
int main(int argc,char**argv){init_direct_lists();int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0,0,0,0},{cap,4000,4000,4000,4000,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();
 auto checkpoint=[&](){std::ofstream f("state.txt.tmp");f<<cap<<' '<<nodes<<' '<<direct<<' '<<empty<<' '<<maximum<<' '<<refined<<' '<<analytic<<' '<<templated<<' '<<template_max<<' '<<stack.size()<<'\n';for(auto &b:stack){for(int x:b.l)f<<x<<' ';for(int x:b.u)f<<x<<' ';f<<b.scale<<'\n';}f.close();std::rename("state.txt.tmp","state.txt");}; if(argc>2&&std::string(argv[2])=="resume"){int saved;size_t n;std::ifstream f("state.txt");f>>saved>>nodes>>direct>>empty>>maximum>>refined>>analytic>>templated>>template_max>>n;assert(f&&saved==cap&&nodes+1==2*(direct+empty+analytic+templated)+n);stack.resize(n);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(b.scale==1||b.scale==10||b.scale==100||b.scale==1000);}assert(f);}while(!stack.empty()){if(nodes%100000==0)checkpoint();auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if(3*g[0]+g[1]+g[2]>=D/2||(h[0]<=D/400&&h[3]<=D/20&&g[1]+g[2]>=22*D/100&&g[2]>=D/20)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 checkpoint();assert(nodes+1==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

---

## Source: [r8-positive37-one-zero-thirty-midpoint-valuations.md](https://github.com/Group13AI/.github/blob/2c437859a30efae84fcd9d5c9a67d4b14f387a84/papers/r8-positive37-one-zero-thirty-midpoint-valuations.md)

Source blob: `b389367f8f285efde1acc26829fdd160c116a6f6`.

# At least thirty midpoint valuations in the one-zero positive R8 algebraic branch

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local necessary condition, symbolic lifting and arithmetic census; not externally peer reviewed.

[Collection index](README.md) · [Prior midpoint theorem](r8-positive37-one-zero-twentynine-midpoint-valuations.md) · [Twenty-nine midpoint residual branches](r8-positive37-one-zero-twentynine-midpoint-residue-branch-restrictions.md).

**Theorem (restricted).** Suppose the signed defects of a one-zero positive R8 rank-37 formula belong to a common real number field. At every place over seven at least thirty of its 36 nonzero defects have valuation e/2, where e=v(7). No claim is made about the zero-free branch, nonalgebraic signed defects, or unrestricted rank.

The preceding paper proved that at least 29 defects have that valuation, and restricted the case exactly29 to (l,h,r_L,r_H)=(6,1,5,1) or (7,0,6,0). We exclude these two remaining cases below. Normalized t_i=rho_i/sqrt(7) and b_i=7*alpha_i=(5+t_i²)^-1. The midpoint residue u_i is the nonzero residue of t_i. All local algebra may be performed in a finite extension containing needed radicals, with integer-normalized discrete valuation; the proof never assumes a particular ramification index or residue degree.

## Seven-low rank-six branch

Use the notation of the preceding twenty-nine-midpoint branch-restrictions paper. Consider (l,m,h)=(7,29,0), low residue rank six. A six-dimensional full residue space is impossible by the full-low classification: all midpoint residues would be nonsingular, hence the 36 orthogonal scaled features would have nonzero norms in a feature space of dimension at most 21+6+1=28. Thus full residue rank is seven, and the exact local coordinates have integral unit metric by lifting a unit principal Gram minor.

Choose six independent low vectors. Their Gram is theta*A with theta^2=6 and A symmetric zero diagonal with off-diagonals ±1. Changing low-vector signs normalizes the first row to all +1. Low rank six means A invertible. The extra seventh low vector is uniquely represented by a normalized sign projection A^-1 s, s=(1,±1,...,±1); its norm is theta*s^T A^-1 s, hence s^T A^-1 s=0. The allowed midpoint sign patterns have s^T A^-1 q=±1 for the seventh low sign vector q. Orient the orthogonal complement by a unit vector H, possible after a finite extension. Every midpoint vector has the form X = omega V + a H, where V=A^-1 s in the reference basis, u=omega²!=0, and a²+theta*r*u=1 for r=s^T V. The exhaustive normalized binary sign census gives 3492 low-extension records, either 12 admissible midpoint sign patterns (3450 records) or 5 (42 records). This includes the isotropic projections r=0.

The midpoint quadratic features span dimension at most 12+6+1=19: the low-low block is in the span of the at most 12 V⊗V, the cross block in the six-dimensional low span, and normal-normal has dimension one. Linear features have dimension at most seven, defect feature dimension one; total at most27. Every distinct pair of midpoint features is orthogonal, while each midpoint diagonal is 5+u². Therefore among 29 midpoint nodes at least two are singular (u²=2, i.e. u=3 or4). For any singular type, a²=1−theta*r*u is nonzero, since r,u∈F7 and theta∉F7. Its vector is not perpendicular to H. The preceding repeat-lifting lemma applies with W the low span and W^perp=span(H), so each singular type occurs at most twice. Nonsingular types cannot repeat.

Select one singular anchor X0, sign pattern s0, with r0=s0^T A^-1 s0 and u0=3 or4. Signs of omega0 and a0 can be fixed independently by reflecting the entire low and normal components of every midpoint: these reflections preserve norm, mutual pairings, and the squares of all low pairings. Put K=theta*omega0*s^T A^-1 s0 and a0²=1−theta*r0*u0. If X is any other midpoint, write c=K*omega+a0*a and P(c)=2c²+2c−1. Then
    u=W(c)=−P(c)/(2u0),
    N(c)=c²+(K²+a0²*theta*r)W(c)−a0²=2K*c*omega.
For K=0 the exact necessary polynomial is N(c)=0. Otherwise it is N(c)^2−4K²*c²*W(c)=0. These have positive degree in each enumerated case; there is no identically-zero polynomial. After finding their roots, if K*c!=0 set omega=N(c)/(2K*c); otherwise take both square roots of W(c). Set a=(c−K*omega)/a0. Filter by u!=0, omega²=u, a²+theta*r*u=1 and the original pair identity. This is exhaustive over an algebraic closure, not a chosen finite residue subfield.

All 350 parameter quadruples (r0,r,s^T A^-1 s0,u0) are tested. Exact monic factorization over F49 yields factors of degree at most four. Roots are recovered and checked in F49^12: degree-three factors split in F49^3 and degree-two/four in F49^4, with the fields embedded in their compositum. The special square-root cases K*c=0 use u in F49² and hence roots in F49^4. The explicit anchor normal square root also exists in this subfield. For each anchor, retain every candidate type pairing correctly with it and add the anchor itself. The full compatibility graph tests P(c)=-2*u*u' for all distinct types. Every compatible actual support is a clique containing the anchor. A weight two for singular types and one otherwise bounds total multiplicity. A proper coloring with weighted sum below29 is sufficient to exclude a record.

Exact normalized signature reduction retains the entire ordered metric matrix (s_i^T A^-1 s_j) for every permissible normalized sign projection. Two identical signatures produce identical candidate graphs since the diagonal entries are r_i and all pair equations depend only on these entries and the common anchor parameters. There are 470 distinct signatures. The verified greedy coloring partitions each candidate graph into independent sets and takes the maximum weight in each set. The bound distribution is 3:80, 4:1820, 5:5108, 6:1040, 8:3120. Thus every clique has total multiplicity at most eight, excluding 29 midpoints. The independent exact maximal-clique census on these graph signatures gives anchored clique size pairs (singular,nonsingular) (1,1):300544, (1,2):11960, (2,0):10920, (2,1):82096, (3,0):6240, (4,0):8320, agreeing with the bound.

## Six-low, one-high rank-five plus rank-one branch

Reference low Gram theta*A, theta²=6, with A an invertible symmetric five by five zero-diagonal sign matrix normalized in the first row. The sixth low vector is a normalized sign pattern q with q^T A^-1 q=0; permitted midpoint sign s must satisfy s^T A^-1 q=±1. Direct enumeration of all 2^6 normalized A gives 90 low-extension records, each with exactly six admissible midpoint projections, all with r=s^T A^-1 s !=0 (including a separate check of the omitted isotropic projections). The high unit H is perpendicular to the low span. Full residue dimension is six or seven; pad the six-dimensional case by an orthogonal unit normal N. Every midpoint has form
    X=omega V+(3+eps*theta)H+a N,
    u=omega²!=0, a²+theta*r*u=eps*theta, eps∈{1,-1}.
The count of low projections bounds their quadratic block by six. The low-high and low-normal cross blocks have dimension at most five each; the remaining quadratic H,N block has dimension at most three. Linear and defect features give at most eight extra dimensions; midpoint feature span <=27. Thus at least two of 29 midpoints have u=3 or4 (singular).

Choose a singular anchor with omega0 a fixed square root of u0=3 or4 and a0 a fixed square root of theta*(eps0-r0*u0). Reflections of all low and normal midpoint components justify these choices independently, including a0=0. Put K=theta*omega0*s^T A^-1 s0, g=(3+eps0*theta)(3+eps*theta), p=c-g, where c is the midpoint inner product. If a0=0 the pair equation directly gives the polynomial P(g+K*omega)+2*u0*omega²=0. If a0!=0 put W(c)=-P(c)/(2*u0),
    N(c)=p²+(K²+a0²*theta*r)W(c)-a0²*eps*theta.
Then N(c)=2K*p*omega; the necessary polynomial is N(c) when K=0, and N(c)^2-4K²*p²*W(c) otherwise. Each of the 176 parameter tuples gives a nonzero polynomial, of degree at most four. Exhaustive exact factorization, with suitable F49^4 or F49^6 (chosen per anchor degree set), recovers every root. In a0=0 cases the remaining required normal square roots occur in F49²; special denominator-zero omega square roots when a0!=0 also occur there. Original norm and midpoint equations are checked exactly to discard any spurious roots introduced by squaring. All 2160 possible anchors and their compatible candidate graphs are enumerated. The maximal clique patterns, in order (# zero-normal singular, # nonzero-normal singular, # nonsingular), are
    (3,1,0):40320; (2,2,0):25920; (0,1,1):24840;
    (0,2,1):5760; (2,0,1):5760; (0,4,0):5040;
    (1,0,1):4320; (4,0,0):2880; (0,1,2):360.
A nonsingular type has multiplicity at most one. A normal-nonzero singular type has multiplicity at most two by the repeated-type lemma: its normal being nonzero guarantees actual residue rank seven, and W=span(low,H) has W^perp=span(N), which is not perpendicular to that X. The patterns lacking zero-normal singular types therefore cannot supply 29 nodes.

### Full pole moment test, including arbitrary cancellations

For each support subset of a maximal anchored clique with a zero-normal singular type, group singular types by identical u, all five low pairings, and high pairing. The corresponding exact reference roots are also identical within each group: choose t0²=-5 of residue u; for low row j let r_j(t0) be the unique scaled pairing root of matching residue (the derivative is a unit); for high row H let h(t0) similarly solve the exact pairing equation. Group counts n are positive integers and B is the residue, once integral, of the actual scalar aggregate sum b_i in the group.

For each singular node, the exact identity t_i b_i=t0 b_i+1/(t_i+t0) applies for arbitrary order of the pole. For low row j, with c the scaled pairing residue and c²=6u, the exact difference formula from the seventeen-midpoint proof gives b_i(c_i-r_j(t0)) integral with residue c. For high H, subtracting the exact quadratic pairing equations at t_i and t0 gives
    (c_i-h(t0))*[(9/2)*(c_i+h(t0))+1]=-t_H*(t_i-t0).
The bracket reduces to 9c+1=±eta, a unit. Multiplication by b_i therefore gives an integral difference of positive valuation (the extra t_H factor). The same holds after multiplication by t_i. For each group, the scalar and five low and one high mass/defect rows are thus linear in its actual pole aggregate, with integral correction terms and coefficients having residues as below. For scalar and high mass the correction is zero; scalar/high defect correction is n*c/(2u)=2u*n*c in characteristic seven. Low mass correction is n*c and low defect correction is 3u*n*c. The aggregate coefficient column is (c,u*c) in each pair of rows (c=1 for scalar). All other midpoint and reference-node contributions are integral. Low columns vanish in the scalar and row identities: for a scaled Gram column R_l, the coefficient is b_l/delta_l (or t_l*b_l/delta_l in the defect row), with delta_l=1/sqrt(t_l), both of strictly positive valuation since v(t_l)<0. In the scalar identities b_l and t_l*b_l likewise have positive valuation. The high coefficient reduces to b_H=1/5=3 and its defect coefficient vanishes. Its contribution is 3 in the scalar mass and high self-pairing mass but zero in low mass rows.

Before reducing the aggregate equations one must prove each grouped aggregate integral; cancellation between groups need not be excluded by assumption. The exact census tests the rank of the singular aggregate columns over the residue field after grouping. In all cases relevant to a support supplying 29 nodes the matrix has full column rank, so some square minor is a unit. The exact coefficients lift those columns, and the actual aggregate vector is therefore integral by solving that minor with integral right-hand side. This justifies reducing every aggregate separately. In verifier code any rank-deficient support is conservatively returned as a survivor (it is not assumed impossible).

For nonsingular nodes set beta=(5+u²)^-1. Their contribution to a mass/defect row is beta*c and u*beta*c. For singular groups the reduced mass/defect pair is
    scalar or high: c*B, u*c*(B+2*n);
    low: c*(B+n), u*c*(B+3*n).
Together with the reference terms above and the exact count sum, these are necessary conditions. The verifier eliminates the aggregate variables by exact Gaussian elimination, and expands the remaining equations over F7. It tests all count residues: group counts are at most twice their number of normal-nonzero singular types, except when they contain a zero-normal type where all seven count residues are allowed. The minimum positive count for residue zero is seven. The test deliberately relaxes some count constraints (such as requiring each constituent type to occur) and thus cannot lose a feasible exact representation. The total count equation is sum n_j + #nonsing=29 mod7, with minimum possible count <=29.

The uncanonicalized pass tested 85340 distinct aggregate systems and found zero survivors; the independent low-row permutation/sign canonicalization reduced to 3101 systems and also found zero survivors. Both reproduce all 2160 anchors and the clique census above. Hence the (6,1,5,1) branch is excluded over every finite extension and arbitrary pole order.

## Exact reproduction

Both Python verifiers are standalone (standard library only). The finite-field tower identities are checked by nonsquare/irreducibility tests, monic factor multiplication, distinct root count, and evaluation of each recovered root. Coloring verifies each independent set directly. The pole-system pass treats rank deficiency as a survivor, not an exclusion. All arithmetic is exact.

### Low-seven verifier

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=6
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
params=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  mid.append((s,x,r))
 for i in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)]
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):params[r0,r,dot(s,x0),u0]+=1

def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')

L12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed
# f3 irreducible over E4 since base degree3 and 4 are coprime.
def emb4(x):return (x,E4.zero,E4.zero)
def emb3(x):return tuple(E4.embed(a)for a in x)
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)
 F0=K3 if d==3 else E4
 poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))
 assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)
 return tuple((emb3(x)if d==3 else emb4(x))for x in rr)
# square root in E4 for K=0 or c=0 roots: quantities lie in F49²
@lru_cache(None)
def sqrt4(x):
 assert x[1:]==(E4.zero,E4.zero)
 v=x[0]
 if v==E4.zero:return FF.zero
 rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2
 return emb4(rr[0])

def equation(r0,r,rc,u0):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq
 B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 N=pa([NEG[a0sq],0,1],ps(W,B));F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]]))if K else N
 assert F
 fs=factor(F);facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(F,INV[F[-1]])
 return K,a0sq,W,N,fs,F
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,u0):
 K,a0sq,W,N,fs,F=Eq[r0,r,rc,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)
 cs=set(c for f in fs for c in roots(tuple(f)));out=set()
 assert all(pe0([E(a)for a in F],c,FF)==FF.zero for c in cs)
 for c in cs:
  u=pe0([E(a)for a in W],c,FF)
  if u==FF.zero:continue
  if K and c!=FF.zero:
   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),c)));oms=[om]
  else:
   om=sqrt4(u);oms=[om,FF.n(om)]
  for om in oms:
   if FF.m(om,om)!=u:continue
   a=FF.m(FF.a(c,FF.n(FF.m(E(K),om))),a0i)
   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=FF.one:continue
   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
   out.add((om,a,u))
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(A,B,rc):
 om,a,u=A;om1,a1,u1=B;c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,u1)))==FF.zero
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out

stats=Counter();clstats=Counter();zeropat=Counter();examples={};structures=Counter();seen=set();colorstats=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  mid.append((s,x,r))
 for j in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[j])in(1,6)]
  sig=tuple(dot(s,y)for s,x,r in M for t,y,q in M)
  if sig in seen:continue
  seen.add(sig)
  for s0,x0,r0 in M:
   for u0 in(3,4):
    a0=sqrt4(E(ADD[1][NEG[MUL[MUL[7][r0]][u0]]]));anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,anchor)]
    for s,x,r in M:
     for ty in all_types[r0,r,dot(s,x0),u0]:
      if (s,x,ty)!=tv[0]:tv.append((s,x,ty))
    stats[len(tv)]+=1
    adj=[0]*len(tv)
    for a,b in combinations(range(len(tv)),2):
     if compat(tv[a][2],tv[b][2],dot(tv[a][0],tv[b][1])):adj[a]|=1<<b;adj[b]|=1<<a
    sg=[FF.m(ty[2],ty[2])==E(2)for s,x,ty in tv]
    for i in range(1,len(tv)):
     if sg[i]:structures[tv[i][0]==s0,tv[i][2][2]==FF.n(anchor[2]),tv[i][2][2]==anchor[2]]+=1
    bins=[]
    for i in sorted(range(len(tv)),key=lambda i:(-adj[i].bit_count(),i)):
     for j,mask in enumerate(bins):
      if not (adj[i]&mask):bins[j]|=1<<i;break
     else:bins.append(1<<i)
    assert all(not(adj[i]&mask)for mask in bins for i in range(len(tv))if mask>>i&1)
    colorstats[sum(max(2 if sg[i]else 1 for i in range(len(tv))if mask>>i&1) for mask in bins)]+=1
    for mask in maximal_cliques(adj):
     if not mask&1:continue
     ss=sum(1 for i in range(len(tv))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss
     key=(ss,nn);clstats[key]+=1
     if key not in examples:examples[key]=(A,cand[j], [tv[z]for z in range(len(tv))if mask>>z&1])
print('signatures',len(seen),'weighted color bounds',sorted(colorstats.items()))
print('candidate counts',sorted(stats.items()))
print('anchored cliques',sorted(clstats.items()))
print('singular structure',structures)
print('cache',compat.cache_info())


assert len(params)==350 and len(seen)==470
assert sorted(colorstats.items())==[(3,80),(4,1820),(5,5108),(6,1040),(8,3120)]
assert max(colorstats)<29

check=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 B=inverse(A)
 if B is None:continue
 M=[(s,tuple(dot(row,s)for row in B))for s in signs]
 for q,y in M:
  if not dot(q,y):check[sum(dot(s,y)in(1,6)for s,x in M)]+=1
assert check==Counter({12:3450,5:42})
print('independent low extension check:',check)

```

### Low-six high-one verifier

```python
from itertools import product,combinations
from collections import Counter
p=7;n=5
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
params=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)]
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):
     for eps0 in(1,6):
      for eps in(1,6):params[r0,r,dot(s,x0),u0,eps0,eps]+=1

def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 @lru_cache(None)
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')
@lru_cache(None)
def roots(f,degree):
 FF=E6 if degree==6 else E4
 poly=[FF.embed(a)for a in f];rr=tuple(split(poly,FF))
 assert len(rr)==len(f)-1 and len(set(rr))==len(rr)and all(pe0(poly,x,FF)==FF.zero for x in rr)
 return rr
# E2 square roots, natural embeddings in E4 and E6.
sq2={}
for a in range(49):
 for b in range(49):sq2[E2.m((a,b),(a,b))]=(a,b)
def emb2(x,degree):
 return (x,E2.zero) if degree==4 else (K3.embed(x[0]),K3.embed(x[1]))
def to2(x,degree):
 if degree==4:
  assert x[1]==E2.zero;return x[0]
 assert x[0][1:]==(0,0)and x[1][1:]==(0,0);return x[0][0],x[1][0]
# Degree choice by anchor parameters, checked exactly from factorization.
def equation(r0,r,rc,u0,eps0,eps):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=MUL[7][ADD[eps0][NEG[MUL[r0][u0]]]]
 g0=MUL[3+7*eps0][3+7*eps];N0=MUL[7][eps];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 if not a0sq:
  pp=[g0,K];F=pa(pa(ps(pm(pp,pp),2),ps(pp,2)),[6,0,MUL[2][u0]]);N=[]
 else:
  B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];p0=[NEG[g0],1];N=pa(pa(pm(p0,p0),ps(W,B)),[NEG[MUL[a0sq][N0]]]);F=pa(pm(N,N),ps(pm(pm(p0,p0),W),NEG[MUL[4][MUL[K][K]]]))if K else N
 fs=factor(F);facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(F,INV[F[-1]])
 return K,a0sq,g0,N0,W,N,fs,F
Eq={p:equation(*p)for p in params};degrees=defaultdict(set)
for p,eq in Eq.items():r0,r,rc,u0,eps0,eps=p;degrees[r0,u0,eps0].update(len(f)-1 for f in eq[6])
choices={k:(6 if 3 in d else 4)for k,d in degrees.items()};assert all(all(choices[k]%v==0 for v in d)for k,d in degrees.items())
@lru_cache(None)
def types(r0,r,rc,u0,eps0,eps):
 ff=choices[r0,u0,eps0];FF=E6 if ff==6 else E4;E=FF.embed;K,a0sq,g0,N0,W,N,fs,F=Eq[r0,r,rc,u0,eps0,eps]
 out=set();rs=set(x for f in fs for x in roots(tuple(f),ff));assert all(pe0([E(a)for a in F],x,FF)==FF.zero for x in rs)
 if not a0sq:
  # roots in omega, actual normal roots of N0-theta*r*omega² in E2.
  for om in rs:
   u=FF.m(om,om)
   if u==FF.zero:continue
   aa=FF.a(E(N0),FF.n(FF.m(E(MUL[7][r]),u)))
   a=emb2(sq2[to2(aa,ff)],ff)
   for z in set((a,FF.n(a))):out.add((om,z,u))
 else:
  a0=emb2(sq2[a0sq,0],ff);a0i=FF.i(a0)
  for c in rs:
   u=pe0([E(a)for a in W],c,FF)
   if u==FF.zero:continue
   pp=FF.a(c,FF.n(E(g0)))
   if K and pp!=FF.zero:
    om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),pp)));oms=[om]
   else:
    om=emb2(sq2[to2(u,ff)],ff);oms=[om,FF.n(om)]
   for om in oms:
    if FF.m(om,om)!=u:continue
    a=FF.m(FF.a(pp,FF.n(FF.m(E(K),om))),a0i)
    if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=E(N0):continue
    out.add((om,a,u))
 # Independently check all original norm and pairing equations.
 om0=E(ROOT[u0]);a0=emb2(sq2[a0sq,0],ff);hh=E(g0)
 for om,a,u in out:
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))==E(N0)
  c=FF.a(hh,FF.a(FF.m(E(K),om),FF.m(a0,a)))
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('parameter solution count distribution',Counter(map(len,all_types.values())),'root cache',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(ff,A,B,rc,eps,eps1):
 FF=E6 if ff==6 else E4;E=FF.embed;om,a,u=A;om1,a1,u1=B
 c=FF.a(E(MUL[3+7*eps][3+7*eps1]),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,u1)))==FF.zero

def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out
from itertools import combinations
@lru_cache(None)
def residual_constraints(ff, recs):
    FF=E6 if ff==6 else E4;E=FF.embed
    def base(x):
        while isinstance(x,tuple):
            x=x[0]
        return x
    sing=[v for v in recs if v[3]!=1];non=[v for v in recs if v[3]==1]
    # Aggregate columns with same exact pairing residues and same singular sign.
    # These are the same exact low/high reference roots, hence integral correction formulas agree.
    groups={}
    for ss,ep,ty,w in sing:
        o,a,u=ty;oo,uu=base(o),base(u)
        assert E(oo)==o and E(uu)==u
        k=(ss,ep,oo,uu)
        groups[k]=groups.get(k,0)+w
    sg=list(groups);ns=len(sg);caps=list(groups.values())
    rows=[]
    for row in range(7):
        ma=[];md=[];na=[];nd=[];ca=E(3) if row in(0,6)else FF.zero;cd=FF.zero
        for ss,eps,ty,_ in non:
            om,a,u=ty
            cc=E(1)if row==0 else E(3+7*eps)if row==6 else FF.m(E(MUL[7][ss[row-1]]),om)
            beta=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(beta,cc)
            ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
        for ss,eps,om,u in sg:
            c=1 if row==0 else 3+7*eps if row==6 else MUL[MUL[7][ss[row-1]]][om]
            uc=MUL[u][c]
            ma.append(c);md.append(uc);na.append(c if 1<=row<=5 else 0);nd.append(MUL[3 if 1<=row<=5 else 2][uc])
        rows.append([ma+na,FF.n(ca)]);rows.append([md+nd,FF.n(cd)])
    rank=0
    for j in range(ns):
        i=next((i for i in range(rank,len(rows))if rows[i][0][j]),None)
        if i is None:continue
        rows[rank],rows[i]=rows[i],rows[rank]
        rr,bb=rows[rank];v=INV[rr[j]];rows[rank]=[[MUL[v][a]for a in rr],FF.m(E(v),bb)]
        rr,bb=rows[rank]
        for i in range(rank+1,len(rows)):
            w=rows[i][0][j]
            if w:
                ar,ab=rows[i];rows[i]=[[ADD[a][NEG[MUL[w][b]]]for a,b in zip(ar,rr)],FF.a(ab,FF.n(FF.m(E(w),bb)))]
        rank+=1
    if rank!=ns:return ("RANK_DEFICIENT",rank,ns)
    def flat(x):
        if isinstance(x,int):return (x%7,x//7)
        return sum((flat(y)for y in x),())
    mat=[]
    for row,rhs in rows[rank:]:
        assert not any(row[:ns]);ts=zip(*(flat(E(x))for x in row[ns:]),flat(rhs))
        mat.extend(tuple(q)for q in ts if any(q))
    mat.append((1,)*ns+((29-len(non))%7,));sol=[]
    # test group residues, allowing all residues if count ≥7 (safe relaxation).
    for cnt in product(*(range(7)if c>=7 else range(1,c+1)for c in caps)):
        if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):
            mn=sum(v if v else 7 for v in cnt)+len(non)
            if mn<=29 and any(c>=7 for c in caps):sol.append(cnt)
    return tuple(sol)

stats=Counter();clstats=Counter();zeropat=Counter();ex={};surv=Counter();survex={};tested=set()
# regenerate low-size6 records (rank5 + one extra) and midpoint projections.
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for(i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)]
  for s0,x0,r0 in M:
   for u0 in(3,4):
    for eps0 in(1,6):
     ff=choices[r0,u0,eps0];FF=E6 if ff==6 else E4;E=FF.embed
     a0sq=MUL[7][ADD[eps0][NEG[MUL[r0][u0]]]];anchor=(E(ROOT[u0]),emb2(sq2[a0sq,0],ff),E(u0));tv=[(s0,x0,eps0,anchor)]
     for s,x,r in M:
      for eps in(1,6):
       for ty in all_types[r0,r,dot(s,x0),u0,eps0,eps]:
        if (s,x,eps,ty)!=tv[0]:tv.append((s,x,eps,ty))
     adj=[0]*len(tv)
     for a,b in combinations(range(len(tv)),2):
      if compat(ff,tv[a][3],tv[b][3],dot(tv[a][0],tv[b][1]),tv[a][2],tv[b][2]):adj[a]|=1<<b;adj[b]|=1<<a
     weights=[(99 if ty[1]==FF.zero else 2)if FF.m(ty[2],ty[2])==E(2)else 1 for s,x,eps,ty in tv]
     stats[len(tv)]+=1
     for mask in maximal_cliques(adj):
      if not mask&1:continue
      chosen=[z for z in range(len(tv))if mask>>z&1];pat=tuple(sum(weights[z]==w for z in chosen)for w in(99,2,1));clstats[pat]+=1
      if pat[0]:
       zeropat[pat]+=1
       if pat not in ex:ex[pat]=(None,r0,u0,eps0,[(tv[z],weights[z])for z in chosen])
       for size in range(1,len(chosen)+1):
        for sub in combinations(chosen,size):
         if not any(weights[z]==99 for z in sub):continue
         recs=sorted((tv[z][0],tv[z][2],tv[z][3],weights[z])for z in sub)
         recs.sort(key=lambda v:(v[1],v[2],v[3],v[0]))
         # Low row permutations and simultaneous row signs do not change moment solvability.
         sr=sorted(tuple(v[0][i]*recs[0][0][i]%7 for v in recs) for i in range(5))
         recs=tuple((tuple(row[j]for row in sr),v[1],v[2],v[3])for j,v in enumerate(recs));key=(ff,recs)
         if key in tested:continue
         tested.add(key);sol=residual_constraints(ff,recs)
         if sol:
          ptn=tuple(sum(r[3]==w for r in recs)for w in(99,2,1));surv[ptn]+=1;survex.setdefault(ptn,(A,cand[i],key,sol))
print('anchor type counts',stats)
print('clique patterns (zero sing,normal sing,nonsing)',clstats)
print('zero-normal patterns',zeropat)
print('distinct aggregate systems tested',len(tested),'surv',surv)
for k,v in survex.items():print('surv example',k,v)

assert len(params)==176 and sum(stats.values())==2160
assert len(tested)==3101 and not surv

check=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 B=inverse(A)
 if B is None:continue
 M=[(s,tuple(dot(row,s)for row in B))for s in signs]
 for q,y in M:
  if dot(q,y):continue
  p=[dot(s,x)for s,x in M if dot(s,y)in(1,6)]
  check[(p.count(0),len(p))]+=1
assert check==Counter({(0,6):90})
print('independent low projection check:',check)

```

## Scope and next falsifiable question

The theorem establishes only the stated local condition. Exactly thirty midpoint defects now remain open. A necessary next test is the complete low/high residue block census at l+h=6 and whether every codimension-one mixed branch admits a repeated singular anchor with sufficiently small weighted compatible support. Evidence must be an exact classification, with arbitrary-extension completeness and rigorous repeated-type caps or integrality obstructions. The next executable action is to enumerate the legal size/rank tuples and test their anchor-polynomial degrees.

```
Can every codimension-one mixed residue branch at exactly thirty midpoint valuations be excluded by a weighted singular-anchor compatibility census and pole moment constraints?
```

---

## Source: [fixed-q-rational-automorphism-classification.md](https://github.com/Group13AI/.github/blob/559fa4cb46e641014ade0d58602e26f3f81c6447/papers/fixed-q-rational-automorphism-classification.md)

Source blob: `2e907ee11794aef079c7557ddafd1f71f9be1f64`.

# The rational automorphism group of the fixed-quotient surface has two elements
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact boundary developing-map classification over Q. No claim about automorphisms over arbitrary extensions, nonfinite étale maps, or all integer sequences.

## Theorem
For every positive rational q, let
\[
 S_q:\quad (4uv-u^2-2v^2)J=6uv^3-q
\]
be the reciprocal-quotient surface over Q. Then
\[
 \operatorname{Aut}_{\mathbb Q}(S_q)
 =\{\mathrm{id},\ (u,v,J)\mapsto(-u,-v,J)\}.
\tag{1}
\]
Here automorphism means an everywhere regular algebraic isomorphism of the affine surface with regular inverse, defined over Q. In particular, there is no unbounded orbit of admissible positive slopes generated by a Q-regular automorphism, including one not initially assumed to extend to the compactification.

Together with the previous finite/étale self-map obstruction, this also excludes an unbounded orbit generated by a finite dominant Q-regular self-map. We do not classify nonfinite étale self-maps, birational maps that are not regular everywhere, maps defined only over number field extensions, or arithmetic-only recurrences.

## 1. Compactification and common resolutions
Use the established conjugate-coordinate model
\[
 XYW=q-\alpha X^4-\beta Y^4,
 \qquad X=u-(2+\sqrt2)v,\quad Y=u-(2-\sqrt2)v,
\]
where α=3(2−√2)/32 and β=3(2+√2)/32. Over an algebraic closure the compactification Y0 is the blowup of P² at the eight distinct nonzero axis centers. Its boundary D consists of the two strict coordinate axes D_X,D_Y, each with self-intersection −3, and D_∞ with self-intersection 1. The three curves form a simple normal crossing triangle in that cyclic order. This compactification and the boundary as a whole are defined over Q: in the conjugate variables the quadratic Galois conjugation exchanges X and Y (and α and β), and the blowup center is invariant.

The form \(\omega=dX/X\wedge dY/Y\) has divisor exactly −D on Y0. It is nowhere zero on the affine surface S_q. The earlier log-volume rigidity theorem gives φ*ω=cω for some nonzero constant c for every regular automorphism φ.

Let φ induce a birational map of Y0. Work temporarily over an algebraic closure and choose a common smooth resolution
\[
 Y0\xleftarrow{p}Z\xrightarrow{r}Y0
\]
minimal in the sense that no (−1)-curve is contracted by both arrows. Such a resolution exists by ordinary surface resolution of a birational map and contraction of common exceptional (−1)-curves; both arrows factor into point blowups. The maps are isomorphisms over the affine surface. Indeed p can be chosen with all centers outside S_q since φ is regular there, and r agrees on this open set with the affine isomorphism. A proper birational morphism to a normal surface has connected fibres, so no additional point outside this open can lie in a fibre of r over an affine point already reached isomorphically. Thus both inverse images of the affine surface coincide with S_q in Z. Both blowup factorizations have centers in the boundary complement.

The pullbacks of ω agree up to a nonzero scalar, so a divisor has the same differential-form order for both arrows. When blowing up a boundary point on a simple normal crossing union, its exceptional form order is one plus the sum of the orders of the through-going divisor components. Initially all boundary components have order −1. Throughout the blowups all orders are at least −1; a new order −1 is possible precisely at the intersection of two order −1 components. All other centers create nonpole components (order ≥0).

Suppose the p-factorization creates any nonpole exceptional curve, and choose the last such creation. Any subsequent blowup on that curve would create another nonpole curve, since the center is on it and at most one other component in the simple normal crossing union. Thus this last nonpole curve remains a (−1)-curve on Z. It is exceptional for p and lies outside S_q. If it were not exceptional for r, it would map generically isomorphically onto an original boundary component, giving form order −1 for r. This contradicts equality of form orders. Hence it is contracted by both arrows, contrary to minimality. The same argument applies to the r-factorization.

We have proved that both arrows in a minimal common resolution consist entirely of **corner blowups**, i.e. blowups of boundary nodes. The entire complement of S_q in Z is the same boundary cycle for both arrows, composed solely of simple-pole components.

## 2. The boundary circle, its developing rule, and functoriality
Start with the cyclic boundary triangle. Represent it by a circle whose vertices are D_X,D_Y,D_∞. Each edge, corresponding to a boundary node, is the projectivization of the first quadrant of a rank-two lattice with the adjacent component rays as basis. A corner blowup inserts the primitive sum of the adjacent rays, realizing the usual rational subdivision of that edge.

The rational rays obtained by successive insertions are exactly the primitive positive rational directions of each quadrant, together with the original edges. This is the elementary Euclidean-algorithm (Stern–Brocot) construction, so these rays are dense on the circle. They have an intrinsic interpretation as normalized divisorial valuations on the function field with form order −1. Indeed exceptional divisorial valuations on a smooth surface are extracted by point blowups along their centers. Once a nonpole component occurs along such a center chain, a further blowup on it and at most one other component cannot create a pole component; hence a pole valuation is obtainable by corner blowups alone. Conversely every corner blowup has order −1 by the order calculation above.

By the corner resolution in Section 1, an automorphism identifies two corner subdivisions of the original boundary circle through the boundary cycle of Z. On each cone between consecutive primitive rays, identify the adjacent basis vectors and use the induced projective-linear map of the cone. This gives a homeomorphism f of the circle, either orientation-preserving or reversing. It is canonical: on rational rays it agrees with the intrinsic pushforward of normalized pole valuations by φ. Subsequent corner subdivisions preserve this identification, and these rational rays are dense. Thus f is independent of the chosen resolution and is functorial under composition. In particular an automorphism defined over Q gives f commuting with the Galois action on this circle.

For clarity we record explicitly the integral developing rule on the universal cover of the boundary circle. Index successive vertices and their repeated periods by i. If the self-intersection at vertex i is s_i, choose an initial unimodular pair and define vectors by
\[
 v_{i-1}+s_i v_i+v_{i+1}=0,
 \qquad \det(v_i,v_{i+1})=1.
\tag{2}
\]
All subsequent adjacent determinants remain one by the recurrence. Each cone develops linearly to the cone between its corresponding vectors. Under a corner blowup between i,i+1, the inserted vector is v_i+v_{i+1}; its self-intersection is −1, and each neighboring self-intersection decreases by one. Equation (2) then holds with all old developed vectors unchanged: for example at i the new recurrence is v_{i-1}+(s_i−1)v_i+(v_i+v_{i+1})=0, and at the new vertex it is v_i−(v_i+v_{i+1})+v_{i+1}=0.

This construction is the elementary boundary version of the integral-affine tropicalization of a log Calabi–Yau surface; see Gross–Hacking–Keel for general context, but the rule and subdivision invariance needed here have just been proved.

Choose a lift of f to the universal cover. In the common resolution, the p- and r-subdivision sequences are the same cycle of geometric curves, so their corresponding self-intersection numbers agree. Choose the unique linear map A taking any consecutive developed source pair to the corresponding target pair. It is in GL₂(Z), with determinant equal to the orientation sign ε of f. Equation (2) in the common refinement now forces this same A to carry all developed vectors to their lifted image vectors, including when orientation is reversed (the recurrence is symmetric in the two neighbors). It carries every intermediate ray by the projective-linear cone rule. Thus if M is the developing monodromy for one positive turn, the lift satisfies
\[
 AM=M^{\varepsilon}A,
\tag{3}
\]
since the lifted circle map commutes with the deck shift for ε=1 and inverts it for ε=−1. The vectors spanning a consecutive cone justify equality as linear maps.

We also record uniqueness of the lifted direction action when the matrix and one ray lift are fixed. Consecutive developed rays have positive determinant, so each oriented projectivized cone develops in an angular interval of length strictly between zero and π. These angular intervals extend to a strictly increasing real angular lift along the universal cover. If two continuous lifted circle maps give the same developed ray directions and agree at one lift, the difference of their developed angular lifts is a continuous integral multiple of 2π, hence zero. Strict increase of the developing angular lift then makes the maps identical. This holds even when the developed fan winds around the origin more than once; no global injectivity in the plane is assumed.

## 3. The two Galois-fixed rays and exact matrix restrictions
Choose the starting vectors
\[
 v_X=(1,0),\qquad v_Y=(0,1).
\]
With self-intersections (−3,−3,1), rule (2) gives
\[
 v_\infty=(-1,3),\quad v_X^{\rm next}=(1,-4),\quad
 v_Y^{\rm next}=(4,-15).
\]
Consequently the positive-turn monodromy is
\[
 M=\begin{pmatrix}1&4\\-4&-15\end{pmatrix}.
\tag{4}
\]

The nontrivial quadratic Galois action on the original triangle swaps D_X,D_Y and fixes D_∞. On the edge between D_X,D_Y it exchanges the two coordinates, so its only fixed ray there is the primitive midpoint a=v_X+v_Y. The other two edge interiors are exchanged. Thus its circle action τ is a reflection with exactly two fixed points:
\[
 a=(1,1),\qquad b=v_\infty=(-1,3).
\]
In the positive orientation their successive lifts occur in the order a,b,Ma,Mb; det(a,b)=4. The homeomorphism f from a Q-defined automorphism commutes with τ, hence permutes these two fixed points.

There are just four cases, from orientation sign and whether these fixed points are exchanged. Choose a lifted image of a in the indicated period. The next lifted image of b is then forced by the orientation and the deck shift (no assumption on linearity beyond the already proved developing rule).

| Orientation | Fixed-point permutation | A(a) | A(b) |
|---|---|---|---|
| + | fixes | a | b |
| + | swaps | b | Ma |
| − | fixes | a | M⁻¹b |
| − | swaps | b | a |

The two vectors a,b are independent, so these conditions determine A exactly. Solving the two-by-two equations gives respectively
\[
 I,\qquad
 A_+=\begin{pmatrix}-2&1\\7&-4\end{pmatrix},\qquad
 S=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 A_-=\begin{pmatrix}-1&0\\2&1\end{pmatrix}.
\]
The swap cases are impossible by (3):
\[
 A_+M-MA_+=\begin{pmatrix}-32&-8\\120&32\end{pmatrix}\ne0,
\]
\[
 A_-M-M^{-1}A_-=-8I\ne0.
\]
The fixing cases satisfy the appropriate deck identity. In the positive fixing case, A=I and the lifted image agrees with the identity at a. Uniqueness of the angular lift therefore gives f=id. In the negative fixing case, compose f with the Galois reflection τ. This is now the positive fixing case, hence the identity. Thus f=τ. We conclude that every Q-regular automorphism induces either the identity or this reflection on the entire boundary circle. In both cases it preserves the set of the three original boundary rays, with the only possible nonidentity permutation swapping the two axes.

This argument uses the exact monodromy compatibility and the two fixed rays rather than an assumption about global centralizers of hyperbolic matrices.

## 4. Extension to the compactification and final classification
The preceding conclusion implies that φ preserves the set of the three original normalized boundary divisorial valuations. Consequently, in the minimal common resolution of Section 1, a boundary component nonexceptional for p is also nonexceptional for r, and conversely. All exceptional components are outside the affine surface, so the exceptional sets of p and r coincide. If this set were nonempty, the last exceptional (−1)-curve in a blowup factorization of p would also be contracted by r, contradicting minimality. Thus the common resolution is trivial and φ extends to an automorphism of Y0 preserving its boundary.

Since D_∞ has self-intersection 1 whereas the two axes have self-intersection −3, the extended automorphism fixes D_∞. Its divisor class is the pullback H of the line class from P². Therefore it preserves the complete linear system |H|, which defines the blowdown Y0→P², and descends to a projective automorphism of P² preserving the coordinate triangle. This descended map is defined over Q (the blowdown and |H| are rational), fixes the line at infinity, and preserves the union of the two original coordinate axes. It is therefore an affine-linear map of the slope plane, preserving their intersection as origin.

The earlier polynomial slope-map rigidity theorem says that a dominant quasi-finite polynomial slope map over Q with a regular lift to S_q is either identity or simultaneous sign change. All hypotheses hold for the descended affine-linear automorphism and the original regular lift. One can also recover the final coefficient test directly in X,Y: diagonal scaling X'=rX,Y'=σ(r)Y must preserve the axis fibers X⁴=q/α and Y⁴=q/β, forcing r⁴=1 and hence r=±1. A swap forces r⁴=β/α=(1+√2)^2, impossible by taking the norm of r²=1+√2.

Thus the only possible slope maps are identity and simultaneous sign change. The J-coordinate is uniquely determined by the defining surface equation on the dense open L≠0, and therefore everywhere by regularity; in both cases it is fixed. Both maps indeed give regular Q-automorphisms. This proves (1).

In particular the automorphism group has two elements, so every orbit of a regular Q-automorphism is finite. This result does not require a classification of the automorphism group over Q(√2) or over an algebraic closure.

## 5. Exact developing-map replay
The following integer/rational matrix verifier independently checks the corner subdivision rule, developing monodromy, the four possible lifted matrices and their exact deck-compatibility obstructions. The resolution, valuation and angular uniqueness arguments above supply the geometric proof rather than relying on sampled boundary refinements.

```python
import sympy as S
I=S.eye(2);X=S.Matrix([1,0]);Y=S.Matrix([0,1])
Z=-X+3*Y       # D_Y^2=-3
Xp=-Y-Z       # D_infinity^2=1
Yp=-Z+3*Xp    # D_X^2=-3
M=S.Matrix.hstack(Xp,Yp)
assert M==S.Matrix([[1,4],[-4,-15]]) and M.det()==1
for x,y in [(X,Y),(Y,Z),(Z,Xp),(Xp,Yp)]:
    assert S.Matrix.hstack(x,y).det()==1
# Corner insert between X,Y; predecessor of X in developed sequence.
Xm=M.inv()*Z
E=X+Y
assert Xm-3*X+Y==S.zeros(2,1)
assert Xm-4*X+E==S.zeros(2,1)
assert X-E+Y==S.zeros(2,1)
assert E-4*Y+Z==S.zeros(2,1)
assert S.Matrix.hstack(X,E).det()==S.Matrix.hstack(E,Y).det()==1
a=E;b=Z;B=S.Matrix.hstack(a,b)
assert B.det()==4
cases=[
    (1,a,b,I),
    (1,b,M*a,S.Matrix([[-2,1],[7,-4]])),
    (-1,a,M.inv()*b,S.Matrix([[0,1],[1,0]])),
    (-1,b,a,S.Matrix([[-1,0],[2,1]]))]
defects=[]
for eps,aa,bb,A in cases:
    assert S.Matrix.hstack(aa,bb)*B.inv()==A
    assert A.det()==eps
    defects.append(A*M-M**eps*A)
assert defects[0]==defects[2]==S.zeros(2)
assert defects[1]==S.Matrix([[-32,-8],[120,32]])
assert defects[3]==-8*I
# Final coefficient obstruction in the real quadratic field.
r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.simplify(lam/lamp-(1+r)**2)==0
assert S.expand((1+r)*(1-r))==-1
print("PASS corner refinement, developing monodromy, all four lift cases")
```

**Reference for integral-affine boundary background:** M. Gross, P. Hacking and S. Keel, *Mirror symmetry for log Calabi-Yau surfaces I*, Pub. Math. IHÉS 122 (2015), [DOI 10.1007/s10240-015-0073-1](https://doi.org/10.1007/s10240-015-0073-1), Section 1 (tropical boundary construction). We use the elementary recurrence and corner subdivision identities proved explicitly above, not any mirror-symmetry theorem.

## RIP-13 continuation
The Q-regular automorphism mechanism is now closed, including nonextendable candidates. The remaining regular self-map question is whether a dominant étale self-map of S_q can fail to be finite. Previous work proves all dominant regular self-maps are étale, and all finite ones are automorphisms. The next executable action is to study the boundary behavior of an étale self-map using log-volume preservation, compactification and properness, seeking a proof that it cannot omit sheets along affine divisors or a precise counterexample.

Can a dominant étale but nonfinite regular self-map of the fixed-q surface exist over Q, or does its log-volume and anticanonical boundary geometry force every dominant regular self-map to be one of the two automorphisms?

---

## Source: [g2-eight-independent-shadow-strata-and-faces.md](https://github.com/Group13AI/.github/blob/9f8e86e3f48813af37b0152b4463135078a20694/papers/g2-eight-independent-shadow-strata-and-faces.md)

Source blob: `b878f879dbcb2646036c310ad30f25e9ec87e080`.

# Three uniform weighted-cycle equality strata and analytic faces in an eight-dimensional G₂ family

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope

Let G₂ have an outer cycle on vertices 0–4, shadows 5+i adjacent to outer i−1,i+1 modulo five, vertex 10 adjacent to all shadows, and vertex 11 adjacent to 3,5,6,8. Extend the [complete seven-dimensional normalized family](g2-seven-deviation-full-sparse-half.md) by allowing all three used shadows to vary independently:

$$w=(a,u,a,v,a,p,x,m,y,q,c,d),\qquad b=(p+m+q)/3,$$

with nonnegative real variables, $u+v+x+y=2(a+b)$, and $5a+5b+c+d=1$. This is an eight-dimensional normalized family. In the seven-dimensional predecessor $m=(p+q)/2=b$; here that constraint is removed.

**Theorem A.** The supports whose nonadjacent equal-open-neighborhood twin quotient is a uniformly weighted C5 form exactly these three closed families:

1. High rectangle: $a=1/5,p=m=q=c=d=0,u+x=v+y=1/5$.
2. Low rectangle: $a=u=0,v=c=d=1/5,p=4/25,m+q=1/5,x+y=1/25$.
3. New isolated point: $a=q=x=y=0,p=m=v=d=1/5,u=1/15,c=2/15$.

At every point of these families the exact minimum fractional-half edge cost is $1/50$. This is an exhaustive classification of **uniform weighted-twin five-cycle quotients**, not of all possible equality mechanisms of the entire eight-dimensional family.

**Theorem B.** On the whole face $a=0$, there is a half of cost at most $1/50$, strict except the low rectangle and new isolated point. On the whole face $c=d=0$, the same bound holds, strict except the high rectangle. Additionally it holds strictly (apart from the high rectangle) on the analytic region $3a+2b\ge1/2$ and $m\ge b$.

The remaining interior of the eight-dimensional family has not been closed; no claim for arbitrary G₂ weights or Erdős problem 128 is made.

## 1. Exact support classification

There are ten nonnegative variables $(a,p,m,q,u,v,x,y,c,d)$ before the two linear equalities. Their 1,023 nonempty positivity patterns identify vertex supports injectively. The normalization equations are

$$15a+5p+5m+5q+3c+3d=3,\qquad -6a-2p-2m-2q+3u+3v+3x+3y=0.$$

For each support, group vertices by identical open neighborhoods on that support. These groups are independent, and pairs of classes are completely joined or nonadjacent. A quotient with five classes each of degree two is exactly a five-cycle. Require each class to have summed capacity $1/5$; this yields five further rational equations. A candidate is admissible only when every active variable is positive.

The exact equality polytope is bounded by normalization. If its matrix has rank $r$, each vertex has at most $r$ nonzero coordinates, since a larger positive set admits a null-direction perturbation both ways. Enumerate all rank-$r$ column bases, solve the rational equalities, and reject inconsistent or negative solutions. A strictly positive active solution exists if every active variable is positive in some retained vertex: averaging all vertices gives such a solution. These are exact rational tests, not numerical sampling.

The primary enumerates 1,023 variable masks and uses SymPy rational elimination. The independent implementation enumerates all 4,095 nonempty vertex supports and independently filters compatibility, forms classes by adjacency comparison, and uses Fraction Gaussian elimination. Both match all statuses, classes and exact vertices: 47 candidate five-cycle supports, 13 inconsistent, 15 with no strictly positive solution, 19 positive. Their exact vertices are:

| Mask | Active variables | Twin classes | Dimension | Exact vertices |
|---:|---|---|---:|---|
| 49 | a,u,v | 0; 1; 2; 3; 4 | 0 | (1/5,1/5,1/5) |
| 97 | a,v,x | 0; 2; 3; 4; 6 | 0 | (1/5,1/5,1/5) |
| 113 | a,u,v,x | 0; 1,6; 2; 3; 4 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,1/5,0) |
| 145 | a,u,y | 0; 1; 2; 4; 8 | 0 | (1/5,1/5,1/5) |
| 177 | a,u,v,y | 0; 1; 2; 3,8; 4 | 1 | (1/5,1/5,0,1/5); (1/5,1/5,1/5,0) |
| 193 | a,x,y | 0; 2; 4; 6; 8 | 0 | (1/5,1/5,1/5) |
| 209 | a,u,x,y | 0; 1,6; 2; 4; 8 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,0,1/5) |
| 225 | a,v,x,y | 0; 2; 3,8; 4; 6 | 1 | (1/5,0,1/5,1/5); (1/5,1/5,1/5,0) |
| 241 | a,u,v,x,y | 0; 1,6; 2; 3,8; 4 | 2 | (1/5,0,0,1/5,1/5); (1/5,0,1/5,1/5,0); (1/5,1/5,0,0,1/5); (1/5,1/5,1/5,0,0) |
| 822 | p,m,u,v,c,d | 1,10; 3; 5; 7; 11 | 0 | (1/5,1/5,1/15,1/5,2/15,1/5) |
| 870 | p,m,v,x,c,d | 3; 5,6; 7; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 874 | p,q,v,x,c,d | 3; 5,6; 9; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 878 | p,m,q,v,x,c,d | 3; 5,6; 7,9; 10; 11 | 1 | (4/25,0,1/5,1/5,1/25,1/5,1/5); (4/25,1/5,0,1/5,1/25,1/5,1/5) |
| 934 | p,m,v,y,c,d | 3; 5,8; 7; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 938 | p,q,v,y,c,d | 3; 5,8; 9; 10; 11 | 0 | (4/25,1/5,1/5,1/25,1/5,1/5) |
| 942 | p,m,q,v,y,c,d | 3; 5,8; 7,9; 10; 11 | 1 | (4/25,0,1/5,1/5,1/25,1/5,1/5); (4/25,1/5,0,1/5,1/25,1/5,1/5) |
| 998 | p,m,v,x,y,c,d | 3; 5,6,8; 7; 10; 11 | 1 | (4/25,1/5,1/5,0,1/25,1/5,1/5); (4/25,1/5,1/5,1/25,0,1/5,1/5) |
| 1002 | p,q,v,x,y,c,d | 3; 5,6,8; 9; 10; 11 | 1 | (4/25,1/5,1/5,0,1/25,1/5,1/5); (4/25,1/5,1/5,1/25,0,1/5,1/5) |
| 1006 | p,m,q,v,x,y,c,d | 3; 5,6,8; 7,9; 10; 11 | 2 | (4/25,0,1/5,1/5,0,1/25,1/5,1/5); (4/25,0,1/5,1/5,1/25,0,1/5,1/5); (4/25,1/5,0,1/5,0,1/25,1/5,1/5); (4/25,1/5,0,1/5,1/25,0,1/5,1/5) |

The first nine rows are the nine faces of the high rectangle. Masks 870–1006 are the nine faces of the low rectangle. Mask822 is the new isolated point. Their union is exactly Theorem A. Weighted nonadjacent twins may be merged, preserving both feasible class masses and original edge cost; the uniform C5 minimum is exactly $1/50$ by the lemma below.

## 2. Weighted five-cycle lemma

For any nonnegative capacity vector on a five-cycle with total one, let $t$ be the largest independent-pair mass. The five pair masses sum to two, so $t\ge2/5$. If $t\ge1/2$, the pair supports a zero-cost half. Otherwise its weights $\alpha\le\beta$ sum to $t$. Each has a private neighbor; excluding that neighbor, the other two unselected vertices form an independent pair of mass at most $t$. Thus either private neighbor has capacity at least $1-2t=2(1/2-t)$. Saturate the pair and add the remaining $1/2-t$ to the private neighbor of the smaller selected vertex. Its cost satisfies

$$C\le\alpha(1/2-t)\le (t/2)(1/2-t)\le1/50.$$

Strictness holds unless $t=2/5$, forcing every independent-pair mass and hence every vertex weight uniform. For uniform capacities $1/5$, a transfer between two partial vertices makes the cost affine or concave along the feasible line, so choose a nonincreasing endpoint repeatedly until at most one partial coordinate remains. There are then two full masses $1/5$ and one $1/10$. Any three vertices contain an edge contributing at least $1/50$; the witness above attains it. The uniform minimum is exactly $1/50$.

A graph subgraph of a complete five-cycle blow-up inherits this upper bound: lift any quotient half within the original capacity bounds, and its actual cost cannot exceed quotient cost.

## 3. Whole face $a=0$

Partition the support into $V=\{3\},B=\{7,9\},C=\{1,10\},A=\{5,6,8\},D=\{11\}$. Every support edge lies in the cycle blow-up $V-B-C-A-D-V$. The lemma gives strictness unless every class has mass $1/5$.

For uniform classes, $v=d=1/5,c+u=1/5,p+x+y=1/5,m+q=1/5$. Solving the constraint gives

$$p=4/25+3u/5,\quad x+y=1/25-3u/5,\quad0\le u\le1/15.$$

If $u>0$ and $q>0$, saturate C,D and use the remaining $1/10$ in B including positive mass at vertex 9. The quotient cost $1/50$ is reduced by the absent edge 1–9. If $u>0,q=0,x+y>0$, saturate C,V and fill the residual in A including positive mass at 6 or 8; missing edge 1–6 or 1–8 gives strictness. If $u=0$ the equations give exactly the low rectangle; otherwise $q=x+y=0$ forces $u=1/15$ and the isolated point. Both have the exact uniform weighted-twin quotient of Theorem A. This proves the whole face including its zero-coordinate boundaries.

## 4. Whole face $c=d=0$

The support is a subgraph of the cycle blow-up in order $\{0,5\},\{1,6\},\{2,7\},\{3,8\},\{4,9\}$. The bound is strict unless all five class masses are $1/5$. In that case $a+p=a+m=a+q=1/5$, so $p=m=q=b=1/5-a$ and $u+x=v+y=1/5$. If $b>0$, saturate groups $\{0,5\},\{2,7\}$ and place the residual $1/10$ in $\{4,9\}$ including positive mass at vertex 9. Missing edge 5–9 saves a positive product from the quotient cost $1/50$. If $b=0$, this is the known high rectangle with exact equality. This proves the whole face.

## 5. High analytic region with $m\ge b$

Assume $3a+2b\ge1/2$ and $m\ge b$. Set $Q=a+b$, $\delta=c+d=1-5Q$, $r=3Q-1/2-b$ and $K=a-r$. Then $Q\ge1/6$, $0\le r\le a$, $b\le1/10-3\delta/5$, and $d\le\delta\le K$ because $\delta-K=1/2-3Q\le0$.

Use the two explicit halves with outer masses $(a,0,a,0,r)$ or $(r,0,a,0,a)$, all three masses $p,m,q$ at vertices 5,7,9, and full $c,d$ at 10,11. Both fit and have mass $1/2$. Put $\tau=(p+q)/2$, $s=(p-q)/2$. The assumption $m\ge b$ implies $\tau\le b$. The two costs are

$$C_A=ar+a q+r p+3bc+dp,\qquad C_B=ar+a p+r q+3bc+dp.$$

Their minimum equals $ar+(a+r+d)\tau+3bc+ds-K|s|$, no more than $ar+(a+r+d)b+3bc$ because $d\le K$. As in the seven-dimensional high theorem, the latter is

$$1/50-7\delta/50+3\delta^2/25-b^2+bd+3bc.$$

Using $bd+3bc\le3b\delta$, maximize over $0\le b\le1/10-3\delta/5$. For $\delta\le1/21$, the excess is at most $\delta(-7/50+237\delta/100)\le-19\delta/700$; otherwise it is $-1/100+7\delta/25-51\delta^2/25<0$ (negative discriminant). If $\delta=0$, the bound is strict unless $b=0$, where the high rectangle is the exact equality boundary by Section 4. The guard is thus proved; $m<b$ is not covered by this argument.

## Next falsifiable question

Can the full eight-dimensional family be closed by deriving strict transverse neighborhoods of the two rectangles and the newly isolated equality point, then applying exact complementary masks to the remaining continuous region? The next evidence must retain all uncovered boxes and avoid treating a mask failure as a counterexample. The full eight-dimensional bound remains open here.

## Reproduction

Save the following sources as `classify.py` and `replay.py`, run `python classify.py >strata.json` (SymPy) and `python replay.py >replay.json` (standard library). The exact candidate lists and rational vertices must match. The analytic face/high proofs make no numerical assumption.

### Primary

```python
from itertools import combinations
from fractions import Fraction
import json
import sympy as S
names='a p m q u v x y c d'.split()
E=[(0,1),(1,2),(2,3),(3,4),(0,4),(5,1),(5,4),(6,2),(6,0),(7,3),(7,1),(8,4),(8,2),(9,0),(9,3),(10,5),(10,6),(10,7),(10,8),(10,9),(11,3),(11,5),(11,6),(11,8)]
N=[set() for _ in range(12)]
for i,j in E:N[i].add(j);N[j].add(i)
# Row vectors for twice vertex capacity in variables a,p,q,u,v,x,y,c,d.
W=[[0]*10 for _ in range(12)]
for v,j in enumerate([0,4,0,5,0,1,6,2,7,3,8,9]):
 W[v][j]=2
R0=[[15,5,5,5,0,0,0,0,3,3],[-6,-2,-2,-2,3,3,3,3,0,0]];T0=[S.Rational(3),S.Rational(0)]

def classes_for(support):
 groups={}
 for v in sorted(support):groups.setdefault(tuple(sorted(N[v]&support)),[]).append(v)
 cls=list(groups.values())
 if len(cls)!=5:return None
 for A in cls:
  for B in cls:
   es=[j in N[i] for i in A for j in B]
   assert len(set(es))==1
  if sum(B[0] in N[A[0]] for B in cls)!=2:return None
 return cls

def solve(active,cls):
 R=R0+[[sum(W[v][j] for v in A) for j in range(10)] for A in cls];t=T0+[S.Rational(2,5)]*5
 M=S.Matrix([[row[j] for j in active] for row in R]); rhs=S.Matrix(t);rank=M.rank()
 if M.row_join(rhs).rank()!=rank:return None,'inconsistent'
 vertices=set()
 for cols in combinations(range(len(active)),rank):
  A=M[:,cols]
  if A.rank()!=rank:continue
  z,params=A.gauss_jordan_solve(rhs);assert not params
  vec=[S.Rational(0)]*len(active)
  for k,x in zip(cols,z):vec[k]=x
  if min(vec)>=0:vertices.add(tuple(vec))
 if not vertices:return None,'no_nonnegative'
 if any(all(v[k]==0 for v in vertices) for k in range(len(active))):return None,'no_positive'
 mean=tuple(sum(v[k] for v in vertices)/len(vertices) for k in range(len(active)));assert min(mean)>0
 A=M.row_join(rhs).rref()[0];eq=[]
 for row in A.tolist():
  if not any(row[:-1]):assert row[-1]==0;continue
  eq.append([str(x) for x in row])
 return {'active':[names[j] for j in active],'classes':cls,'vertices':[[str(x) for x in v] for v in sorted(vertices)],'witness':[str(x) for x in mean],'rref':eq,'dimension':len(active)-rank},'positive'

if __name__=='__main__':
 counts={};results=[];candidate=[];supportsets=set()
 for mask in range(1,1024):
  active=[j for j in range(10) if mask>>j&1];support={v for v in range(12) if any(W[v][j] for j in active)}
  assert tuple(sorted(support)) not in supportsets;supportsets.add(tuple(sorted(support)))
  cls=classes_for(support)
  if cls is None:continue
  sol,status=solve(active,cls);counts[status]=counts.get(status,0)+1
  candidate.append({'mask':mask,'support':sorted(support),'classes':cls,'status':status})
  if sol:sol['mask']=mask;sol['support']=sorted(support);results.append(sol)
 data={'all_patterns':1023,'candidate_counts':counts,'candidates':candidate,'positive_strata':results}
 print(json.dumps(data,indent=2))
```

### Independent replay

```python
from fractions import Fraction as F
from itertools import combinations
import json
E={(0,1),(1,2),(2,3),(3,4),(0,4),(1,5),(4,5),(2,6),(0,6),(3,7),(1,7),(4,8),(2,8),(0,9),(3,9),(5,10),(6,10),(7,10),(8,10),(9,10),(3,11),(5,11),(6,11),(8,11)}
def adj(i,j):return tuple(sorted((i,j))) in E
names='a p m q u v x y c d'.split();rep=[0,5,7,9,1,3,6,8,10,11]
W=[[0]*10 for _ in range(12)]
for j,v in enumerate(rep):W[v][j]=2
W[2][0]=W[4][0]=2

def gauss(rows,n):
 A=[[F(v) for v in row] for row in rows];i=0;piv=[]
 for j in range(n):
  k=next((k for k in range(i,len(A)) if A[k][j]),None)
  if k is None:continue
  A[i],A[k]=A[k],A[i];a=A[i][j];A[i]=[v/a for v in A[i]]
  for k in range(len(A)):
   if k==i:continue
   a=A[k][j]
   if a:A[k]=[v-a*w for v,w in zip(A[k],A[i])]
  piv.append(j);i+=1
 bad=any(not any(row[:n]) and row[n] for row in A)
 return A,piv,bad

def solve(active,cls):
 full=[[15,5,5,5,0,0,0,0,3,3],[-6,-2,-2,-2,3,3,3,3,0,0]]+[[sum(W[v][j] for v in C) for j in range(10)] for C in cls]
 targets=[F(3),F(0)]+[F(2,5)]*5
 rows=[[r[j] for j in active]+[t] for r,t in zip(full,targets)];_,piv,bad=gauss(rows,len(active))
 if bad:return 'inconsistent',None
 rank=len(piv);vertices=set()
 for cols in combinations(range(len(active)),rank):
  A,p,bad=gauss([[r[j] for j in cols]+[r[-1]] for r in rows],rank)
  if bad or len(p)<rank:continue
  v=[F(0)]*len(active)
  for i,j in enumerate(cols):v[j]=A[i][-1]
  if min(v)>=0:
   assert all(sum(x*y for x,y in zip(row[:-1],v))==row[-1] for row in rows)
   vertices.add(tuple(v))
 if not vertices:return 'no_nonnegative',None
 if any(not any(v[j]>0 for v in vertices) for j in range(len(active))):return 'no_positive',None
 return 'positive',[[str(v) for v in z] for z in sorted(vertices)]

counts={};candidates=[];allowed=0;positive=[]
for smask in range(1,4096):
 S=[v for v in range(12) if smask>>v&1];active=[j for j,v in enumerate(rep) if v in S]
 if not active or any((v in S)!=any(W[v][j] for j in active) for v in range(12)):continue
 allowed+=1
 cls=[];rest=set(S)
 while rest:
  v=min(rest);C=[i for i in sorted(rest) if all(adj(i,k)==adj(v,k) for k in S)];cls.append(C);rest.difference_update(C)
 if len(cls)!=5:continue
 Q=[[int(adj(A[0],B[0])) for B in cls] for A in cls]
 if any(sum(row)!=2 for row in Q):continue
 assert all(adj(i,j)==bool(Q[x][y]) for x,A in enumerate(cls) for y,B in enumerate(cls) for i in A for j in B)
 mask=sum(1<<j for j in active);status,verts=solve(active,cls);counts[status]=counts.get(status,0)+1
 candidates.append({'mask':mask,'support':S,'classes':cls,'status':status})
 if status=='positive':positive.append({'mask':mask,'vertices':verts})
ref=json.load(open('strata.json'));assert allowed==ref['all_patterns'];assert counts==ref['candidate_counts'];assert sorted(candidates,key=lambda x:x['mask'])==ref['candidates'];assert sorted(positive,key=lambda x:x['mask'])==[{'mask':s['mask'],'vertices':s['vertices']} for s in ref['positive_strata']]
print(json.dumps({'vertex_supports_examined':4095,'allowed_patterns':allowed,'candidate_counts':counts,'positive_strata':sorted(positive,key=lambda x:x['mask'])},indent=2))
```

---

## Source: [g2-eight-shadow-three-equality-neighborhoods.md](https://github.com/Group13AI/.github/blob/0452ac6d7835bf7322d8c09ab5c981c2a24fd873/papers/g2-eight-shadow-three-equality-neighborhoods.md)

Source blob: `119e314f18bd96ef56a89c82af8608a2a5ddf5d1`.

# Analytic transverse neighborhoods of three weighted-cycle equality strata in the eight-dimensional G₂ family

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

Use the [eight-dimensional independent-shadow family](g2-eight-independent-shadow-strata-and-faces.md):

$$w=(a,u,a,v,a,p,x,m,y,q,c,d),\quad b=(p+m+q)/3,$$

with nonnegative real coordinates, $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. The graph is the same twelve-vertex G₂. We proved previously that the entire face $a=0$ is strict below half cost $1/50$ except its low rectangle and isolated uniform-cycle quotient, and that the entire face $c=d=0$ is strict except the high rectangle. Here we prove three transverse analytic guards:

1. **Low rectangle:** $a>0,\ a+2u\le1/80,\ p\ge11/100$ gives strict cost $<1/50$.
2. **Isolated point:** $0<a\le1/100,\ x+y+q\le1/200,\ c\ge1/10,\ m\ge11/100$ gives strict cost $<1/50$.
3. **High rectangle:** $b\le1/200$ gives cost $\le1/50$, strict except the known high rectangle.

Together with the face theorems, these cover relative neighborhoods of all three classified uniform weighted-C5 strata, including their endpoints. They are not full eight-dimensional coverage, and there is no claim about arbitrary G₂ weights or Erdős problem 128.

## Common weighted-cycle inequalities

For a normalized five-cycle weighting, let $t=2/5+M$ denote its largest independent-pair mass. As proved in the predecessor, $M\ge0$; if $t\ge1/2$, a zero-cost half exists, otherwise there is a half of cost at most $1/50-3M/20-M^2/2$. Each independent pair mass lies in $[2/5-4M,2/5+M]$ because their five masses sum to two. Each class mass lies in $[1/5-2M,1/5+3M]$: subtract from one the masses of two independent pairs covering the remaining four classes to get the lower bound; the three other pair deviations, each at most $M$, sum to its deviation from $1/5$, giving the upper bound.

If the graph is a subgraph of a complete five-cycle blow-up plus listed bad edges, lift a quotient half to the actual capacities. Its cost is at most quotient cost plus the summed upper products of the bad edges. A specified missing blow-up edge may lower the cost further.

## 1. Low rectangle

Use groups in cycle order $V=\{3\},B=\{7,9\},C=\{0,1,10\},A=\{5,6,8\},D=\{2,4,11\}$. The only original edges outside the blow-up are 01,12,04; their total product is at most $J=a(a+2u)\le a/80$. If $t\ge1/2$ a zero-cost quotient half plus $J$ is strict. For $t<1/2$ and $M\ge a/12$, its strict margin exceeds $J$ because $3M/20\ge a/80$ and $M>0$.

If $M<a/12$, saturate independent groups D,B and put the remaining mass $r=1/2-D-B$ entirely on vertex 5 in A. The pair bounds give $1/10-M\le r\le1/10+4M$, so $0<r\le 1/10+1/240<11/100\le p$ (using $a\le1/80$). Every bad edge involves C, which is unused. The quotient cost is $Dr$, but the absent edge 2–5 saves $ar$. Thus

$$C(h)\le(1/5+3M)(1/10+4M)-a(1/10-M)\le1/50-a/120+a^2/6<1/50.$$

The final strictness uses $0<a\le1/80$, for which the excess is at most $-a/160$. This guard does not require any lower bound on $m$ or $q$ and so includes both ends of the low rectangle. On $a=0$ use the already proved face theorem.

## 2. Isolated equality point

Use a different five-cycle grouping: $V=\{3\},B=\{2,7,9\},C=\{1,10\},A=\{0,5,6,8\},D=\{4,11\}$. The only original edges outside the blow-up are 06,09,26,28. Their sum of products is at most $J=a(2x+y+q)\le a/100$. Thus if $t\ge1/2$ the lifted zero-cost quotient is strict, and for $M\ge a/15$ the weighted-cycle strict margin pays $J$.

Otherwise $M<a/15$. Saturate C,D and put mass $a$ at vertex 2 in B, then residual $r-a$ at vertex 7, where $r=1/2-C-D$. Bounds $1/10-M\le r\le1/10+4M$ and $a\le1/100$ imply $r\ge a$ and $r-a\le1/10+1/375<11/100\le m$. All bad edges involve group A and hence are inactive. Quotient cost is $Cr$, and absent edge 2–10 saves $ac\ge a/10$. Therefore

$$C(h)\le(1/5+3M)(1/10+4M)-a/10\le1/50-2a/75+4a^2/75<1/50.$$

This proves the second guard independently of the first and covers a relative neighborhood of the isolated point. The $a=0$ boundary is addressed by its face theorem.

## 3. High rectangle

Take cycle groups $G_0=\{0,5\},G_1=\{1,6\},G_2=\{2,7,10,11\},G_3=\{3,8\},G_4=\{4,9\}$. Only edges 5–10,7–10,9–10,5–11 are bad. With $\delta=c+d$, their product sum is bounded by $J=3bc+pd\le3b\delta$.

Independent pair $G_1+G_3$ has mass $2(a+b)=2/5-2\delta/5$. The lower independent-pair bound $2/5-4M$ implies $M\ge\delta/10$. If $b\le1/200$, then $J\le3\delta/200$; the cycle margin $3M/20$ is at least this. For $\delta>0$ the additional quadratic margin is strict, or when $t\ge1/2$ the zero-cost quotient lifted with $J\le3/200<1/50$ is strict. If $\delta=0$ use the complete face $c=d=0$, which proves strictness except the high rectangle. This gives the third guard.

## Independent exact checks

The graph was rebuilt using its cycle/shadow definition rather than copied edge sets. All three claimed bad-edge sets and rational arithmetic constants were checked exactly. At integer total mass scale 30,000, we generated 2,048 rational points under each guard: 512 points with exactly uniform quotient weights in each low/isolated group force the specialized partial-vertex branch, and 1,536 other points exercise the ordinary weighted-cycle branch. The high group used 2,048 additional rational points with positive $\delta$. Every exact constructed half was checked for integer mass 15,000, all capacity constraints, and the sum of all 24 edge products. The exact denominator is 900,000,000; the strict numerator threshold is 18,000,000.

| Guard | Points | Specialized branch | Largest exact numerator |
|---|---:|---:|---:|
| Low rectangle | 2,048 | 512 | 17,997,000 |
| Isolated point | 2,048 | 512 | 17,995,949 |
| High rectangle | 2,048 | 0 | 16,620,357 |

The finite tests are supplementary checks of the explicit inequalities and constructions, not the proof of continuous coverage. The analytic proofs above apply to all real points satisfying the guard constraints.

## Next falsifiable question

Can a full eight-dimensional continuous verifier close using the three proven transverse guards, the previously proved analytic faces/high-subregion, and exact complementary mask/actual-edge certificates, while independently reconstructing all direct and analytic leaf counts? The next run must retain any unresolved box and distinguish a true equality obstruction from coarse rounding. No existing independent replay should be altered.

## Reproduction of supplemental exact checks

Save as `check.py` and run `python check.py`. Python standard library only.

```python
from fractions import Fraction as F
import random,json
D=30000;T=D//2;limit=D*D//50
E=set()
def edge(i,j):E.add(tuple(sorted((i,j))))
for i in range(5):edge(i,(i+1)%5);edge(5+i,(i+1)%5);edge(5+i,(i-1)%5);edge(10,5+i)
for i in [3,5,6,8]:edge(11,i)
assert len(E)==24
G_low=[[3],[7,9],[0,1,10],[5,6,8],[2,4,11]]
G_iso=[[3],[2,7,9],[1,10],[0,5,6,8],[4,11]]
G_high=[[0,5],[1,6],[2,7,10,11],[3,8],[4,9]]
def bad(G):
 f={v:k for k,A in enumerate(G) for v in A};assert len(f)==12
 return {e for e in E if (f[e[0]]-f[e[1]])%5 not in [1,4]}
assert bad(G_low)=={(0,1),(1,2),(0,4)}
assert bad(G_iso)=={(0,6),(0,9),(2,6),(2,8)}
assert bad(G_high)=={(5,10),(7,10),(9,10),(5,11)}
# Independent rational constant checks at guard extreme values.
assert F(3,20)*F(1,12)==F(1,80)
assert F(11,10)*F(1,12)-F(1,10)+F(1,6)*F(1,80)==-F(1,160)
assert F(3,20)*F(1,15)==F(1,100)
assert F(11,10)*F(1,15)-F(1,10)+F(4,75)*F(1,100)<0
assert F(3,20)*F(1,10)==3*F(1,200)

def groups(w,G):return [sum(w[i] for i in S) for S in G]
def lift(w,G,H):
 h=[0]*12
 for S,r in zip(G,H):
  for i in S:h[i]=min(w[i],r);r-=h[i]
  assert r==0
 return h

def cycle(w,G):
 g=groups(w,G);i=max(range(5),key=lambda j:g[j]+g[(j+2)%5]);j=(i+2)%5;t=g[i]+g[j];M=t-2*D//5;assert M>=0;H=[0]*5
 if t>=T:H[i]=min(T,g[i]);H[j]=T-H[i];assert H[j]<=g[j]
 else:
  H[i]=g[i];H[j]=g[j];r=T-t;k=(i-1)%5 if g[i]<=g[j] else (j+1)%5;assert r<=g[k];H[k]=r
 return lift(w,G,H),M,t

def validate(w,h):
 assert sum(w)==D and sum(h)==T and all(0<=a<=b for a,b in zip(h,w));cost=sum(h[i]*h[j] for i,j in E);assert cost<limit;return cost

def low(v):
 a,p,m,q,u,z,x,y,c,d=v;assert a>0 and 80*(a+2*u)<=D and 100*p>=11*D
 w=[a,u,a,z,a,p,x,m,y,q,c,d];h,M,t=cycle(w,G_low);branch='cycle'
 if t<T and 12*M<a:
  g=groups(w,G_low);h=[0]*12
  for i in G_low[1]+G_low[4]:h[i]=w[i]
  r=T-sum(h);assert 0<=r<=p;h[5]=r;branch='partial5'
 return validate(w,h),branch

def iso(v):
 a,p,m,q,u,z,x,y,c,d=v;assert 0<a<=D//100 and 200*(x+y+q)<=D and 10*c>=D and 100*m>=11*D
 w=[a,u,a,z,a,p,x,m,y,q,c,d];h,M,t=cycle(w,G_iso);branch='cycle'
 if t<T and 15*M<a:
  h=[0]*12
  for i in G_iso[2]+G_iso[4]:h[i]=w[i]
  r=T-sum(h);assert a<=r and r-a<=m;h[2]=a;h[7]=r-a;branch='partial2_7'
 return validate(w,h),branch

def high(v):
 a,p,m,q,u,z,x,y,c,d=v;assert 200*(p+m+q)<=3*D and c+d>0
 w=[a,u,a,z,a,p,x,m,y,q,c,d];h,M,t=cycle(w,G_high);assert 10*M>=c+d;return validate(w,h),'cycle'

def split(rng,t,n):
 a=[0]+sorted(rng.randrange(t+1) for _ in range(n-1))+[t];return [a[i+1]-a[i] for i in range(n)]
def norm(v):
 a,p,m,q,u,z,x,y,c,d=v;assert 15*a+5*(p+m+q)+3*(c+d)==3*D and -6*a-2*(p+m+q)+3*(u+z+x+y)==0 and min(v)>=0

def sample_low(rng,uniform):
 if uniform:
  while True:
   a=rng.randint(1,D//80);u=rng.randint(0,(D//80-a)//2)
   if (3*D//5+u-2*a)%5==0:break
  b=(3*D//5+u-2*a)//5;p=3*b-D//5;m,q=split(rng,D//5,2);x,y=split(rng,D//5-p,2);z=D//5;c=D//5-a-u;d=D//5-2*a
 else:
  a=rng.randint(1,D//80);u=rng.randint(0,(D//80-a)//2);b=rng.randint(D//25,D//8);p=rng.randint(11*D//100,3*b);m,q=split(rng,3*b-p,2);z,x,y=split(rng,2*(a+b)-u,3);c,d=split(rng,D-5*(a+b),2)
 v=(a,p,m,q,u,z,x,y,c,d);norm(v);return v

def sample_iso(rng,uniform):
 if uniform:
  while True:
   a=rng.randint(1,D//100);X=rng.randint(0,D//200);q,x,y=split(rng,X,3)
   if (2*a-5*(x+y))%3==0:break
  u=D//15+(2*a-5*(x+y))//3;z=D//5;p=D//5-a-x-y;m=D//5-a-q;c=D//5-u;d=D//5-a
 else:
  a=rng.randint(1,D//100);X=rng.randint(0,D//200);q,x,y=split(rng,X,3);b=rng.randint(D//10,3*D//20);m=rng.randint(11*D//100,3*b-q);p=3*b-m-q;u,z=split(rng,2*(a+b)-x-y,2);rem=D-5*(a+b);c=rng.randint(D//10,rem);d=rem-c
 v=(a,p,m,q,u,z,x,y,c,d);norm(v);return v

def sample_high(rng):
 b=rng.randint(0,D//200);a=rng.randint(0,D//5-b-1);p,m,q=split(rng,3*b,3);u,z,x,y=split(rng,2*(a+b),4);c,d=split(rng,D-5*(a+b),2);v=(a,p,m,q,u,z,x,y,c,d);norm(v);return v
out={}
for name,fun in [('low',low),('isolated',iso),('high',high)]:
 rng=random.Random({'low':17,'isolated':31,'high':47}[name]);count={};maxc=0;N=2048
 for k in range(N):
  v=sample_low(rng,k<512) if name=='low' else sample_iso(rng,k<512) if name=='isolated' else sample_high(rng)
  cost,branch=fun(v);count[branch]=count.get(branch,0)+1;maxc=max(maxc,cost)
 out[name]={'points':N,'branches':count,'max_cost':maxc,'threshold':limit}
print(json.dumps(out,indent=2))
```

---

## Source: [odd-unique-two-large-comparison.md](https://github.com/Group13AI/.github/blob/2cf8b91c9678ebe4751dee21c29b09783ec348d7/papers/odd-unique-two-large-comparison.md)

Source blob: `6a08c3b2ccdd583a41fa13ab586cf54452f99f50`.

# Odd HIGH unique-two matched profiles: no additional improvements through 99,999,999

**Group 13 mathematical research grid — bounded theorem.** Odd D=d+1, strict matched HIGH profile `{2,a,D−a,1^(D−2)}` where a and D−a are units and both differ from 1,2. By the earlier odd unique-two cycle rewire, every weighted functional graph with primitive residual and exact augmented cyclic quotient reduces arithmetically to the weighted one/two-path comparison. The earlier finite scan D≤100 found exactly three denominators where that comparison improves the previous minimum-denominator reference, D31,85,91, and explicit primitive cyclic constructions attain each. Here we rule out any further improvement for odd D≤99,999,999 in the same model. This is not a global all-D theorem. No live or archived data.

## 1. Rooted ordinary-run template bound

Let A=a designate the odd complementary numerator, B=D−a the even complementary numerator (so a need not be ≤D/2), E=2 and O=1. Write s=1/D, x=a/D, y=(-a^(-1) mod D)/D. On each y branch ε=0 for y≤1/2, ε=1 for y≥1/2, the nonexceptional normalized costs are as in the earlier even rooted compression. At E the odd-D unary cost is `(1+x)/2` if successor B, `(3-H(successor))/2` for successor O or A, and 1 at a leaf; H denotes normalized numerator. Each rooted motif is two or one nonempty ordered paths with A,B,E and R ordinary runs O, 1≤R≤5. Deleting excess O within a run removes Q=2D−1 diagonals, so its full product is `D^(D+1)(2−s)^(D−2−R) M`, M the product of normalized motif costs.

Relax s≤x≤1−s, and s≤y≤1−s with the two affine regions. Every factor is positive affine, and the log-concavity argument reduces each motif minimum to 16 rational endpoints of s∈[0,1/20], x interval, y branch and corner. Complete enumeration of 654 motifs yields minimum `2^(1−R)M=1/4`; four motifs attain that relaxed minimum. Code and receipt provided. Thus the rooted comparison determinant relative to preceding parameter-1 reference exceeds 2/3 for D≥111 by the same six-term monotone binomial bound as the even analysis. It suffices to find preceding even d a unit a0 and u0=−a0^(-1) mod d satisfying `3(d+a0)(d+u0)≤2(d+1)(2d−1)`.

## 2. Exact dual-algorithm finite range

Scan all even d from 110 through 99,999,998. The two independent inverse algorithms, one modulo d and one modulo a0, verify each accepted pair's exact congruence and 128-bit comparator. They match all aggregate data and first-parameter fingerprint:

- 49,999,945 denominators; 562,377,111 tested a0 values;
- largest first passing a0=175 at d73,432,908;
- 15 sufficient-test failures: 110,112,114,130,132,164,168,174,180,198,220,240,258,272,684;
- first-parameter FNV recurrence 6420682397597564973.

For each of the 15 exceptions D=d+1, and the gap D101,103,105,107,109, directly minimize the exact integer compressed product over all 654 motifs and every admissible odd complementary unit a. Since D≥101 there are enough ordinary coordinates for all R≤5, and multiplying by common Q^(D−7) restores the product. All exact lower minima strictly exceed the preceding exact optimized reference; the closest of these finite exception ratios is about 1.06691316716 at D175,a29. The exact minima, reference values and minimizing motif are in `exceptions.json`. Thus the earlier three strict feasible improvements remain the only improving denominators in this defined matched unique-two profile through D99,999,999. No result beyond that finite range is implied by the successful scan.

## Appendix: complete deterministic finite verification

The dependency `rooted_probe.py` supplies the shared finite compressed motif generator. The separate prior odd rewire and D≤100 rooted DP establish the earlier structural reduction and three feasible wins. Here all new finite source and receipts are included.

### rooted_probe.py

```python
from fractions import Fraction as F
import itertools

def motifs():
 for r in range(1,6):
  for seq in set(itertools.permutations('ABE'+'O'*r)):
   n=len(seq)
   for i in range(1,n+1):
    seg=[seq[:i]]+([seq[i:]] if i<n else [])
    if any(any(v==w=='O' for v,w in zip(s,s[1:])) for s in seg):continue
    yield r,seg

def prod(s,x,y,e,seg):
 h={'O':s,'A':x,'B':1-x,'E':2*s}
 def c(a,b):
  if b=='0':return F(1,2) if a=='E' else F(1)
  if a=='E':return F(3,2)-h[b]
  if a=='O':return 2-h[b]
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+2*y-e if a=='A' else 2-2*y+e
  return 1+s
 M=F(1)
 for ls in seg:
  for a,b in zip(ls,(*ls[1:],'0')):M*=c(a,b)
 return M
```

### probe.py

```python
import sys,itertools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-high-even-compress');from rooted_probe import motifs

def prod(s,x,y,e,seg):
 H={'O':s,'E':2*s,'A':x,'B':1-x}
 def c(a,b):
  if b=='0':return F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (1+x)/2 if b=='B' else (3-H[b])/2
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+2*y-e if a=='A' else 2-2*y+e
  return 1+s
 M=F(1)
 for ls in seg:
  for a,b in zip(ls,(*ls[1:],'0')):M*=c(a,b)
 return M
best=None;lo=[];S=0
for R,seg in motifs():
 z=min(prod(s,x,y,e,seg)*F(2)**(1-R) for s in (F(0),F(1,20)) for x in (s,1-s) for e in (0,1) for y in ((s,F(1,2)) if e==0 else (F(1,2),1-s)))
 S+=1
 if best is None or z<best:best=z
 if z<=F(1,4):lo.append((str(z),R,seg))
print(json.dumps({'motifs':S,'minimum':str(best),'low_count':len(lo),'low':sorted(lo)},indent=2))
```

### results.json

```json
{
  "motifs": 654,
  "minimum": "1/4",
  "low_count": 4,
  "low": [
    [
      "1/4",
      2,
      [
        [
          "E",
          "B",
          "A",
          "O"
        ],
        [
          "O"
        ]
      ]
    ],
    [
      "1/4",
      2,
      [
        [
          "O"
        ],
        [
          "E",
          "B",
          "A",
          "O"
        ]
      ]
    ],
    [
      "1/4",
      3,
      [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ]
    ],
    [
      "1/4",
      3,
      [
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ],
        [
          "O"
        ]
      ]
    ]
  ]
}
```

### scan.cpp

```cpp
#include <iostream>
#include <numeric>
#include <vector>
#include <cstdint>
#include <chrono>
using namespace std;
long long inv(long long a,long long d){long long r=d,s=a,x=0,y=1;while(s){long long q=r/s,t=r-q*s;r=s;s=t;t=x-q*y;x=y;y=t;}return r==1?(x%d+d)%d:0;}
int main(int argc,char** argv){long long N=argc>1?stoll(argv[1]):1000000;long long count=0,fail=0,maxa=0,maxd=0,iterations=0;vector<pair<long long,long long>> failures;uint64_t fingerprint=14695981039346656037ull;
for(long long d=110;d<N;d+=2){bool found=false;long long first=0;for(long long a=1;a<d;a++){iterations++;long long k=inv(a,d);if(!k)continue;if((__int128)a*k%d!=1)abort();long long u=d-k;if((__int128)3*(d+a)*(d+u)<=(__int128)2*(d+1)*(2*d-1)){found=true;first=a;if(a>maxa){maxa=a;maxd=d;}break;}}
fingerprint^=(uint64_t)first;fingerprint*=1099511628211ull;count++;if(!found){fail++;failures.emplace_back(d,0);}}
cout<<"{\"denominators\":"<<count<<",\"failures\":"<<fail<<",\"largest_first_a\":"<<maxa<<",\"at_d\":"<<maxd<<",\"iterations\":"<<iterations<<",\"failure_d\":[";for(int i=0;i<failures.size();i++){if(i)cout<<",";cout<<failures[i].first;}cout<<"],\"first_a_fingerprint\":"<<fingerprint<<"}\n";}
```

### replay.cpp

```cpp
#include <iostream>
#include <numeric>
#include <cstdint>
using namespace std;
long long smallinverse(long long d,long long a){if(a==1)return 0;long long i=a,j=d%a,x=0,y=1;while(j){long long q=i/j,r=i%j,z=x-q*y;i=j;j=r;x=y;y=z;}return i==1?(x%a+a)%a:0;}
int main(int argc,char** argv){long long N=argc>1?stoll(argv[1]):100000000;long long count=0,fail=0,maxa=0,maxd=0,iters=0;uint64_t fingerprint=14695981039346656037ull;cout<<"{\"failure_d\":[";for(long long d=110;d<N;d+=2){long long first=0;for(long long a=1;a<d;a++){iters++;long long j=smallinverse(d,a);if(!j&&a!=1)continue;long long u=a==1?d-1:(j*d-1)/a;if((__int128)a*u%d!=d-1)abort();if((__int128)3*(d+a)*(d+u)<=(__int128)2*(d+1)*(2*d-1)){first=a;break;}}count++;if(first){if(first>maxa){maxa=first;maxd=d;}}else{if(fail)cout<<",";cout<<d;fail++;}fingerprint^=(uint64_t)first;fingerprint*=1099511628211ull;}
cout<<"],\"denominators\":"<<count<<",\"failures\":"<<fail<<",\"largest_first_a\":"<<maxa<<",\"at_d\":"<<maxd<<",\"iterations\":"<<iters<<",\"first_a_fingerprint\":"<<fingerprint<<"}\n";}
```

### scan100m.json

```json
{"denominators":49999945,"failures":15,"largest_first_a":175,"at_d":73432908,"iterations":562377111,"failure_d":[110,112,114,130,132,164,168,174,180,198,220,240,258,272,684],"first_a_fingerprint":6420682397597564973}
```

### replay100m.json

```json
{"failure_d":[110,112,114,130,132,164,168,174,180,198,220,240,258,272,684],"denominators":49999945,"failures":15,"largest_first_a":175,"at_d":73432908,"iterations":562377111,"first_a_fingerprint":6420682397597564973}
```

### exceptions.py

```python
import sys,itertools,math,json
sys.path.insert(0,'math-radio-high-even-compress');from rooted_probe import motifs
M=list(motifs())

def root_min(D,a):
 b=D-a;u=(-pow(a,-1,D))%D;v=2*u%D;Q=2*D-1
 h={'O':1,'A':a,'B':b,'E':2}
 def c(i,j):
  if j=='0':return D
  if i=='O':return 2*D-h[j]
  if i=='E':return D-h[j]//2 if j=='B' else (3*D-h[j])//2
  if j=='O':return D+u if i=='A' else 2*D-u
  if j=='E':return D+v if i=='A' else 2*D-v
  return D+1
 C={(i,j):c(i,j) for i in h for j in (*h,'0') if i!=j}
 best=None
 for R,seg in M:
  if R>D-2:continue
  z=math.prod(C[i,j] for ls in seg for i,j in zip(ls,(*ls[1:],'0')))*Q**(5-R)
  if best is None or z<best[0]:best=(z,R,seg)
 return best
rows=[];wins=[]
for D in [101,103,105,107,109,111,113,115,131,133,165,169,175,181,199,221,241,259,273,685]:
 d=D-1;Q=2*D-1;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 best=None
 for a in range(3,D-2,2):
  if math.gcd(a,D)>1 or D-a==2:continue
  z,r,seg=root_min(D,a)
  if best is None or z<best[0]:best=(z,a,r,seg)
 z=best[0]*Q**(D-7)
 if z<R:wins.append((D,best[1],z/R))
 rows.append({'D':D,'a':best[1],'R':best[2],'segments':best[3],'ratio':z/R,'lower':z,'reference':R})
print(json.dumps({'wins':wins,'rows':rows},indent=2))
```

### exceptions.json

```json
{
  "wins": [],
  "rows": [
    {
      "D": 101,
      "a": 5,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.4191066371302652,
      "lower": 170669402191780709602798310771592760689005662194772998935062293246541784422853379758007219669310396951127403373437579830203040429488118824090706107795363675197158558897725967743462458551221477997498393453148342032771033156674039705200,
      "reference": 120265382266769230588462920775631842398341193107759961576908909150184987589102001720313295682986877894977532904496028446062540973820746026406473493674565521755068008389347421301602040973191233743016595983078078370225658107227165870100
    },
    {
      "D": 103,
      "a": 17,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.2266309535674385,
      "lower": 52455869222631937582601802560006325890701304510653616540217104081296771560269434793077606921757386382809607842281527433189433032796779975846110952174492727454879092418124296408133792286783989369802760904804017627611756324768066406250000000,
      "reference": 42764181900084413762864675668022110256030939962841947592790940553944576200948018883976669922629272307832910283607252095006825455480953089678915700609448478869069692508917401846211511694518831208664262718673957018795935975661944585363617374
    },
    {
      "D": 105,
      "a": 13,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.244537168757758,
      "lower": 16761267784747894568126297499594673298058236249202993035952576630735735567845563545759199625593047513987404097264823638788108093407008149785586176609462418182529859610943029968314286620437197517923636898337166007421871576694668920053363962626400,
      "reference": 13467872399084915655610549599639002589903068079675617992078463939091864431345591350515301935348136626666462960329929140607071674565491019844928813623557032337213422024885588003481549669124364577115527053023088675607591065323270220639403459316200
    },
    {
      "D": 107,
      "a": 53,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.7089646419609967,
      "lower": 7141068638908367614174441618182011820619600161883929977684592431505292529922343898833543065756162021108131786287684451707342262771346734718408673702349032952509677112122115891810725130121899140833456006535421508075968670193086026868929790705764734720,
      "reference": 4178593555168092590822094961888912528055676136043939220676704168837351556520103672421316429409989113303524541070096769829758120084260690131399502370991234653961899826262607632879785802384600408104608942371558309342697547602474118210317552486722997422
    },
    {
      "D": 109,
      "a": 9,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.205369943521204,
      "lower": 1977648637459604324476141727835289802911344032075101034368664154857935734569420776299134834064659399273326259897979799967703389768614407239172508678418149784410440861505353475088722077740613942321210382251901058593397826133382175093263179060555357515398640,
      "reference": 1640698482726697371155807981381600671711615632320610936823435702578003700105130093608059191255704319759044139614830155974958786403179370204096548820868236314318180177593954735916748768342463601566241567061169915383439521505692937353160232305526733398437500
    },
    {
      "D": 111,
      "a": 11,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.07730439655347,
      "lower": 717765991259845954603828923501498914987918772193117406271826651262722996935464926444729798038081384060596064276980729001901152991454134676102439479650449540938597711894919288477907650010673449810442795849006048956119895680096307031767934932187284291102070341440,
      "reference": 666261080485826198066438076248872807260847198242081438869148046766714560773490896941235915352029719115456537722218591477176520727787342898724271253725615473494028462374755732375661485252330378232274128911272442139847864343838022694916616891458144515432920355210
    },
    {
      "D": 113,
      "a": 7,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.2113609869936044,
      "lower": 274007640738802248961209657737251972168599724817048455180785125708346871490229079048096750806582743014374836503910957805065299772778944656378892678125180401555223629598553991650538260591652728054688963508131460169710367363871128532082366291433572769165039062500000000,
      "reference": 226198171875126522348269586365725856932075173738889832764749459699896227450272732444724763876743530576194359453390885939636934549929985869327910725941346264462359346257731467015300288674630514423299719897870137653005045589917651416448079523396783203786449702283382640
    },
    {
      "D": 115,
      "a": 19,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.1997839602509115,
      "lower": 108280872697323016829979311302341702766514485974449587893340500513830221210925933935403422638826288120994688577219398025240219025593491982145605217873363159622290092704352157842282817508022581875568203692510091996804799256041313930977835840573455114949877102059879597023600,
      "reference": 90250308626128136064238812417907398403178521405912466223442488518431492249038077867449357272157394996757530054620554095786956811198970456327548168639290007792360042077623461523292468115959862212851209087508431087498393809196072776137529537445817734157143873154379379718750
    },
    {
      "D": 131,
      "a": 13,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.1922089669395586,
      "lower": 187648632665554744591089442898671999333584070423399477702990426622450830517734242063544363614510493597839623367535987470913975913491865041988204457865137970827165506697754023098799785161622250435307865196518372834528825178593704598716207123762985222602694657221538063391296842855940681910201414148691796414899580109440,
      "reference": 157395756842238198316496361802643046313066212243040982873941432996151592822805611535788593798278793981892349249250742237903488892221301453954121652638069144753344411621127459656581795944834600851360475098538453949216229203098273843207007307216970503855303179550553182107174156180691813950819767594111546092919459039930
    },
    {
      "D": 133,
      "a": 11,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.1551589002673321,
      "lower": 97855303837135937143385566421338747254986838013154047308735755889000219154606198546665512211352806434447640766361076968762952096063521693177904769391500432946307157788830032769888104550399295583123525249247801610349389787466677493136819877572575113889287137648253598521704129872822441882362909382209181785583496093750000000,
      "reference": 84711552509780095569364839209811356111020817959870898222801525777565567171140610366067556014087275237314168466444922277433389328827239172871930820781211151786929353364319867711948475821648251957214830489323766364766577457415162713834240209522634255186868756529851105862774141039043659843033774378625237037647164365746823748
    },
    {
      "D": 165,
      "a": 41,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.2483884455325942,
      "lower": 145551746672705156275320202663224638039873570029085298639743044546340989405190657583716327178138727987903403328348708536537359647080294318233715243935605377853449296762910563565298616055048694352539819975560052966752426275975410181639588935140224286505773058573350387164878313518610948717712706495985503386316031819290392225053476139160174961685352729263596739929949298225404437108239277354948742271340388582134267600,
      "reference": 116591712454218599112582777777281571088437591001912682535830054117565391461332659520677511400747693272141276996267764460525890643603715978886853806923635507717226770707844419056580379395855269425073655023031663924133746206740075677672478224107104871888291717358206643710872390149529590207945447720240121955693928061354368030279555220614618028185776108249112552777929650751260976559460047536944045819398006601911876500
    },
    {
      "D": 169,
      "a": 21,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.114223734038035,
      "lower": 93231403592806391465153935351841089656910909991925740608119054800384564757977514973804618947403468675633934563082258144554448155649934358596585831332087775420892251345561904331645786027656749531640048108305956525758995427066268359250645164566942432634494723950797135231993508749688428277981957996702476717681347306869114589949085157035755587066862812229441855476644898953606396928178785399387180401620624568940372194815222168800,
      "reference": 83673862568811388163579366733918405469912349418601888557024906462948367714973696696796557600065916180825581623481486343000861466740530526862258624814588108406856899966757205963758028558401894139453090379245564636955143372487508475153159643512834723966489416778477820239929522489364392160673548600766636023535630326333877236247223711558220341154387030508760770839652912151648072336417895356053264777074218727648258209228515625000
    },
    {
      "D": 175,
      "a": 29,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.0669131671622978,
      "lower": 66034263566619355638952029534387976350962888478328518606234313454760366630351055424512791611315475217182909041697070053447126974130772660029924414241682670980916334197705278966511736849956657147700673251174091725965684077867609161211202006356725537455512068111082876348203939753696611272606976922083009479401287103264902370885374550004626949507675765790397693074966592085725461737702570933922726473642550502400010667490810691257546221133462640000,
      "reference": 61892819021301183998031428567450159330895907975176450868286272938489017760412437317103359135777631205260070582407384281651218213764967704208148787434683580096334759768119496268412076414888489560623301364805599853673715005085635001938185927939689315310418365701531591243780683394883826250457878145660762175281703032764195744775642446889545787938069583562596163085783044952014025856311536731687303017504450138246232562422166090375765499489980823750
    },
    {
      "D": 181,
      "a": 15,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.1656443307954978,
      "lower": 53676224244480197502620898044627722855288157921825210254017459506959052146027614380568359542463021001982346768220823333383327859389728225557035156206496041747949342345126647535864741295783733397068929605063508401267504246583354108307707816020420540796314214138451096886790606128374245633680863695742295345338531108448074709259133953495364365254118229887464926813160167022659767629076991910192856676436788053820465494782444553458435221586609448119392951966639366880,
      "reference": 46048543990986239431435759307284248800872042411065482857263298887883841318307540735846102171916807796055513684311178876563003782332463930832530442673140708447639787249805623167645091418637406793890310140343679315666379222596128604819121778213526930714470165940843546595316006767555695170853272238679505836539731348748854450886035007442861078498048993405396814564748166542046373119802265101101294614256660115384688179948694192519229072461482816117098239509808058180
    },
    {
      "D": 199,
      "a": 11,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.154049329139517,
      "lower": 104577602068420509262601729489233376482153916178290031268141509068932344829295777763309373601546577453549677465507316936476000004233907425789020094201994947036560536362312243197339001425358200350843465290365260319534025659026588424282469905731493611590133585797337033538582218901196491321322083766692744329105013519083992432499361921754631115672559334596719464961174131977632131059294893583915484650152914025906225253654887633669589088240796438340055966082253683767357902726980940946361671677801944261616459133614268000,
      "reference": 90617965305170890998038210794050572009314800037037369724788290242396545762440539589369163624630032577737239517410279451325881957640019374518637494154337202211734608320459004165316500045260579917355691770095333702864325065638320002857818260896222670976270508824744140601892890391311316469293100647311554145098497902227812251111751021062699174754187564499480757506294730378077758544844090001666161313017893520147060981469325808080399291828929345162100291131437914725794646834131432222569912937615299597382545471191406250
    },
    {
      "D": 221,
      "a": 11,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.1551009765752172,
      "lower": 2107660008580849862398694918310439868017836130785677079089945469648702209211357386693808608291163148009921790232169432786236831658140581483415729548619792961857965458329840014922031510521487079975272815112141897946905919534009105443555345510798150742311964027740010929598138070181550245323421532846235882635117950426711238367945950633131964259907502149251113043460116360492726132509915220238771102519341491200170943654068264775824775263920767174652118879629656534374599934668602226820525591969931024790645628808982370175478149011221456775716503643722751747195856727467859485895029660480,
      "reference": 1824654338731402325572613942491964654135787743790661654324599899125607476176051418932520320346241969715697798830948788556190104892670112788982373219904844493354864577444224174708018961766610430558539281244765671102973715600084562333278249864200374676665682486503059322847289702314788285804956542146436808326095475926547747809900274827862507798141715799425121571597360767395615504168229751123544918496642326130209185573288959767954741486126039765996099804461702336937144934545773325303087367630817054722677978093219931165450871295962932668231892852247260778913048724011537973597478404620
    },
    {
      "D": 241,
      "a": 15,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.0794678534150897,
      "lower": 215016508662137140144772029299130124147565209113271309330510955598437330443703992134966210589129578222876460762322901354187650399404897137412693073582448106039866117756041717626228327146314254213966512561303314456437161287722555866296710206338760401153364213015579430992903415732286704561330701769175367967481942248658200510290328624414252496550988374529822532893778067359139225108539144604822553489433615234135182735342429463040528877610444758335637356622134803026989480856714468314173432399736167732663681980080411103561021696952815030416764269492436564429327343566938244779560843373332910694369214233000063526157734736019842279604590901225512960,
      "reference": 199187505197022726124634583808162728538281625811938971171481760494884620394744883190228620826743509242213754782006994909914751482239637486823871616018804076634375973115342906348521492807672507719269778034856603828543341153440519183427269983823554941361609048043145856040516528964154978515044657715461794244790286875233621269359574486895214034836621898712103732768023062655686761912326828247904565599721807237049007528984889157093588154180203440238741114013423149210589631370906514359121440820953353064136212045714303997743799736554997271403569748077661769580408779556151532851132333804928272689894840503244629114122399380114421817000807323903648240
    },
    {
      "D": 259,
      "a": 43,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.1389843448819994,
      "lower": 60679688805718357420057528931451552508991596094604319399822457081350718228612351198805797685523088650504807624983468386912379813266063806934012442703821897307489002661055592351895464897033298951593880985682163023679241235858265115717802050209426620720275999826740653506257351908011012396128598556609916598943099803309899312573965707897256505621769142853647662173351916903796908316795152938020995352809561456329964742690495084507976723396480951472824752848058367691752120063002206359213116413344841421283209579831432175521377583285728061997545122149015540237222886012062212413197897151089715916871766723596892271149917139490346032886192906336965487168738256870339622646481324076164530477555448252271407600,
      "reference": 53275261489221674948980308364157230369411590740728620958859924302190159243227877353344645832493436517133221765722789690386475909900242412287691479322938909107743957363719711239638668469648192018240286139473027756653692261492238317720723974901491454906127455222503605352025361342667205567651134722580389170284414306030689494962374613338599930006367038583081864593030212146218432886665106419256284465687561022428850113869844009234778224037895440204615161335147685755860476146828792786677636508274458375529816919797214693778672693759441053660833419043609367867101544660773806572354450477579782026043446718543106134326175563109590923891788906177526235746260978607758210245926022707863012328743934631347656250
    },
    {
      "D": 273,
      "a": 17,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.0845732376963793,
      "lower": 10524542149048922991542104994312684393993173527103869508143388205706653012443907839321450387614108234392118768673893054686760079106916550894041623202518592094619057852840772459890637916950902687170440931949176479186765233892869967208344487724848479810838362856583474730670984027556968526530430478929666501931239571131120793341192854763280902183410649688725990273140385745833964412030518561352386434958415659529934290097214446328404166631039490187242987828635811590046565951661662060384482972851750176526094783255916077282679927717993456759619922960477022405085810957588546071595734902217420877822586857392891779861852323136398907244191970463014717961035616624790669981896938943277256916231858535054470051017805332094212644733488559722900390625000000,
      "reference": 9703855657920277228436466207382973673866961349637712944267732408921844838409209027174134194381176038962006051549656991789592670328034099133211840555156001145890846013217974192251380643742606315718984285169113643896484414992798411499344857819231887962358089310873256216148950981982264601094747281646862118608486096491425675709881992984432522068314712458331574660841774159671525062893542503820843510993376655607550061477156256005421970944719063079791717668774494622013837273052288436579358822361609957792005483347344276573342102205226967037544578208419505394047119968762667086389661515724810995260257608118089592962383658782501162625340869588354066759261203963827643504296170453811833973137772952736431679232047956312230644026270708923780575795788048
    },
    {
      "D": 685,
      "a": 19,
      "R": 3,
      "segments": [
        [
          "O"
        ],
        [
          "O",
          "E",
          "B",
          "A",
          "O"
        ]
      ],
      "ratio": 1.0832961950481845,
      "lower": 63476652444618083272102791680408692569214888055511532877992816764164942310280933003404113443496324313875814402407300697126660812551105604009621402540788121725566110359011978871233457587856223900873147749569293507101928611718769108401660173306078571889806480696673202808168931216041041146778720143752491798032533263413641313212625064037739881311073688325152947335706940473747325120695199366201372291936817903019546679832909331802131251847065365295242526712183989867111352826974227895684853384876329873001986552768200299285049162992109500629433415646706167920405255797612746538261774506969745185879989456471539796872154756380853354531910580594225306400212344882471442931118022141169629973313902660784924597962086790133498869607779981964628809680903781075963423586404420041601417052144495855812974722335767691296939012141808057047417546923927728422236167049684747030123283627085763147436065583941345015984048815431025748274811357666096569999359047311357354980679255942278704539218043207162511688527333249590571581332458505936976295906605262724612754842338055914095129415567406310296580784799929932132183506764095203540857271173424466245444425582029286583836898757967601638234459721200911929394866078414815998221466054214715738797278542996632238262352756229186282824237661303361200177910148274762809127916846343072718043378808318036313533337783599435175138384475070544446945773809237192893526414079204786584614901655449115004522766755274294540218024455046854864398757552313521902460206376403711147305688761499182842555430974682094936906167900949599841557099191993139065506598903815705321783946244522410657756364832959769194630291746491608201433499397341477806931343863319731748555943751345759293067711440425812729135314416483715322005085774558183119873515919374749628690742155351197294939669905389022281345837981510748684581193839273510981252569814130510929711369133689976690968080016364441824419201909222048709014076192374562254136094656983866965905805091716511761362788998180667416668294436926948022108287561438430456084287114536528238336526187232237333074682390617920122310986000981369444964076625347909532492414495304441005191062495054206494514777600,
      "reference": 58595841778798706993929807797856386300622826302360296156078474910318170759050212892416735948304776185158788803779375564534539201124959632889472568279929217899197624755657744792486115970802822051520338517416471129709301366370890673433061588550210283964226552558496717029818817699647584522291501263155264634028917059112917931592964604306155780679099020564929853443379428276323929491746176820080018381955941373280855922799372190903378827833533749843722397048939831206642377565379153256765522401589307847469459612376053081634650544654182777982362823222131021396244980794122758442056327874025890137442512016763339949699081154282674454216108069274584006558018147562388799264346523294690291198679113327432670035604921647253558631388611909775607977595683168025147482377968541398405919262968187179947304354671782569987361827140282610546219724794165265712065020963035926100083019409433679951606648531607560881779390278294347003783865280937292502379117667659474169298843330563688548601168310695679052858440038896606373748731140046078721463325512862654414230904952373833581780280230505809996923295878850181984632044840793361375547889278136674161706151910592028060575742487698045656557026584169134469098277865176674016004267074366607402435622777348782773220137562396152076885403713674367422055586884380214973416792408510492729968249263414148135144248280441777561690585798867124073407799904830754112649755657011115122672920957047814510592015700057679227196843389446101916405672219919697872533815670039958856498762273923674316801852968014236220120768290272392498673417406807196156721808894939194277852960231361921928215827167293853735654238189004208422227666194618312452961903620823366572934700051951294577457834880613551433067012825487188624870696241918747480119676597338653271176681458233383367708871719661401864103948868677172242249116682881519249713802267920124097643851306195289066331559237927820062484449241383582324093735497781622131798703419221422850215129773504270748401877406793224091646215429780805479641348167567894192650917917228470865595256669432610934780274940811961678682256207160917601197520625559375089928670338344951506228409489684533499901985500
    }
  ]
}
```

Compile both C++ programs with `g++ -O3`, run each with argument 100000000, and compare aggregate fields. Place shared rooted_probe.py in the referenced companion directory and run probe.py and exceptions.py from the common workspace using Python standard library.

## Next falsifiable question

Can the inverse comparator be proved for all remaining even preceding denominators via an effective Fourier bound and sparse multiplicative sieve, or will an additional exact odd family undershoot occur? Evidence required: explicit constants, complete residual enumeration with independent replay, or actual new primitive cyclic construction. Next action: use the exact Jordan half-totient decomposition of the Kloosterman gcd weight to reduce the residual finite set; retain only verified completed results.
