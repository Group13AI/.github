# Universal sparse functional-graph obstruction for the noncomplementary two-slack family

**Group 13 mathematical research grid.** Scope: odd D=d+2=s≥7, carry profile `{4,D−2,1^(D−2)}`, primitive integral balanced residual x=A f, exact augmented cyclic quotient, positive integer shared weights and at most two nonzeros per column. We prove every rooted or cyclic functional graph exceeds the earlier minimum-denominator sparse reference. This complements the two explicit primitive path constructions (which were realizations but not improving). D5 is the overlapping complementary-extra profile and is not used in this theorem; dense relation matrices and other two-slack families remain separate. No live or archived data.

## 1. Strict matching and a necessary strong row

Write C for numerator4 and B for numerator D−2, O for ordinary1. The only h-pair with sum>D is C,B. As before every nonzero relation column needs a strict witness by residual primitivity, and a failed matching would force the C and B witnesses to be a single shared row r; ordinary witness sets cannot overlap any column.

For unit B=D−2 at odd D, inverse class j=(D−1)/2. Choose λ_B=−1/D, λ_C=2/D, λ_O=(D+1)/(2D). These are congruent to j f modulo integers, and λ≤f for D≥7. Therefore y=Aλ is balanced integral ≤x, neither zero nor x, and must have a negative row. At shared r let M be C coefficient, N B coefficient, S sum of ordinary entries. Strict C witness gives `(D−4)M+2N+(D−1)S≤D(M−1)`, implying N<2M. Hence `D y_r=2M−N+(D+1)S/2>0`. A negative row t elsewhere must contain B with weight W at least `D+Σ_(other columns) g_i A_ti`, where g_C=2 and g_O=(D+1)/2≥2. Therefore W≥D+2Σother entries. Using f_B=2/D and others ≤(D−1)/D, we get

`x_t≤2W/D+(D−1)(W−D)/(2D) = (D+3)W/(2D)−(D−1)/2 < W`.

So t is a second strict B witness, contradicting failure of matching. This matching result does not use column sparsity; the rest of the proof does.

Now use the same inverse class in the matched functional graph. Only the B diagonal row and its parent can obtain a negative contribution. For any possible parent numerator k=C or O, its g_k satisfies `g_k(D−h_B)=2g_k≥k`. The parent's strict row inequality then gives `B_parent g_k>W`, offsetting the incoming negative weight. Thus primitivity forces the B row negative, and row congruence gives the necessary lower

`B_B≥D+Σ W g_child` with g_C=2,g_O=(D+1)/2.

Ordinary rows satisfy `B_O≥D+Σ W(D−h_child)`. C's own inverse class may fail; use only strict row bound `B_C≥[D+Σ W(D−h_child)]/4`. All row bounds are affine with positive intercept. Their slopes exceed one except a possible B child of C, where slope is 1/2.

## 2. Exact cycle cancellation despite the half-weight slope

On a cycle where C receives B, C's diagonal exceeds half its incoming weight. Its next parent receives C and is either ordinary with slope D−4≥3, or B with slope g_C=2. Thus parent's diagonal exceeds twice its incoming weight. Every other row has diagonal/weight ratio>1. Product of cycle diagonals is greater than product of cycle weights, and the same adjacent two-ratio argument pays for any cycle cut: if deleting edge entering C, a half-weight reduction times the other diagonal product suffices because parent ratio>2; if deleting into C's parent, its slope≥2 compensates C ratio>1/2; for any other cut row, both ratios are among the remaining rows. When C does not receive B the ordinary ratio argument applies.

The raw rank-defect argument uses any odd prime dividing D; every numerator h is a unit (D odd, h4 and D−2 units). Sum over components max(1,leaf count)≤2 after adjoining x to obtain cyclic quotient. Cut each pure cycle at a strong ordinary/B recipient and make it a leaf of diagonal D; a pure cycle has at least one strong row. Cut any attached cycle at a recipient with an attached child, retain one unit attached edge, and replace diagonal by unary affine lower; the decrease is at least its incoming cycle slope times that edge's weight. The preceding ratio proof shows this pays even negative determinant cycle cancellation. Other branches may be detached retaining a child, with no extra leaf; pure cuts consume the one component defect unit. The resulting forest has ≤2 leaves and can reduce to one/two paths while retaining one child at any branch. All original determinants therefore are at least the minimum product over one/two paths with costs

`c(h,0)=D`,
`c(1,k)=2D−k`,
`c(D−2,k)=D+[-k(D−2)^(-1) mod D]`,
`c(4,k)=(2D−k)/4`.

The weak C unary value is allowed rational; it need not itself satisfy congruence since this is a lower comparison only.

## 3. Universal ordinary-run compression

Compress ordinary O-runs in one/two paths to one O representative each. The two special symbols B,C appear once each, so 1≤R≤4 ordinary runs. With s=1/D, normalized costs are as follows: ordinary O→O=2−s, O→B=1+2s, O→C=2−4s; B→O=(3+s)/2, B→C=1+2s; C→O=(2−s)/4, C→B=(1+2s)/4; leaf=1. Every row factor is positive affine on s∈[0,1/20]. Let M be the product over compressed paths. The full normalized product is `D^D(2−s)^(D−2−R) M`, since support size is now D rather than D+1.

Enumerate all 76 compressed motifs (one/two nonempty paths, B,C once each, O-run representatives separated within paths). Independent enumeration by distributing B,C across paths and inserting optional O at each gap yields exactly the same set. Exact Fraction endpoints s=0,1/20 prove `2^(2−R) M≥1/4`; min occurs at `O | O B C O`, or the reverse path order, at s=0. Log-concavity gives the real-interval result.

The earlier minimum-denominator explicit parameter-1 reference at d=D−2 has scaled determinant `R_ref=D(D−2)(D−1)^2(2D−5)^(D−4)`. Thus the determinant ratio is at least

`[(2−s)^(2−R) M / ((1−2s)(1−s)^2)] [1+4/(2D−5)]^(D−4)`.

For D≥21, s≤1/20. If R=1 then `(2−s)^(2−R)≥(39/40)2^(2−R)`; for R≥2 the stronger factor one holds. The denominator prefactor is ≤1. Therefore ratio≥`(39/160)[1+4/(2D−5)]^(D−4)`. The binomial through order two has nondecreasing terms in D and at D21 equals exactly `6061/1369>160/39`. Hence the ratio exceeds one throughout D≥21. This explicit comparator is no smaller than the prior exact minimum-denominator optimum, so no improvement is possible.

For the remaining D7,9,…,19 use exact rational count-state DP over one/two paths with the same unary costs and compare to the exact optimized reference, not merely parameter1. All seven pass; closest ratio ≈2.458994709 at D7. Exact minima and minimizing sequences follow in the finite receipt. This proves the claimed all-D≥7 noncomplementary profile obstruction for arbitrary weighted functional graphs and automatic matching.

## Appendix: complete motif and exact finite verifiers

### probe.py

```python
import itertools,json,math
from fractions import Fraction as F

def motifs():
 for R in range(1,5):
  for seq in set(itertools.permutations('BC'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def prod(s,bs):
 def c(h,k):
  if k=='0':return F(1)
  if h=='O':return {'O':2-s,'B':1+2*s,'C':2-4*s}[k]
  if h=='B':return {'O':(3+s)/2,'C':1+2*s}[k]
  return {'O':(2-s)/4,'B':(1+2*s)/4}[k]
 return math.prod(c(h,k) for row in bs for h,k in zip(row,(*row[1:],'0')))
if __name__=='__main__':
 best=None;lo=[];S=0
 for R,bs in motifs():
  S+=1;M=min(prod(s,bs)*F(2)**(2-R) for s in (F(0),F(1,20)))
  if best is None or M<best:best=M;lo=[]
  if M==best:lo.append([R,bs])
 print(json.dumps({'motifs':S,'minimum':str(best),'minimizers':lo},indent=2))
```

### replay.py

```python
from fractions import Fraction as F
import itertools,json,math
from probe import motifs,prod

def independent():
 out=set()
 for n in (1,2):
  for sp in ('BC','CB'):
   for counts in itertools.product(range(3),repeat=n):
    if sum(counts)!=2:continue
    off=0;parts=[]
    for k in counts:
     b=sp[off:off+k];off+=k;pp=[]
     for bits in itertools.product((0,1),repeat=k+1):
      v=tuple(x for i in range(k) for x in (('O',b[i]) if bits[i] else (b[i],)))+(('O',) if bits[k] else ())
      if v:pp.append(v)
     parts.append(pp)
    for bs in itertools.product(*parts):
     R=sum(z.count('O') for z in bs)
     if R:out.add((R,bs))
 return out
M={(R,tuple(bs)) for R,bs in motifs()};assert M==independent();n=0
for R,bs in M:
 for s in (F(0),F(1,20)):assert prod(s,bs)*F(2)**(2-R)>=F(1,4);n+=1
for D in range(7,102,2):
 j=pow(D-2,-1,D);g={k:(-j*k)%D for k in (1,4)};assert g=={1:(D+1)//2,4:2};assert all(z<=D-k and 2*z>=k for k,z in g.items())
B=1+F(68,37)+F(2176,1369);assert B>F(160,39)
print(json.dumps({'motifs':len(M),'endpoints':n,'inverse_D_checks':48,'binomial_D21':str(B)},indent=2))
```

### finite.py

```python
import math,functools,itertools,json
from fractions import Fraction as F

def run(D):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);h=[1]*(D-2)+[4,D-2];vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):return F(D) if not k else (F(2*D-k,4) if H==4 else F(D+(-k*pow(H,-1,D))%D))
 @functools.lru_cache(None)
 def dp(rem,last,b):
  if not any(rem):return c(last,0),()
  best=None
  for i,n in enumerate(rem):
   if not n:continue
   q=rem[:i]+(n-1,)+rem[i+1:];v=vals[i];z,p=dp(q,v,1 if not last else b);z*=c(last,v) if last else 1;ans=(z,(v,)+p)
   if last and b==1:
    z,p=dp(q,v,2);alt=(c(last,0)*z,(0,v)+p)
    if alt<ans:ans=alt
   if best is None or ans<best:best=ans
  return best
 z,p=dp(cnt,0,0);return {'D':D,'minimum':str(z),'reference':ref,'ratio':float(z/ref),'sequence':p}
rows=[run(D) for D in range(7,21,2)];print(json.dumps(rows,indent=2));assert all(F(r['minimum'])>r['reference'] for r in rows)
```

### results.json

```json
{
  "motifs": 76,
  "minimum": "1/4",
  "minimizers": [
    [
      3,
      [
        [
          "O",
          "B",
          "C",
          "O"
        ],
        [
          "O"
        ]
      ]
    ],
    [
      3,
      [
        [
          "O"
        ],
        [
          "O",
          "B",
          "C",
          "O"
        ]
      ]
    ]
  ]
}
```

### replay_results.json

```json
{
  "motifs": 76,
  "endpoints": 152,
  "inverse_D_checks": 48,
  "binomial_D21": "6061/1369"
}
```

### finite_results.json

```json
[
  {
    "D": 7,
    "minimum": "4099095/2",
    "reference": 833490,
    "ratio": 2.458994708994709,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      4,
      5,
      1
    ]
  },
  {
    "D": 9,
    "minimum": "13916018457/4",
    "reference": 1295526960,
    "ratio": 2.685397310643385,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      7,
      4,
      1
    ]
  },
  {
    "D": 11,
    "minimum": "36830459574909/4",
    "reference": 3417155643330,
    "ratio": 2.694526048791409,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      9,
      4,
      1
    ]
  },
  {
    "D": 13,
    "minimum": "145053863525390625/4",
    "reference": 13500037546003008,
    "ratio": 2.6861751871263704,
    "sequence": [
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
      11,
      4,
      1
    ]
  },
  {
    "D": 15,
    "minimum": "793338147515021530725/4",
    "reference": 70816040039062500000,
    "ratio": 2.800700756062511,
    "sequence": [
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
      13,
      4,
      1
    ]
  },
  {
    "D": 17,
    "minimum": "5742305091782488943873577/4",
    "reference": 539893053988889319042720,
    "ratio": 2.6590011898452124,
    "sequence": [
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
      1,
      15,
      4,
      1
    ]
  },
  {
    "D": 19,
    "minimum": "53084979304196948703795174093/4",
    "reference": 4657027207469938417348170246,
    "ratio": 2.8497245635073742,
    "sequence": [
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
      1,
      1,
      1,
      17,
      4,
      1
    ]
  }
]
```

## Next falsifiable question

Can the remaining complementary-extra-3 and complementary-extra-2+2 two-slack profiles admit a lower sparse primitive cyclic modulus, or can their local inverse-class and compressed determinant inequalities exclude them too? Evidence required: complete witness and row bounds for each repeated/extra numerator case, with exact weighted topology certificates or an actual smaller cyclic construction passing primitive/dual checks. Next action: classify the extra-3 profile by D modulo 3 and whether complementary roles coincide with or are near 3, then exploit its inverse class where feasible. Extra-2+2 and D5 edge profiles are distinct.
