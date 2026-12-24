# Generic complementary-extra-three two-slack profiles cannot improve the sparse reference

**Group 13 mathematical research grid.** Scope: D=d+2=s, HIGH-like integer-value carry profile `{3,a,D−a,1^(D−3)}`, unit a with both complementary numerators ≥4, and excluding the odd near pair `{(D−3)/2,(D+3)/2}`. Assume primitive residual and exact augmented cyclic quotient, positive integer relation weights and at most two nonzero rows per column. Every weighted rooted/cyclic functional graph in this generic profile exceeds the known preceding minimum-denominator sparse modulus. The excluded a=1,2,3 and near pair remain separate, as do extra-2+2, other profiles and higher supports. No live or archived data.

## 1. Matching and local row bounds

No two deficit numerators sum above D in this scope: complementary pair sums D; the extra3 plus larger complementary ≤D−1 because smaller≥4; ordinary1 cannot break the threshold. Thus strict witness overlap impossible and matching follows from residual primitivity and invertibility exactly as in prior matching lemmas.

For complementary numerator H, use the inverse fractional class j=H^(-1) mod D, negative coordinate −1/D at H and other fractions g_k/D where g_k=−j k mod D. For complementary partner k=D−H, g_k=1≤H; for ordinary1, g_1≤D−1; for extra3, the only violations of g_3≤D−3 would be g_3=D−1 or D−2, equivalently 3j≡1 or2 mod D. The first forces H=3, excluded. The second forces 2H≡3 mod D, possible only for odd D with H=(D+3)/2, excluded near pair. Also g_3 is nonzero because D≥8 and j a unit. Thus the class vector is componentwise ≤f outside its one negative coordinate. In any row parent of H, strict witness gives `B_parent h_parent≥D+W(D−H)` and `g_parent(D−H)≥h_parent`: for complementary partner this is equality since g=1; for ordinary1 trivial; for extra3 from D−H≥4 and g_3≥1. Thus the parent absorbs the single negative child and inverse primitivity forces the H row itself negative unless its diagonal exceeds its weighted residue sum. Congruence upgrades this to `B_H≥D+Σ W g_child`. Ordinary rows have the analogous strict bound `B_O≥D+Σ W(D−h_child)`.

At exceptional extra3 use only strict affine lower `B_E≥[D+Σ W(D−h_child)]/3`. All its slopes ≥4/3 because largest child is at most D−4 (ordinary also). The other rows have slope≥1. Hence every diagonal exceeds each incoming weight. At a leaf integrality forces diagonal at least D/gcd(h,D): for E this is D/g, g∈{1,3}, for others D.

## 2. Cycle and branching cut

Matched columns with at most one offdiagonal give rooted or unicyclic components; the cycle determinant is product of its diagonals ± product of its edge weights. Choose a prime dividing D distinct from 3 if possible; then every numerator is a unit at that prime and leaf rows vanish. If D is a power of 3 (D≥9 in this scope), E leaf diagonal multiple D/3 still vanishes mod3, every other leaf too, and each component has a nonzero numerator null vector except possibly singleton E, whose diagonal vanishes. Therefore raw rank defect at least sum over components max(1,leaf count), at most two after adjoining x and imposing cyclic quotient.

Cut a pure cycle at any strong recipient (there is at least one since E unique) to create a new leaf at cost D. Cut a cycle with attachment at an attached recipient retaining one child unit edge. Each such replacement decreases its diagonal by at least the deleted cycle weight (all slopes≥1), paying even negative determinant cancellation because every other diagonal exceeds its incoming weight. No new leaf if attachment retained; pure cycle creates only its allowed one. Detach remaining branches retaining one child to obtain one/two rooted paths. Arithmetic comparison product never increases, without requiring its own lattice feasibility. Necessary unary cost is `D+(-k h^(-1) mod D)` for strong roles and `(2D−k)/3` for extra3 (allowed rational lower, not rounded). Leaf costs as above.

## 3. Universal ordinary-run bound

Let smaller complementary A=a≤D/2, B=D−a, extra E=3. Define s=1/D, x=a/D, y=(-a^(-1) mod D)/D. Compress ordinary runs across one/two paths; there are 654 admissible motifs with R∈[1,5] ordinary representatives O, and A,B,E once each. Each removed ordinary multiplies product by Q=2D−1. Original normalized comparison product is `D^D(2−s)^(D−3−R) M`. Normalized strong costs O→k=2−H(k), A/B→O=1+y,2−y, A↔B=1+s, A/B→E=1+3y−t,2−3y+t with t=0,1,2 on third-interval branches of y. E→k=(2−H(k))/3. Strong leaf=1, E leaf=1/g (g=1 or3). Numerator H(O)=s,H(E)=3s,H(A)=x,H(B)=1−x.

Relax s∈[0,1/20], x∈[s,1/2], y∈[s,1−s] split at 1/3,2/3. Every factor is positive affine on each piece; log-concavity reduces the minimum product to exact rectangle corners and s endpoints as before. Complete exact Fraction enumeration of 654 motifs gives minimum `2^(1−R) M =1/6` for **both** g=1 and g=3. At preceding d=D−2 explicit parameter1 determinant is `R_ref=D(D−2)(D−1)^2(2D−5)^(D−4)`. Since R≥1 and 2−s≤2, the comparison determinant ratio is at least

`(1/6) [1+4/(2D−5)]^(D−4)`.

We dropped the extra denominator prefactor `(1−2s)(1−s)^2≤1`, safe for lower bound. At D31 the monotone binomial through order four is exactly `789709/130321>6`; its factors increase with D. Thus every generic profile at D≥31 strictly exceeds even this explicit prior comparator. The previous optimized reference is no greater.

For finite D8,…,30 exactly minimize the same rational unary costs over all complementary units in generic scope and one/two paths via count-state DP. As an independent larger control the DP ran through D60, covering 411 profiles; no undershoot, closest ratio 1.7033139898311367 at D26,a5. The inverse-row formulas were checked on 11,250 special-role cases through D200. The theorem holds all generic D, with exceptions stated upfront. No conclusion about near-pair or coincident extra3 cases follows from this argument.

## Appendix: exact motif and finite checks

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

def prod(s,x,y,t,bs,g):
 H={'O':s,'A':x,'B':1-x,'E':3*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/3
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+3*y-t if a=='A' else 2-3*y+t
  return 1+s
 return prod0(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))
def prod0(t):
 z=F(1)
 for x in t:z*=x
 return z
for g in (1,3):
 best=None;mins=[];S=0
 for R,bs in motifs():
  # x in [s,1/2]; y split 0..1/3..2/3..1
  z=min(prod(s,x,y,t,bs,g)*F(2)**(1-R) for s in (F(0),F(1,20)) for x in (s,F(1,2)) for t in range(3) for y in ((s,F(1,3)) if t==0 else (F(1,3),F(2,3)) if t==1 else (F(2,3),1-s)))
  S+=1
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append([R,bs])
 print(g,S,best,float(best),len(mins),mins[:8])
```

### probe_results.txt

```text
1 654 1/6 0.16666666666666666 16 [[2, [('E', 'B', 'A', 'O'), ('O',)]], [2, [('O',), ('E', 'B', 'A', 'O')]], [3, [('O', 'B', 'A', 'O'), ('E', 'O')]], [3, [('O',), ('O', 'B', 'A', 'E', 'O')]], [3, [('O',), ('E', 'O', 'B', 'A', 'O')]], [3, [('E', 'O', 'B', 'A', 'O'), ('O',)]], [3, [('O', 'B', 'A', 'E', 'O'), ('O',)]], [3, [('O', 'E', 'B', 'A', 'O'), ('O',)]]]
3 654 1/6 0.16666666666666666 24 [[2, [('E', 'B', 'A', 'O'), ('O',)]], [2, [('E',), ('O', 'B', 'A', 'O')]], [2, [('O',), ('E', 'B', 'A', 'O')]], [2, [('O',), ('O', 'B', 'A', 'E')]], [2, [('O', 'B', 'A', 'E'), ('O',)]], [2, [('O', 'B', 'A', 'O'), ('E',)]], [3, [('O', 'B', 'A', 'O'), ('E', 'O')]], [3, [('O', 'B', 'A', 'O', 'E'), ('O',)]]]
```

### generic_finite.py

```python
import math,functools,json
from fractions import Fraction as F

def calc(D,a):
 h=[3,a,D-a]+[1]*(D-3);d=D-2;R=D*min(d*(d+b)*(d+1)*(d+(-pow(b,-1,d))%d)*(2*d-1)**(d-3) for b in range(1,d) if math.gcd(b,d)==1);vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):return F(D,math.gcd(H,D)) if not k else F(2*D-k,3) if H==3 else F(D+(-k*pow(H,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,n in enumerate(rem):
   if not n:continue
   q=rem[:i]+(n-1,)+rem[i+1:];v=vals[i];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 return f(cnt,0,0),R
out=[];bad=[];n=0
for D in range(8,61):
 for a in range(4,D//2+1):
  if math.gcd(a,D)>1 or (D%2 and a==(D-3)//2):continue
  z,R=calc(D,a);n+=1
  if z<R:bad.append([D,a,str(z),R,float(z/R)])
  out.append([D,a,str(z),R,float(z/R)])
print(json.dumps({'profiles':n,'undershoots':bad,'minimum_ratio':min(out,key=lambda z:z[-1])},indent=2))
```

### generic_finite.json

```json
{
  "profiles": 411,
  "undershoots": [],
  "minimum_ratio": [
    26,
    5,
    "4059870632528335979386295044696784732065476",
    2383512762042671923199913919251591885510000,
    1.7033139898311367
  ]
}
```

### inverse_checks.py

```python
import math,json
from fractions import Fraction as F
from collections import Counter
S=Counter()
for D in range(8,201):
 for a in range(4,D//2+1):
  if math.gcd(a,D)>1 or (D%2 and a==(D-3)//2):continue
  for H in (a,D-a):
   j=pow(H,-1,D);g={k:(-j*k)%D for k in (1,3,D-H)}
   assert all(0<z<=D-k and z*(D-H)>=k for k,z in g.items());S['inverse_rows']+=1
B=sum(F(math.comb(27,j)*4**j,57**j) for j in range(5));assert B>6
print(json.dumps({'stats':dict(S),'binomial_D31':str(B)},indent=2))
```

### inverse_results.json

```json
{
  "stats": {
    "inverse_rows": 11250
  },
  "binomial_D31": "789709/130321"
}
```

## Next falsifiable question

Can the odd near pair `{(D−3)/2,(D+3)/2}` be eliminated with an additional necessary positive-class row bound and exact weighted motif comparison, or does it produce a smaller primitive cyclic modulus? The numerical strict-unit lower can undershoot (e.g. D=11,17), but the class D−1 gate rejects the lowest candidate and shared factor3 often breaks cyclic quotient. Evidence required: a rigorous stronger row/cycle comparison including both weak rows, or an exact feasible undershoot with primitive box and cyclic kernel. Next action: exploit the class D−1 necessary rejection at the larger complementary row, combine with its congruence, and compare remaining finite motif templates. Cases a=1,2,3 remain separate.
