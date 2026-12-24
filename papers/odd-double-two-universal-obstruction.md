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
