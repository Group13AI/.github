# Small complementary-extra3 two-slack profiles: weighted functional-graph exclusion

**Group 13 mathematical research grid.** Scope: D=d+2=s and profile `{3,a,D−a,1^(D−3)}` with a the smaller complementary unit, in cases a=1,D≥6; a=2,odd D≥9; a=3,D≥7 and gcd(D,3)=1. Primitive residual, exact augmented cyclic quotient, positive integer relation weights and columns nonzero on at most two rows. We prove no weighted rooted or cyclic functional graph in this scope improves the preceding minimum-denominator sparse reference. Together with the generic and near-pair results this covers all extra3 profiles except the tiny D4/5 and a2,D7 cases. The extra2+2 profile remains separate; no dense or global sharp-support claim.

## 1. Cases a=1,2: witness matching and strong row bounds

Use O for numerator1, E for extra3, B for D−a. For a=2 also A for numerator2. Only E,B can share witnesses (other h-pairs sum≤D). If matching fails they share the same singleton witness row r. As always each column needs a strict witness by primitivity of x and invertibility.

For a1 use inverse class j=D−1: λ_B=−1/D, λ_E=3/D, λ_O=1/D. For D≥6 these are ≤f componentwise and congruent to j f modulo integers. At shared r with E coefficient M and B coefficient N, strict E witness gives N≤3M−D−(D−1)Σordinary, so y_r=Aλ≥0. If y has no negative row it is a forbidden proper balanced subvector. At a negative row elsewhere B weight W, integrality gives `W≥D+Σ h_k A_tk≥D+Σother coefficients`. Hence original x_t≤W/D+(D−1)(W−D)/D<W, a second B witness. This proves matching. At a matched B row the same inverse class has g_E=3,g_O=1, and parent positivity condition `g_k(D−h_B)≥k` holds with equality. Thus necessary B diagonal `B_B≥D+Σ W g_child`. Ordinary rows are strong as usual. E strict affine lower `[D+Σ W(D−h_child)]/3` has slope 1/3 if B is child, otherwise ≥1. Its cycle parent receives E with slope at least3 (ordinary slope D−3, B slope3). Therefore E ratio>1/3 is compensated by its parent's ratio>3, allowing an exact cycle cut at either row (or another row with both ratios retained). All branch/cycle cuts from earlier proofs apply, with pure cycle at a strong row, preserving leaf budget ≤2 and paying signed determinant cancellation. Rooted path costs are D+g for strong rows, E unary `(2D−k)/3`, E leaf D/gcd(D,3), other leaves D.

For a2 (D odd≥9), use inverse B class j=(D−1)/2: λ_B=−1/D, λ_A=1/D, λ_E=(D+3)/(2D), λ_O=(D+1)/(2D), all ≤f. Strict E witness at shared row implies `2N≤3M−D−other positive terms`, making y_r nonnegative. A negative row elsewhere with B weight W satisfies `W≥D+Σ g_k A_tk`. Every other f_k/g_k≤(D−2)/D (equality at A), so x_t≤2W/D+(D−2)(W−D)/D<W. Matching follows. The same B inverse class satisfies parent inequality `2g_k≥k`, giving strong B bound. For A inverse class j=(D+1)/2, g_B=1,g_E=(D−3)/2,g_O=(D−1)/2 all ≤D−k and satisfy `g_k(D−2)≥k`; thus A strong too. E strict slope 2/3 for B child, compensated by its parent receiving E at slope≥2 (A,B or ordinary), and all other slopes≥1. Again all functional graphs cut to rooted path comparison exactly as above. If h3 nonunit, choose a prime dividing D distinct from3, or D=3^k with k≥2 where E leaf diagonal D/3 divisible by3; raw defect budget ≤2 applies in both cases.

## 2. Duplicate extra3 a=3: mark a rejecting special row

Here D≥7 and D coprime3. The two E roles both have numerator3; the B role has D−3. No pair sums>D so matching immediate. B inverse class j=−3^(-1) mod D gives g_E=1 for both, g_O=3^(-1) mod D; all fit the coordinate box and parent inequality, hence B strong. Both E rows have strict affine lower `[D+Σ W(D−h_child)]/3`, slopes≥1.

Consider positive fractional class `j=2·3^(-1) mod D`, with differences δ_E=+1 at both E rows, δ_B=−1, δ_O=−J where J=j−1. Ordinary rows cannot reject any such class and B strong bound with incoming E slope1 makes its row difference negative. Therefore at least one E row must reject. Mark it R, the other U. At R the integer row difference positive gives additional bound

`B_R≥D+J W_O+W_B−W_U`. (1)

At any E row the strict affine and congruence are

`B_E≥D/3+(D−1)W_O/3+W_B+(D−3)W_otherE/3`,
`3(B_E−W_B+W_otherE)+W_O≡0 mod D`. (2)

We derive unary costs which pay at least the weights of all deleted children (unit retained weight may replace a larger weight). For a generic unmarked U:

- Retain O: cost `(2D−1)/3` by strict slope.
- Retain B: if no other child, congruence gives B_E≥D+W_B. If exactly one other E weight, congruence gives B_E−W_B≥D−1; if exactly one O weight, strict gives ≥(2D−1)/3. For total other weight≥2, subtracting it from (2) gives ≥`W_B+D−4`. Thus safe unary cost `min(D−3,(2D−1)/3)`, equal to latter for D≥8.
- Retain the other E: if no O child, congruence yields `B_E+W_otherE−W_B=kD` and strict gives W_otherE≤3k−1, hence B_E−W_B≥D−2. If O present, subtracting B/O weights from affine strict lower gives ≥D−7/3. Thus unary cost `D−7/3`.

At marked R, retaining U uses the same latter cost. To retain an O, subtract removed W_B,W_U and surplus ordinary weight W_O−1 from both (1),(2). Remaining lower is at least max of `f+mW_U` and `g−2W_U`, where f=(2D−1)/3, g=D+J, m=(D−6)/3. Their convex combination with weights 2 and m eliminates W_U; lower cost `(2f+mg)/(m+2)` equals `(4D−13)/3` for D≡1 mod3 and `(5D−19)/3` for D≡2 mod3. To retain B subtract W_B−1 and other weights; ignoring nonnegative ordinary terms gives same bound with f=D/3+1 and g=D+1, hence cost D−3. Leaves have cost D (all h units). These stronger marked/unmarked comparisons pay the removed cycle weight even if it is the other E's edge; they avoid incorrectly treating (1)'s negative slope as monotonic alone.

All original diagonals exceed their incoming weights by strict/strong bounds. Cut an attached cycle using the appropriate unary replacement above, or a pure cycle at strong O/B; negative determinant payment follows from the weight saving. The sole pure exceptional cycle is the two E vertices. With weights u,v and diagonals X,Y, congruence gives X=kD−u,Y=lD−v and strict inequalities u≤3k−1,v≤3l−1. Thus determinant `D(klD−kv−lu)≥D[(D−6)kl+k+l]≥D(D−4)>0`. Remaining single component (one defect-budget unit) contains B and ordinary rows, all strong; after a cut if cyclic it reduces to one path. Its product ≥D(D+3)(D+u_B)Q^(D−5). Otherwise all components reduce to one/two paths of the marked cost system; rank budget two leaves as above.

## 3. Exact ordinary-run motif and finite comparisons

The normalized cost systems of the three cases are explicit affine functions of s=1/D. Compress O runs in one/two paths, classify 76 motifs for a1 (two specials), 654 for a2 and 654 for marked a3 (three distinct symbols). The exact Fraction endpoint checks s=0,1/20 give normalized minima:

- a1 `2^(2−R)M ≥ 212121/640000` (both g=1,3);
- a2 `2^(1−R)M ≥ 1/4` (both g=1,3);
- a3 marked `2^(1−R)M ≥ 1/6` (both D mod3=1,2), using unmarked U→B (2−s)/3 valid D≥8.

For a1 only R=1 may require correction `(2−s)/2≥39/40`; otherwise the factor `2^(2−R)` is a lower bound for `(2−s)^(2−R)`. For the other cases R≥1 so factor `2^(1−R)` is directly lower. The reference parameter1 determinant at d=D−2 is `D(D−2)(D−1)^2(2D−5)^(D−4)`, and the common exponential comparison factor is `[1+4/(2D−5)]^(D−4)`, whose degree-four binomial at D31 exceeds six. The denominator prefactor `(1−2s)(1−s)^2≤1`. All three minima therefore prove strict reference exclusion for D≥31. The pure E-E cycle has ratio ≥`(3/10)[1+4/(2D−5)]^(D−4)>1` in this range using cycle bound and remainder product above (since `(D−4)/(D−2)≥3/5`, `(D+3)/(2D−1)>1/2` and D²/(D−1)^2>1).

Exact rational count-state path DP checks all smaller denominators in stated scope and through D31: a1 26 profiles, closest ratio1.98 D6; a2 12 profiles, closest2.196298524 D9; a3 17 profiles, closest1.120909269 D7, pure E-E closest3.035925114 D8. Every lower strictly exceeds the exact optimized preceding reference. The finite DP uses special U→B cost min(D−3,(2D−1)/3) at D7. Full sources/receipts follow. Thus the complete stated small-complement family scope is excluded for arbitrary weighted functional graphs. D4/5 and a2,D7 require separate arguments because inverse coordinate comparisons fail or roles coincide differently there.

## Appendix: complete exact motif and finite recurrence verifiers

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp):
 for R in range(1,len(sp)+3):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,mode,g,t):
 if mode==1:H={'O':s,'E':3*s,'B':1-s};power=2-R
 elif mode==2:H={'O':s,'E':3*s,'A':2*s,'B':1-2*s};power=1-R
 else:H={'O':s,'E':3*s,'B':1-3*s};power=1-R
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/3
  if mode==1:return 1+H[b]
  if mode==2:
   if a=='A':return {'O':(3-s)/2,'B':1+s,'E':(3-3*s)/2}[b]
   return {'O':(3+s)/2,'A':1+s,'E':(3+3*s)/2}[b]
  if mode==3:return 1+s if b=='E' else 1+(1+ s)/3 if t==1 else 1+(2+s)/3
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**power
for mode,sp,gs,ts in ((1,'EB',(1,3),(1,)),(2,'EAB',(1,3),(1,)),(3,'EEB',(1,),(1,2))):
 for g in gs:
  for t in ts:
   best=None;mins=[];S=0
   for R,bs in motifs(sp):
    z=min(score(s,R,bs,mode,g,t) for s in (F(0),F(1,20)));S+=1
    if best is None or z<best:best=z;mins=[]
    if z==best:mins.append((R,bs))
   print(mode,g,t,S,best,float(best),mins[:3])
```

### probe_results.txt

```text
1 1 1 76 212121/640000 0.3314390625 [(4, [('O', 'E', 'O', 'B', 'O'), ('O',)]), (4, [('O', 'B', 'O'), ('O', 'E', 'O')]), (4, [('O',), ('O', 'B', 'O', 'E', 'O')])]
1 3 1 76 212121/640000 0.3314390625 [(4, [('O', 'E', 'O', 'B', 'O'), ('O',)]), (4, [('O', 'B', 'O'), ('O', 'E', 'O')]), (4, [('O',), ('O', 'B', 'O', 'E', 'O')])]
2 1 1 654 1/4 0.25 [(2, [('O',), ('E', 'B', 'A', 'O')]), (2, [('E', 'B', 'A', 'O'), ('O',)]), (3, [('O', 'B', 'A', 'E', 'O'), ('O',)])]
2 3 1 654 1/4 0.25 [(2, [('O',), ('O', 'B', 'A', 'E')]), (2, [('O',), ('E', 'B', 'A', 'O')]), (2, [('E', 'B', 'A', 'O'), ('O',)])]
3 1 1 327 1/9 0.1111111111111111 [(2, [('O',), ('E', 'B', 'E', 'O')]), (2, [('E', 'B', 'E', 'O'), ('O',)]), (3, [('O', 'B', 'E', 'O'), ('E', 'O')])]
3 1 2 327 1/9 0.1111111111111111 [(2, [('O',), ('E', 'B', 'E', 'O')]), (2, [('E', 'B', 'E', 'O'), ('O',)]), (3, [('O', 'B', 'E', 'O'), ('E', 'O')])]
```

### duplicate_marked.py

```python
import itertools,math
from fractions import Fraction as F

def motifs():
 for R in range(1,6):
  for seq in set(itertools.permutations('RUB'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,t):
 H={'O':s,'R':3*s,'U':3*s,'B':1-3*s}
 def c(a,b):
  if b=='0':return F(1)
  if a=='O':return 2-H[b]
  if a=='B':return 1+s if b in ('R','U') else 1+((2+s)/3 if t==1 else (1+s)/3)
  if a=='R':return ((4-13*s)/3 if t==1 else (5-19*s)/3) if b=='O' else 1-3*s if b=='B' else 1-7*s/3
  return (2-s)/3 if b in ('O','B') else 1-7*s/3
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
for t in (1,2):
 best=None;mins=[]
 for R,bs in motifs():
  z=min(score(s,R,bs,t) for s in (F(0),F(1,20)))
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append((R,bs))
 print(t,best,float(best),mins[:3])
```

### duplicate_marked_results.txt

```text
1 1/6 0.16666666666666666 [(3, [('O',), ('O', 'B', 'R', 'U', 'O')]), (3, [('O', 'B', 'R', 'U', 'O'), ('O',)])]
2 1/6 0.16666666666666666 [(3, [('O',), ('O', 'B', 'R', 'U', 'O')]), (3, [('O', 'B', 'R', 'U', 'O'), ('O',)])]
```

### finite_complete.py

```python
import math,functools,json
from fractions import Fraction as F

def calc(D,mode):
 d=D-2;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 if mode==3:
  vals=['O','R','U','B'];cnt=[D-3,1,1,1];H={'O':1,'R':3,'U':3,'B':D-3};J=(D-1)//3 if D%3==1 else (2*D-1)//3
  def c(i,k):
   if k is None:return F(D)
   if i=='O':return F(2*D-H[k])
   if i=='B':return F(D+(-H[k]*pow(D-3,-1,D))%D)
   if i=='R':return F(4*D-13 if D%3==1 else 5*D-19,3) if k=='O' else F(D-3) if k=='B' else F(3*D-7,3)
   return F(2*D-1,3) if k=='O' else min(F(D-3),F(2*D-1,3)) if k=='B' else F(3*D-7,3)
 else:
  h=[3,mode,D-mode]+[1]*(D-3);vals=sorted(set(h));cnt=[h.count(v) for v in vals]
  def c(i,k):return F(D,math.gcd(i,D)) if k is None else F(2*D-k,3) if i==3 else F(D+(-k*pow(i,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if last is None else b)*(c(last,v) if last is not None else 1)
   if last is not None and b==1:z=min(z,c(last,None)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=f(tuple(cnt),None,0)
 pure=None
 if mode==3:
  u=(-pow(D-3,-1,D))%D;pure=D*(D-4)*D*(D+3)*(D+u)*(2*D-1)**(D-5)
 assert z>ref and (pure is None or pure>ref),(D,mode,z/ref,pure/ref if pure else None)
 return {'D':D,'mode':mode,'minimum':str(z),'pure':str(pure) if pure else None,'ref':ref,'ratio':float(z/ref),'pure_ratio':float(pure/ref) if pure else None}
rows=[calc(D,mode) for mode in (1,2,3) for D in range(6 if mode==1 else 9 if mode==2 else 7,32) if math.gcd(mode,D)==1];print(json.dumps(rows,indent=2))
```

### finite_complete.json

```json
[
  {
    "D": 6,
    "mode": 1,
    "minimum": "58212",
    "pure": null,
    "ref": 29400,
    "ratio": 1.98,
    "pure_ratio": null
  },
  {
    "D": 7,
    "mode": 1,
    "minimum": "5829824/3",
    "pure": null,
    "ref": 833490,
    "ratio": 2.331491279639428,
    "pure_ratio": null
  },
  {
    "D": 8,
    "mode": 1,
    "minimum": "75816000",
    "pure": null,
    "ref": 34435632,
    "ratio": 2.2016729647941413,
    "pure_ratio": null
  },
  {
    "D": 9,
    "mode": 1,
    "minimum": "3382600500",
    "pure": null,
    "ref": 1295526960,
    "ratio": 2.6109842592546277,
    "pure_ratio": null
  },
  {
    "D": 10,
    "mode": 1,
    "minimum": "509333564300/3",
    "pure": null,
    "ref": 73811250000,
    "ratio": 2.3001623027203397,
    "pure_ratio": null
  },
  {
    "D": 11,
    "mode": 1,
    "minimum": "9464462984592",
    "pure": null,
    "ref": 3417155643330,
    "ratio": 2.7696903426292083,
    "pure_ratio": null
  },
  {
    "D": 12,
    "mode": 1,
    "minimum": "580018824547344",
    "pure": null,
    "ref": 199404907536120,
    "ratio": 2.908748995770227,
    "pure_ratio": null
  },
  {
    "D": 13,
    "mode": 1,
    "minimum": "116249389648437500/3",
    "pure": null,
    "ref": 13500037546003008,
    "ratio": 2.870347316993346,
    "pure_ratio": null
  },
  {
    "D": 14,
    "mode": 1,
    "minimum": "2802407075732722500",
    "pure": null,
    "ref": 1176181506377922408,
    "ratio": 2.3826314735748553,
    "pure_ratio": null
  },
  {
    "D": 15,
    "mode": 1,
    "minimum": "218094629742824198400",
    "pure": null,
    "ref": 70816040039062500000,
    "ratio": 3.0797348965364635,
    "pure_ratio": null
  },
  {
    "D": 16,
    "mode": 1,
    "minimum": "54514801886404835484416/3",
    "pure": null,
    "ref": 7303271409917983896480,
    "ratio": 2.4881453267811224,
    "pure_ratio": null
  },
  {
    "D": 17,
    "mode": 1,
    "minimum": "1613803193762089564684692",
    "pure": null,
    "ref": 539893053988889319042720,
    "ratio": 2.989116421926222,
    "pure_ratio": null
  },
  {
    "D": 18,
    "mode": 1,
    "minimum": "152170151789169711914062500",
    "pure": null,
    "ref": 47699774362244080481688864,
    "ratio": 3.190165023288188,
    "pure_ratio": null
  },
  {
    "D": 19,
    "mode": 1,
    "minimum": "45546957789958771946628206000/3",
    "pure": null,
    "ref": 4657027207469938417348170246,
    "ratio": 3.260088160740597,
    "pure_ratio": null
  },
  {
    "D": 20,
    "mode": 1,
    "minimum": "1597894697363367749588954384400",
    "pure": null,
    "ref": 569829083819757659912109375000,
    "ratio": 2.8041648675636868,
    "pure_ratio": null
  },
  {
    "D": 21,
    "mode": 1,
    "minimum": "176916773729113684914959592132852",
    "pure": null,
    "ref": 54149339791499143164021643749000,
    "ratio": 3.2672009374505375,
    "pure_ratio": null
  },
  {
    "D": 22,
    "mode": 1,
    "minimum": "61666405623343956498107661258105068/3",
    "pure": null,
    "ref": 7834514101090408461832027805519640,
    "ratio": 2.6237068790588736,
    "pure_ratio": null
  },
  {
    "D": 23,
    "mode": 1,
    "minimum": "2500636720532841068398681640625000000",
    "pure": null,
    "ref": 740274158299645281370896397254594900,
    "ratio": 3.3779873206389075,
    "pure_ratio": null
  },
  {
    "D": 24,
    "mode": 1,
    "minimum": "317872575416949220660298707686148200000",
    "pure": null,
    "ref": 95631379618123772044298589732599590800,
    "ratio": 3.323935895166224,
    "pure_ratio": null
  },
  {
    "D": 25,
    "mode": 1,
    "minimum": "126428845397251023226860548277140599857500/3",
    "pure": null,
    "ref": 13600293715928819163868904113769531250000,
    "ratio": 3.0986792892856454,
    "pure_ratio": null
  },
  {
    "D": 26,
    "mode": 1,
    "minimum": "5817317233081705144240299975595705073937732",
    "pure": null,
    "ref": 2383512762042671923199913919251591885510000,
    "ratio": 2.4406486618079866,
    "pure_ratio": null
  },
  {
    "D": 27,
    "mode": 1,
    "minimum": "834760025397918894723135301876511737803809808",
    "pure": null,
    "ref": 241185154885442398768320530215476664700457450,
    "ratio": 3.4610754786894384,
    "pure_ratio": null
  },
  {
    "D": 28,
    "mode": 1,
    "minimum": "373017997626909079411332452180290222167968750000/3",
    "pure": null,
    "ref": 35508520831352722813290423558730100538014337816,
    "ratio": 3.5016759254166385,
    "pure_ratio": null
  },
  {
    "D": 29,
    "mode": 1,
    "minimum": "19198905729927762833736173579226085444442017876500",
    "pure": null,
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratio": 3.1280797953293993,
    "pure_ratio": null
  },
  {
    "D": 30,
    "mode": 1,
    "minimum": "3069161835000244450870146052497595946251627365216900",
    "pure": null,
    "ref": 902210628949818124435250668755447864532470703125000,
    "ratio": 3.401824071362115,
    "pure_ratio": null
  },
  {
    "D": 31,
    "mode": 1,
    "minimum": "1522127618754471407846009957628114219216975282930830336/3",
    "pure": null,
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratio": 3.522785312102156,
    "pure_ratio": null
  },
  {
    "D": 9,
    "mode": 2,
    "minimum": "2845363950",
    "pure": null,
    "ref": 1295526960,
    "ratio": 2.196298523961246,
    "pure_ratio": null
  },
  {
    "D": 11,
    "mode": 2,
    "minimum": "7811937701568",
    "pure": null,
    "ref": 3417155643330,
    "ratio": 2.2860936161383942,
    "pure_ratio": null
  },
  {
    "D": 13,
    "mode": 2,
    "minimum": "31553405761718750",
    "pure": null,
    "ref": 13500037546003008,
    "ratio": 2.3372828152660103,
    "pure_ratio": null
  },
  {
    "D": 15,
    "mode": 2,
    "minimum": "175791792077190194400",
    "pure": null,
    "ref": 70816040039062500000,
    "ratio": 2.4823725243634427,
    "pure_ratio": null
  },
  {
    "D": 17,
    "mode": 2,
    "minimum": "1290499186930963877483550",
    "pure": null,
    "ref": 539893053988889319042720,
    "ratio": 2.390286701035279,
    "pure_ratio": null
  },
  {
    "D": 19,
    "mode": 2,
    "minimum": "12063788820043134191269092400",
    "pure": null,
    "ref": 4657027207469938417348170246,
    "ratio": 2.5904484304263122,
    "pure_ratio": null
  },
  {
    "D": 21,
    "mode": 2,
    "minimum": "139846629344631992621248546774638",
    "pure": null,
    "ref": 54149339791499143164021643749000,
    "ratio": 2.5826100536610124,
    "pure_ratio": null
  },
  {
    "D": 23,
    "mode": 2,
    "minimum": "1968093715234180470498962402343750000",
    "pure": null,
    "ref": 740274158299645281370896397254594900,
    "ratio": 2.6586011319843252,
    "pure_ratio": null
  },
  {
    "D": 25,
    "mode": 2,
    "minimum": "33046158176832488802625245350304411108750",
    "pure": null,
    "ref": 13600293715928819163868904113769531250000,
    "ratio": 2.429812095758524,
    "pure_ratio": null
  },
  {
    "D": 27,
    "mode": 2,
    "minimum": "652507836564410995875227055375170900170093920",
    "pure": null,
    "ref": 241185154885442398768320530215476664700457450,
    "ratio": 2.705422880916273,
    "pure_ratio": null
  },
  {
    "D": 29,
    "mode": 2,
    "minimum": "14966164525142519214836444082519515729497783525950",
    "pure": null,
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratio": 2.4384388112129174,
    "pure_ratio": null
  },
  {
    "D": 31,
    "mode": 2,
    "minimum": "394567917566476707156803810737615673628990519038422208",
    "pure": null,
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratio": 2.7395430859482954,
    "pure_ratio": null
  },
  {
    "D": 7,
    "mode": 3,
    "minimum": "2802800/3",
    "pure": "2981160",
    "ref": 833490,
    "ratio": 1.1209092690574172,
    "pure_ratio": 3.5767195767195767
  },
  {
    "D": 8,
    "mode": 3,
    "minimum": "40392000",
    "pure": "104544000",
    "ref": 34435632,
    "ratio": 1.1729710667136877,
    "pure_ratio": 3.035925113847192
  },
  {
    "D": 10,
    "mode": 3,
    "minimum": "814388961100/9",
    "pure": "328330727400",
    "ref": 73811250000,
    "ratio": 1.225933205906206,
    "pure_ratio": 4.44824775897983
  },
  {
    "D": 11,
    "mode": 3,
    "minimum": "5036644044432",
    "pure": "15255219942270",
    "ref": 3417155643330,
    "ratio": 1.4739287788260698,
    "pure_ratio": 4.4643035127905
  },
  {
    "D": 13,
    "mode": 3,
    "minimum": "184843750000000000/9",
    "pure": "81694335937500000",
    "ref": 13500037546003008,
    "ratio": 1.5213435054871565,
    "pure_ratio": 6.051415461558287
  },
  {
    "D": 14,
    "mode": 3,
    "minimum": "1482161964498639900",
    "pure": "4827613255795569960",
    "ref": 1176181506377922408,
    "ratio": 1.2601473126907012,
    "pure_ratio": 4.104479818478285
  },
  {
    "D": 16,
    "mode": 3,
    "minimum": "86140021642006829294848/9",
    "pure": "40042133446212643746816",
    "ref": 7303271409917983896480,
    "ratio": 1.310524144396548,
    "pure_ratio": 5.482766721750838
  },
  {
    "D": 17,
    "mode": 3,
    "minimum": "848355322885686270563040",
    "pure": "2882480017532047669299420",
    "ref": 539893053988889319042720,
    "ratio": 1.5713395766398301,
    "pure_ratio": 5.338983334264877
  },
  {
    "D": 19,
    "mode": 3,
    "minimum": "71573790812792355916130038000/9",
    "pure": "34355419590140330839742418240",
    "ref": 4657027207469938417348170246,
    "ratio": 1.7076652270545984,
    "pure_ratio": 7.377113780875866
  },
  {
    "D": 20,
    "mode": 3,
    "minimum": "835621465502336030351323635600",
    "pure": "2919044256849130715189529465600",
    "ref": 569829083819757659912109375000,
    "ratio": 1.4664422880995858,
    "pure_ratio": 5.122666321771059
  },
  {
    "D": 22,
    "mode": 3,
    "minimum": "96455936685506188583996606951967100/9",
    "pure": "47339464872916080764142770987479800",
    "ref": 7834514101090408461832027805519640,
    "ratio": 1.3679631129769667,
    "pure_ratio": 6.042425128359571
  },
  {
    "D": 23,
    "mode": 3,
    "minimum": "1302011109011285465845825195312500000",
    "pure": "4638414575852704472075752258300781250",
    "ref": 740274158299645281370896397254594900,
    "ratio": 1.758822855578139,
    "pure_ratio": 6.26580642299712
  },
  {
    "D": 25,
    "mode": 3,
    "minimum": "196988970242525325878840003207590590940000/9",
    "pure": "98271646919630846959919051373922455435000",
    "ref": 13600293715928819163868904113769531250000,
    "ratio": 1.609352254991781,
    "pure_ratio": 7.225700339437079
  },
  {
    "D": 26,
    "mode": 3,
    "minimum": "3017852401843091683545169475875927625910252",
    "pure": "10909607274268453503895683081804996581929080",
    "ref": 2383512762042671923199913919251591885510000,
    "ratio": 1.2661364562012205,
    "pure_ratio": 4.577113010680469
  },
  {
    "D": 28,
    "mode": 3,
    "minimum": "579306415312577731005107718512916564941406250000/9",
    "pure": "292636648666631294479964848402404785156250000000",
    "ref": 35508520831352722813290423558730100538014337816,
    "ratio": 1.8127305213553493,
    "pure_ratio": 8.241307771070089
  },
  {
    "D": 29,
    "mode": 3,
    "minimum": "9929131044164661182699920073296722977327589043200",
    "pure": "36303385380227042449246582767991143385853997439200",
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratio": 1.6177543992006589,
    "pure_ratio": 5.914914522077409
  },
  {
    "D": 31,
    "mode": 3,
    "minimum": "2357362901079488557490324743699473504761883330132281728/9",
    "pure": "1202666247498401865812651141044353488621251524529696056",
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratio": 1.8186130389453927,
    "pure_ratio": 8.350288648297232
  }
]
```

## Next falsifiable question

Can the remaining tiny extra3 cases D4/5 and a2,D7 be ruled out by exact finite lattice or row-inequality certificates, and does complementary-extra2+2 allow an actual sparse sharp-support modulus improvement? Evidence required: explicit finite support/profile verification for small D and rigorous local inverse/positive-class row bounds for the repeated-two family. Next action: classify duplicate-2 matching and use the positive-class rejection mechanism for repeated extra numerators, testing any numerical undershoot with exact primitive and dual certificates.
