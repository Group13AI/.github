# The new noncomplementary slack-three family cannot improve the sparse reference

**Group 13 mathematical research grid.** Scope D=d+3=s+1≥8, gcd(D,3)=1, top deficit profile `{6,D−3,1^(D−3)}` (support size D−1). Primitive integral balanced residual x=A f, exact augmented cyclic quotient, nonnegative integral relation matrix with at most two nonzero rows per column and positive shared weights. We prove no rooted/cyclic weighted functional graph of this profile improves the preceding minimum-denominator sparse reference. This is not a realization theorem or a global obstruction for other slack-three profiles. No live or archived data.

## 1. Automatic matching and necessary row bounds

Write C=h6, B=h=D−3, O=h1. The only pair with numerator sum>D is C,B. If strict witness matching failed, C/B both have the same singleton witness row r, and ordinary witnesses are distinct; every column has at least one witness by primitive residual and invertible A. For B use inverse class j=−3^(-1) mod D, λ_B=−1/D, λ_C=2/D, λ_O=u/D with u=3^(-1) mod D. These are in j f mod integer lattice and componentwise ≤f (D≥8, u≤D−1). At shared row r, write M for C coefficient,N B,S sum ordinary. Strict C gives `3N≤6M−D−(D−1)S`, hence `D y_r=2M−N+u S>0` for y=Aλ. If y≥0 it would violate residual primitivity, being an integral balanced vector ≤x, different from0,x. A negative row elsewhere must have B coefficient W satisfying `W≥D+Σ g_j A_tj≥D+2Σother entries` since g_C=2,u≥2 for D≥8 coprime3. Then x_t≤`(3/D)W+(D−1)(W−D)/(2D)=(D+5)W/(2D)−(D−1)/2<W`. Thus alternate B witness, contradiction. Matching proof does not use support restriction.

For matched B, the same inverse class negative at B has parent compensation: parent C or O has g_k(D−h_B)=3g_k≥k, and its strict row inequality ensures its diagonal g contribution exceeds negative incoming weight. Hence primitivity forces B row negative, and congruence upgrades its strict inverse bound to `B_B≥D+Σ W g_child` with g_C=2,g_O=u. Ordinary rows strong as usual, `B_O≥D+ΣW(D−h_child)`. C strict affine lower is `B_C≥[D+ΣW(D−h_child)]/6`; only B-child slope=1/2 may fall below one, ordinary slope (D−1)/6≥1.

## 2. Exact cycle and branch comparison

If C receives B's cycle edge, its diagonal/weight ratio>1/2, but its next parent (receiving C) is O or B with slope≥2 (D−6≥2 or g_C=2). These compensate, and all other ratios exceed one. Thus signed cycle determinant positive; cutting an edge and reducing its row by at least the corresponding slope times cut weight pays even negative cycle cancellation: at C the next parent's ratio>2 pays for 1/2; at parent its slope≥2 pays for C ratio>1/2; otherwise both ratios retained. Cycles without such weak edge obey ordinary ratio bound. Rank-defect budget at prime p|D: choose odd p when present; since gcd(D,3)=1, all numerators are units there (h6 shares only possible factor2). If D power2≥8, all leaves vanish mod2 including C leaf diagonal D/2, and each component has nonzero numerator null vector except singleton C whose row vanishes. Thus sum over components max(1,leaf count)≤2.

Cut a pure cycle at a strong O/B recipient to leaf D; an attached cycle at attached recipient retaining one child; split branches retaining one child. Necessary unary row costs are `D+α_h(k)` at strong rows, `(2D−k)/6` at C, leaf D except C leaf D/gcd(D,6). Each replacement pays at least the deleted weight times its original slope, so determinant comparison does not increase. The resulting one/two paths may fail actual cyclic quotient or primitive feasibility, which is harmless for a lower bound.

## 3. Universal normalized product comparison

Compress ordinary runs; two special symbols B,C and R∈[1,4] ordinary representatives O across one/two paths. There are 76 motifs. Normalize by D with s0=1/D. Costs O→O=2−s0,O→B=1+3s0,O→C=2−6s0; B→O=(5+s0)/3 if D≡1 mod3, (4+s0)/3 if D≡2; B→C=1+2s0; C→O=(2−s0)/6,C→B=(1+3s0)/6; leaves1 except C leaf1/g, g=gcd(D,6)∈{1,2}. These positive affine factors have product M. Exact fraction endpoint check s0=0,1/20 for all 76 motifs and both modulo/parity combinations yields minimum `2^(2−R)M=1/6` in every case. Log-concavity extends to interval. Original count of ordinary vertices is D−3, so full diagonal comparison product `D^(D−1)(2−s0)^(D−3−R)M`.

Prior explicit parameter1 determinant at d=D−3 is `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`. Thus ratio ≥`(39/240)[1+6/(2D−7)]^(D−5)` for D≥21: if R=1 replace 2−s0 by 2 with factor≥39/40, otherwise no loss, and drop beneficial denominator prefactor `(1−3s0)(1−2s0)^2≤1`. Monotone degree-two binomial at D21 is `1+96/35+4320/1225>240/39`. Hence every large-D determinant exceeds explicit prior comparator, and therefore exact optimized reference. For D8,…,21 coprime3 exact rational count-state DP over all one/two paths gives nine profiles, all >exact prior optimum; closest ratio ≈3.048626858 at D8. Full exact receipts follow. This proves all-D≥8 exclusion for the new noncomplementary family, though it does not address inherited isolated profiles or obvious complementary-extra families.

## Appendix: exact motif and finite DP verification

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs():
 for R in range(1,5):
  for seq in set(itertools.permutations('BC'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def prod(s,bs,t,g):
 def c(h,k):
  if k=='0':return F(1,g) if h=='C' else F(1)
  if h=='O':return {'O':2-s,'B':1+3*s,'C':2-6*s}[k]
  if h=='B':return {'O':(5+s)/3 if t==1 else (4+s)/3,'C':1+2*s}[k]
  return {'O':(2-s)/6,'B':(1+3*s)/6}[k]
 return math.prod(c(h,k) for ls in bs for h,k in zip(ls,(*ls[1:],'0')))
for t,g in itertools.product((1,2),(1,2)):
 best=None;mins=[];n=0
 for R,bs in motifs():
  n+=1;z=min(prod(s,bs,t,g)*F(2)**(2-R) for s in (F(0),F(1,20)))
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append((R,bs))
 print(t,g,n,best,float(best),mins[:2])
```

### probe_results.txt

```text
1 1 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
1 2 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
2 1 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
2 2 76 1/6 0.16666666666666666 [(3, [('O', 'B', 'C', 'O'), ('O',)]), (3, [('O',), ('O', 'B', 'C', 'O')])]
```

### finite.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for D in range(8,22):
 if D%3==0:continue
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);vals=[1,6,D-3];cnt=[D-3,1,1]
 def c(h,k):return F(D,math.gcd(D,h)) if not k else F(2*D-k,6) if h==6 else F(D+(-k*pow(h,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(best,z)
  return best
 z=f(tuple(cnt),0,0);rows.append({'D':D,'minimum':str(z),'ref':ref,'ratio':float(z/ref)});assert z>ref,(D,z/ref)
print(json.dumps(rows,indent=2))
```

### finite_results.json

```json
[
  {
    "D": 8,
    "minimum": "2904000",
    "ref": 952560,
    "ratio": 3.0486268581506675
  },
  {
    "D": 10,
    "minimum": "6437857400",
    "ref": 1439474400,
    "ratio": 4.472366719408139
  },
  {
    "D": 11,
    "minimum": "276738683760",
    "ref": 81192375000,
    "ratio": 3.4084319341563787
  },
  {
    "D": 13,
    "minimum": "1031494140625000",
    "ref": 216021983164130,
    "ratio": 4.77494987091794
  },
  {
    "D": 14,
    "minimum": "65560180016976876",
    "ref": 14538501972618624,
    "ratio": 4.509417830011024
  },
  {
    "D": 16,
    "minimum": "370760494872339293952",
    "ref": 75537109375000000000,
    "ratio": 4.908322517766974
  },
  {
    "D": 17,
    "minimum": "30527937755356134736170",
    "ref": 7759725873037857890010,
    "ratio": 3.9341515737597494
  },
  {
    "D": 19,
    "minimum": "250508267844773245706455133",
    "ref": 50349761826813196064004912,
    "ratio": 4.975361526166503
  },
  {
    "D": 20,
    "minimum": "24775838599799720576454339600",
    "ref": 4902133902599935176155968680,
    "ratio": 5.054092583366482
  }
]
```

## Next falsifiable question

Can the isolated slack-three profiles, especially D19 {3,4,7,10}, admit a genuine sparse primitive cyclic improvement, or do local inverse-class and positive-mask inequalities exclude them? Evidence required: exact automatic matching or alternate witnesses, determinant lower including cycles and full primitive checks for any candidate. Next action: tabulate inverse-class row inequalities for each special of the four isolated profiles (three inherited +2 and new D19) and perform exact weighted path/cycle comparison where justified.
