# Generic complementary-extra-two-plus-two two-slack profiles: universal sparse obstruction

**Group 13 mathematical research grid.** Scope: D=d+2=s, top deficit profile `{2,2,a,D−a,1^(D−4)}` with complementary units a,b=D−a both ≥3, primitive residual x=A f, exact augmented cyclic quotient, positive integer shared weights and at most two nonzero entries per relation column. We prove every weighted rooted or cyclic functional graph exceeds the proved preceding minimum-denominator sparse reference. Complementary cases a=1 or2 (including a repeated third numerator2), small profiles where this scope is empty, other deficit profiles and higher column support remain separate. No live or archived data.

## 1. Strong complementary rows, weak exceptional rows and exact cycle cuts

No two numerators sum above D since a,b≥3; two extra 2's sum≤D, so strict witnesses are automatically matched. For complementary H use inverse class j=H^(-1) mod D, λ_H=−1/D, all other g_k/D with g_k=(-j k mod D). The partner contributes g=1, ordinary g≤D−1, each extra2 g≤D−2 since a violation g=D−1 would force H=2. All g positive. Parent positivity holds because g_k(D−H)≥h_parent=k (partner equality, ordinary trivial, E2 since D−H≥3). Hence the same local inverse-class primitivity argument forces strong diagonal `B_H≥D+ΣW g_child`. Ordinary row bound strong as usual. Each exceptional E2 row uses only strict affine `B_E≥[D+Σ W(D−h_child)]/2`, all slopes≥1 since largest child≤D−3 (and D≥7). Original diagonals therefore exceed each incoming weight.

For a leaf E2 the necessary diagonal is D/g where g=gcd(D,2); other leaves D. Mod prime rank-defect argument applies: choose an odd prime dividing D when present; for D a power of two, E leaf diagonal D/2 is even (D≥8), and every component has numerator null vector except possible components entirely exceptional. A singleton exceptional leaf has zero mod2 row; a component consisting of two E's with at least one leaf also has zero row. A pure two-E cycle needs separate attention in this power-of-two rank argument: its row congruence `X+u≡0 mod(D/2)` and `Y+v≡0 mod(D/2)` implies X≡u and Y≡v mod2, hence its determinant is zero mod2. Thus in every component raw defect≥max(1,leaf count); augmented cyclic quotient allows total budget≤2.

A pure cycle with a strong row is cut there to leaf D. Any cycle with attachment is cut entering a recipient having an attached child, retaining one child at its unary comparison cost; reduction at least cut cycle weight pays even the negative signed cycle term because all other diagonal/weight ratios exceed one. No extra leaf for attached cut; pure cut consumes one defect unit. Branches detach to one/two paths, keeping one child at a branch. Compare unary costs `D+α_h(k)` for strong rows and `(2D−k)/2` for E, leaf D/g at E or D elsewhere. This arithmetic comparison need not preserve lattice feasibility. The sole pure weak cycle is the two-extra-E cycle, treated next.

## 2. Pure two-extra-E cycle, both parities

Let X,Y its diagonals, u,v incoming weights. If D odd, row congruence gives X=kD−u,Y=lD−v; strict `2X≥D+u(D−2)` implies u≤2k−1 and similarly v≤2l−1. Then determinant `XY−uv = D(klD−kv−lu) ≥D[(D−4)kl+k+l]≥D(D−2)`. If D even, congruence is X=kD/2−u,Y=lD/2−v; strict implies u≤k−1,v≤l−1 and k,l≥2. Thus determinant ≥`(D/2)[(D/2−2)kl+k+l]≥D(D−2)`. It is positive in both parities.

This pure component consumes one defect-budget unit; the remaining component consists of complementary A,B and D−4 ordinary vertices, all strong, and can be reduced to a single path. Ordinary-run compression over two special roles gives 14 path motifs (13 distinct row-cost signatures) with R≤3 ordinary representatives. Exact endpoint check of normalized product scaled by 2^(−R), in s∈[0,1/20], x=a/D∈[s,1/2], y=(-a^(-1) mod D)/D∈[s,1−s], yields minimum 1/4. No doubled-inverse branch needed: the remainder has no E. Restoring Q factors and multiplying by the cycle lower D(D−2) gives ratio to prior parameter1 determinant at least `(1/4)[1+4/(2D−5)]^(D−4)` (drop beneficial prefactor 1/(1−s)^2). Thus D≥112 more than covered by the large-D estimate below; smaller pure-cycle cases are included in exact finite comparison.

## 3. Compressed rooted comparison: generic universal bound via prior effective comparators

For one/two path comparison compress ordinary runs across segments, R∈[1,6], with roles A,B and two E. Enumerate 3,408 compressed motifs; rows normalized in s=1/D, x=a/D (choose smaller), y=(-a^(-1) mod D)/D. Strong costs as before with E child numerator 2: A/B→E =1+2y−t and 2−2y+t, t=0,1 in the two y regions. E unary `(2−H(k))/2`, E leaf1/g, other leaves1. All cost factors positive affine on each region of (s,x,y). Exact rational corner evaluation for g=1,2 shows minimum `2^(−R)M = 5085039141/40960000000 >3/25`. Log concavity extends it to interval s∈[0,1/20] with s≤x≤1/2, s≤y≤1−s. Full normalized product is `D^D(2−s)^(D−4−R) M`.

Compare to explicit prior parameter1 determinant at d=D−2, `R1=D(D−2)(D−1)^2(2D−5)^(D−4)`. The ratio is at least `(3/25)[1+4/(2D−5)]^(D−4)`: because exponent −R and 2−s≤2, and the denominator prefactor `(1−2s)(1−s)^2≤1`, this follows immediately. At D112 the monotone degree-four binomial lower is exactly `191420113/28398241>20/3`; hence every D≥112 path comparison exceeds 4/5 of R1. The pure cycle remainder ratio from Section2 is larger.

For preceding odd d, feasible comparator a0=(d−1)/2,u0=2 gives ratio `(3d−1)(d+2)/(2(d+1)(2d−1))≤4/5` for d≥17. For even d≥110, use the separately proved exact comparator result from the odd-unique-two next-denominator theorem: every even d below 100,000,000 passes the 2/3 comparator except d in `{110,112,114,130,132,164,168,174,180,198,220,240,258,272,684}`, and for every even d≥100,000,000 the effective Jordan-Fourier bound and complete two-algorithm multiplicative residual sieve prove a comparator of ratio≤27/40. Both ratios below 4/5 suffice here. This is a legitimate reuse of the exact comparator theorem, independent of the profile it was originally applied to.

Therefore only finite generic profiles need direct checking: D7…111 where nonempty and the listed d failures shifted by D=d+2. Enumerate exact compressed signatures. For path products, double each E factor to keep integer arithmetic and divide total by four; pure path remainder uses strong integer costs. The verifier evaluates 789 distinct rooted cost signatures and 13 pure remainder signatures over 2,381 complementary unit profiles. Every minimum strictly exceeds the true previous reference; closest ratio ≈1.2014485037 at D86,a7. Exact minimum receipt follows. This closes the stated generic profile for all D; the a1/a2 cases may not satisfy these row or matching hypotheses and are not included.

## Appendix: complete exact motif and finite comparator checks

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs():
 for R in range(1,7):
  for seq in set(itertools.permutations('ABEE'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,x,y,t,R,bs,g):
 H={'O':s,'A':x,'B':1-x,'E':2*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/2
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+2*y-t if a=='A' else 2-2*y+t
  return 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(-R)
for g in (1,2):
 best=None;mins=[];S=0
 for R,bs in motifs():
  z=min(score(s,x,y,t,R,bs,g) for s in (F(0),F(1,20)) for x in (s,F(1,2)) for t in (0,1) for y in ((s,F(1,2)) if t==0 else (F(1,2),1-s)))
  S+=1
  if best is None or z<best:best=z;mins=[]
  if z==best and len(mins)<8:mins.append((R,bs))
 print(g,S,best,float(best),mins)
```

### probe_results.txt

```text
1 3408 5085039141/40960000000 0.1241464634033203 [(5, [('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)]), (5, [('O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O',)]), (5, [('O',), ('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O')]), (5, [('O',), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')]), (5, [('O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'A', 'O'), ('O', 'E', 'O')]), (5, [('O', 'E', 'O', 'E', 'O'), ('O', 'B', 'A', 'O')]), (5, [('O', 'E', 'O'), ('O', 'E', 'O', 'B', 'A', 'O')])]
2 3408 5085039141/40960000000 0.1241464634033203 [(5, [('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)]), (5, [('O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O',)]), (5, [('O',), ('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O')]), (5, [('O',), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')]), (5, [('O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'A', 'O'), ('O', 'E', 'O')]), (5, [('O', 'E', 'O', 'E', 'O'), ('O', 'B', 'A', 'O')]), (5, [('O', 'E', 'O'), ('O', 'E', 'O', 'B', 'A', 'O')])]
```

### pure_probe.py

```python
import itertools,math
from fractions import Fraction as F
best=None;n=0
for R in range(1,4):
 for seq in set(itertools.permutations('AB'+'O'*R)):
  if any(a==b=='O' for a,b in zip(seq,seq[1:])):continue
  n+=1
  for s in (F(0),F(1,20)):
   for x in (s,F(1,2)):
    for y in (s,1-s):
     H={'O':s,'A':x,'B':1-x}
     def c(a,b):
      if b=='0':return F(1)
      if a=='O':return 2-H[b]
      if b=='O':return 1+y if a=='A' else 2-y
      return 1+s
     z=math.prod(c(a,b) for a,b in zip(seq,(*seq[1:],'0')))*F(2)**(-R)
     if best is None or z<best[0]:best=(z,R,seq,s,x,y)
print(n,best,float(best[0]))
```

### pure_results.txt

```text
14 (Fraction(1, 4), 2, ('O', 'B', 'A', 'O'), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)) 0.25
```

### finite.py

```python
import itertools,math,json,functools
from collections import Counter
from fractions import Fraction as F

def sigs(sp,maxR,blocks):
 out=set()
 for R in range(1,maxR+1):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in (range(1,len(seq)+1) if blocks==2 else [len(seq)]):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    z=tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))));out.add((R,z))
 return out
S=sigs('ABEE',6,2);T=sigs('AB',3,1);out=[];bad=[];profiles=0
# all small + all finite failures of preceding even denominator 2/3 test
Ds=sorted(set(range(7,112))|{d+2 for d in (110,112,114,130,132,164,168,174,180,198,220,240,258,272,684)})
for D in Ds:
 d=D-2;Q=2*D-1;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 Qp=[Q**k for k in range(D)]
 best=None
 for a in range(3,D//2+1):
  if math.gcd(a,D)>1:continue
  h={'O':1,'A':a,'B':D-a,'E':2};g=math.gcd(D,2);C={}
  for i in h:
   for j in (*h,'0'):
    if i==j and i in ('A','B'):continue
    if i=='E':C[i,j]=(2*D//g if j=='0' else 2*D-h[j]) # doubled E only
    else:C[i,j]=D if j=='0' else D+(-h[j]*pow(h[i],-1,D))%D
  # All products multiplied by 4 for two E factors
  z=min(math.prod(C[i,j] for i,j in sig)*Qp[6-r] for r,sig in S if r<=D-4) # determinant*4 = z * Q^(D-10); for D<10 handle below
  # easier exact scale using Fraction for small D
  if D>=10:P=F(z*Qp[D-10],4)
  else:P=F(z,4*Qp[10-D])
  pp=min(math.prod(C[i,j] for i,j in sig)*Qp[D-4-r] for r,sig in T if r<=D-4)*D*(D-2)
  val=min(P,pp);profiles+=1
  if val<ref:bad.append([D,a,str(P),pp,ref,float(val/ref)])
  if best is None or val<best[0]:best=(val,a,P,pp)
 if best is not None:out.append([D,best[1],str(best[2]),best[3],ref,float(best[0]/ref)])
print(json.dumps({'path_signatures':len(S),'pure_signatures':len(T),'profiles':profiles,'undershoots':bad,'minimum_ratio':min(out,key=lambda z:z[-1])},indent=2))
```

### finite_results.json

```json
{
  "path_signatures": 789,
  "pure_signatures": 13,
  "profiles": 2381,
  "undershoots": [],
  "minimum_ratio": [
    86,
    7,
    "10871837208295133821325936786114640892863065973976058506910462834033012916196941205655211397541094342184575620304772955768585168219772850613781039187383788530129887337842506435446247756858940",
    29600632399055658471509273266396165120064146013178512237302436623753749452502596223800743637002643419057163873770978467806904155489129442007269384005986113308925071407235059538525918262372240,
    9048941486167541456997966222144528477202810144231659000213899648984140885660661007910633642177944691510486740688261550686097676620910294776432549325685327294780780324018042060704934288802520,
    1.2014485036635634
  ]
}
```

## Next falsifiable question

Can complementary-extra2+2 with a=1 or a=2 be classified and excluded using support-independent matching and marked positive-class bounds, or do these repeated-small profiles yield a lower valid sparse primitive cyclic construction? Evidence required: exact weighted row bounds and pure exceptional cycle treatment, or a concrete cyclic kernel with primitive/full dual. Next action: for a1 analyze the shared witness E/B and inverse class of B when two E rows coexist, and for a2 exploit the three numerator-2 rows and their finite pure-cycle options. Tiny D=4,5,6 and overlapping profiles require explicit checks.
