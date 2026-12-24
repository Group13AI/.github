# Small-complement extra-four slack-three profiles: exact weighted functional obstruction

**Group 13 mathematical research grid.** Scope D=d+3=s+1 and top profile `{4,a,D−a,1^(D−4)}` where smaller complementary unit is a=1 at D≥8; a=2 at odd D≥9; a=3 at D8,11,14 or D≥16 coprime3; a=4 at odd D≥9. Primitive integral balanced residual, exact augmented cyclic quotient, positive integer relation weights, at most two nonzero rows per column. Every weighted rooted/cyclic functional graph in these cases exceeds the previous minimum-denominator sparse reference. Combined with previous generic and near extra4 results this leaves only small D5…7 and D10/13 a3 exceptions. Other slack-three profiles and dense relation matrices remain separate. No live or archived data.

## 1. Single extra-four with a=1,2,3: matching and row bounds

Let C=h4, B=D−a, O=1, A=a when a>1. Only C and B can share strict witnesses (other h-pairs sum≤D). Use inverse B class j=(D−a)^(-1)=−a^(-1) mod D and set λ_B=−1/D, other λ=g/D with g_k=−j k mod D. In the stated scopes every g_k≤D−k, as checked below. At shared row coefficients M for C,N for B, strict C implies `4M−a N≥D+Σ_other(D−h) coefficient`, hence N<4M/a. The inverse g_C is 4 for a1, 2 for a2, ≥(D+4)/3>4/3 for a3, so the shared row y numerator g_C M−N+other positive terms is positive. Negative row elsewhere involving B coefficient W must satisfy W≥D+Σ g_k A_tk. For a1 all g_k≥1, and other f_k/g_k≤(D−1)/D; for a2,a3 the small complementary A has g_A=1, ordinary g≥2 and extra4 g≥1, so in both cases every other f_k/g_k≤(D−a)/D. Therefore x_t≤`a W/D+(D−a)(W−D)/D<W`, alternate strict witness, contradiction to failed matching. This argument is support-independent.

The same inverse class gives strong B-row bound `B_B≥D+Σ W g_child` by positive parent condition `g_k a≥k` for every child role possible as parent. Details:

- a1: g_C=4,g_O=1, all fit f for D≥8, parent inequality equality. E strict slope1/4 if B child; its cycle parent has slope≥4 (ordinary D−4 or B4), compensates its ratio>1/4. Other slopes≥1.
- a2: g_E=2,g_A=1,g_O=(D+1)/2, all fit f. A direct inverse class fails (g_E=D−2>D−4), so use A strict affine `[D+ΣW(D−k)]/2`, slopes≥1. E weak strict `[D+ΣW(D−k)]/4`, B-child slope1/2; its next parent receives E with slope≥2 (A:(D−4)/2 for D≥9, B2, O D−4). Thus cycle ratio compensation works.
- a3: inverse B j=−3^(-1), g_A=1,g_O=3^(-1) mod D, g_E=4·3^(-1) mod D. The latter equals (D+4)/3 for D≡2 mod3 or (2D+4)/3 for D≡1, and fits ≤D−4 in specified ranges (D8,11,14 and D≥16). Parent inequality holds. A inverse class is also admissible: g_E=(D−4)/3 or (2D−4)/3, other roles fit and parent inequality holds. Hence A/B strong. E with B child slope3/4 is compensated by its parent receiving E: ordinary D−4≥4, A or B residue slope≥2 by explicit mod3 costs.

Strict witness and row congruence give leaf minimum D/gcd(D,h). All noncompensated slopes≥1; for a compensated cycle, product diagonal/weight ratios>1 and deleted-edge reduction at its row slope pays cycle cancellation, since other ratios compensate as in previous theorems. Rank budget ≤2 components/leaves uses a prime dividing D; h4 sole possible nonunit for a1/a2/a3 except none of the complementary roles, choose odd prime if available, or D power2≥8 makes E leaf diagonal D/4 even. Thus cut cycles with attachments at attached recipient keeping one child, pure cycles at a strong row, split branches to one/two paths. Only a2 pure weak A2/E4 cycle may lack a strong row.

For this pure weak pair let X A diagonal,Y E diagonal, u incoming E weight at A,v incoming A weight at E. D odd, congruences `X+2u=kD`, `2Y+v=lD`; strict 2X≥D+u(D−4),4Y≥D+v(D−2) imply u≤2k−1,v≤2l−1. Then `XY−uv=D(klD−kv−2lu)/2≥D[(D−6)kl+k+2l]/2≥D(D−3)/2`. Remaining component strong O/B one path. For all other a1/a2/a3 graphs the necessary unary comparison is strong D+α, weak m affine `(2D−k)/m`, leaves D/gcd(D,h). This is arithmetic lower, not feasibility of modified graph.

## 2. Duplicate extra4 a=4: marked rejecting row

At odd D≥9, h profile has two E4 and B=D−4, O. No overlap possible, so matching immediate. B inverse class j=−4^(-1) gives g_E=1,g_O=4^(-1) modD, admissible and parent-safe, hence strong B row. Both E weak strict affine `[D+ΣW(D−h_child)]/4`, slopes≥1. Pure E-E 2cycle congruence X=kD−u,Y=lD−v and strict give u≤4k−1,v≤4l−1, so `XY−uv≥D[(D−8)kl+k+l]≥D(D−6)`. Remaining strong one path. To treat other graphs strengthen the two weak rows by a positive class.

Take j=3·4^(-1) modD, equal (D+3)/4 for D≡1 mod4 or (3D+3)/4 for D≡3. Differences δ_E=1 for both, δ_B=−1, δ_O=−J (J=j−1). Only E rows can reject (ordinary never; B strong with E-child slope1 pays δ_E), so at least one E row R must satisfy `B_R≥D+J W_O+W_B−W_U`, where U denotes other E. All E rows also have strict affine `B≥D/4+(D−1)W_O/4+W_B+(D−4)W_otherE/4`, and congruence `4(B−W_B+W_otherE)+W_O≡0 modD`.

For generic U retaining B, if no others congruence forces B_diag≥D+W_B; if one other E, congruence gives B_diag−W_B≥D−1; if one O, strict gives ≥(2D−1)/4. With at least two other weight units, after subtracting them strict gives ≥W_B+(3D−16)/4. Thus safe retained unit B cost min(D−3,(2D−1)/4). For retaining the other E, if no O, congruence B_diag+W_E−W_B=kD and strict give W_E≤4k−1 so B_diag−W_B≥D−3; if O present, subtracting B/O weights from strict gives ≥(3D−9)/4. Hence safe E cost `(3D−9)/4`. Retaining O ordinary strict gives `(2D−1)/4`. These costs pay at least all removed incoming weights, not merely individual role slopes.

At marked R retaining O, subtract deleted B/U and surplus O weights using the strict and marked inequalities. Remaining lower is at least max of `f+mW_U,g−2W_U`, f=(2D−1)/4,g=D+J,m=(D−8)/4>0. Convex combination with weights 2 and m eliminates W_U, yielding `(2f+mg)/(m+2)` = `(5D−25)/4` for D≡1 mod4 or `(7D−41)/4` for D≡3. At R retaining B, analogous subtracting yields f=D/4+1,g=D+1, giving D−5. At R retaining U use generic E cost. All leaf costs D. These replacements pay every deleted incoming weight, so even if R is recipient at cycle attachment its marked strength is retained after cutting. Every diagonal>incoming weight; pure E pair already treated, other pure cycles cut at strong row. Thus all remaining functional graphs reduce to one/two paths respecting R,U roles.

## 3. Exact motif bounds and all-D comparison

For each profile compress ordinary runs into one representative per run and normalize by D with s0=1/D. Support s=D−1, ordinary count D−3 for a1 (two specials) and D−4 for a2/3/4 (three specials). Scale motif product M by `2^(2−R)` for a1 and `2^(1−R)` for a2/3/4, where R ordinary-run count. All displayed comparison costs normalized are positive affine in s0 on [0,1/20] (use appropriate D mod3 and mod4 formulas for inverses); endpoint products therefore bound whole interval by log concavity. Exact finite enumeration gives minima:

- a1 76 motifs: 154791/640000 >.24, all leaf gcd options;
- a2 654 motifs: 3162159/25600000 >.123;
- a3 654 motifs: min1/6 (both modulo3 cases, all leaf gcd options);
- a4 marked 654 motifs: 3/32=.09375 for both modulo4 cases.

The prior d=D−3 explicit parameter1 determinant `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`. Ratio ≥normalized motif factor times `[1+6/(2D−7)]^(D−5)` after dropping beneficial denominator prefactor; a1 with R=1 loses only ≥39/40. At D31 the degree-four binomial lower exceeds 100/9, so even all lower constants >.09 suffice for D≥31. The pure a2 or a4 weak-cycle remainder contains B/O only, strong one path. Its product≥`D(2D−B)(D+u_B)Q^(D−6)` and the earlier cycle factors are respectively ≥D(D−3)/2 or D(D−6). These give ratio at least `(D−3)/(4(D−3))=1/4` times the same power for a2 (use 2D−B≥D, D+u≥D, D/Q>.5), and `(D−6)/(2(D−3))` times power for a4. Both suffice at D≥31.

Finite exact rational count-state DP for all small D in stated scopes (through D31 as control), and explicit pure-cycle lower with one remaining B interior, gives every lower strictly above optimized prior reference. Counts a1 24,a2 12,a3 14,a4 12; closest ratios 3.59533,1.97743,3.89116,1.37469 respectively, and pure-cycle minima 4.74584 (a2) and6.39081 (a4). Thus all stated scopes excluded for arbitrary weighted functional graphs, including duplicate4 pure cycles. D5…7 and D10/13,a3 await tiny/local matching proof separate. All calculations exact except printed ratios.

## Appendix: exact motif and finite DP verification

### probe.py

```python
import sys,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for mode,sp,power in ((1,'EB',2),(2,'EAB',1),(3,'EAB',1),(4,'RUB',1)):
 for t in (1,2):
  best=None
  for R,bs in motifs(sp):
   for s in (F(0),F(1,20)):
    for g in ((1,2,4) if mode in (1,3) else (1,)):
     H={'O':s,'E':4*s,'A':mode*s,'B':1-mode*s,'R':4*s,'U':4*s}
     def c(i,j):
      if j=='0':return F(1,g) if i=='E' else F(1)
      if i=='O':return 2-H[j]
      if i=='E':return (2-H[j])/4
      if mode==1:return 1+H[j]
      if mode==2:
       if i=='A':return (2-H[j])/2
       return {'O':(3+s)/2,'A':1+s,'E':1+2*s}[j]
      if mode==3:
       if i=='A':return {'O':(4-s)/3 if t==1 else (5-s)/3,'B':1+s,'E':(4-4*s)/3 if t==1 else (5-4*s)/3}[j] # relaxed g_E use min? verify separately
       return {'O':(5+s)/3 if t==1 else (4+s)/3,'A':1+s,'E':(5+4*s)/3 if t==1 else (4+4*s)/3}[j]
      if i=='B':return 1+s if j in ('R','U') else (7+s)/4 if t==1 else (5+s)/4
      if i=='R':return (5-25*s)/4 if j=='O' and t==1 else (7-41*s)/4 if j=='O' else 1-5*s if j=='B' else (3-9*s)/4
      return (2-s)/4 if j in ('O','B') else (3-9*s)/4
     z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)
     if best is None or z<best[0]:best=(z,R,bs,s,g)
  print(mode,t,best,float(best[0]))
```

### probe_results.txt

```text
1 1 (Fraction(154791, 640000), 4, (('O', 'E', 'O', 'B', 'O'), ('O',)), Fraction(1, 20), 1) 0.2418609375
1 2 (Fraction(154791, 640000), 4, (('O', 'E', 'O', 'B', 'O'), ('O',)), Fraction(1, 20), 1) 0.2418609375
2 1 (Fraction(3162159, 25600000), 4, (('O',), ('O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), 1) 0.1235218359375
2 2 (Fraction(3162159, 25600000), 4, (('O',), ('O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), 1) 0.1235218359375
3 1 (Fraction(1, 6), 4, (('O',), ('O', 'E', 'O', 'B', 'A', 'O')), Fraction(0, 1), 1) 0.16666666666666666
3 2 (Fraction(5, 24), 4, (('O',), ('O', 'E', 'O', 'B', 'A', 'O')), Fraction(0, 1), 1) 0.20833333333333334
4 1 (Fraction(3, 32), 3, (('O', 'B', 'R', 'U', 'O'), ('O',)), Fraction(0, 1), 1) 0.09375
4 2 (Fraction(3, 32), 3, (('O', 'B', 'R', 'U', 'O'), ('O',)), Fraction(0, 1), 1) 0.09375
```

### finite.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for mode in (1,2,3,4):
 for D in range(8 if mode==1 else 9 if mode==2 else 8 if mode==3 else 9,32):
  if math.gcd(mode,D)>1 or (mode==3 and D in (10,13)) or D-mode<=4:continue
  d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
  if mode==4:
   vals=['O','R','U','B'];cnt=[D-4,1,1,1];H={'O':1,'R':4,'U':4,'B':D-4}
   def c(i,k):
    if k is None:return F(D)
    if i=='O':return F(2*D-H[k])
    if i=='B':return F(D+(-H[k]*pow(D-4,-1,D))%D)
    if i=='R':return F(5*D-25 if D%4==1 else 7*D-41,4) if k=='O' else F(D-5) if k=='B' else F(3*D-9,4)
    return F(2*D-1,4) if k=='O' else min(F(D-3),F(2*D-1,4)) if k=='B' else F(3*D-9,4)
  else:
   h=[4,mode,D-mode]+[1]*(D-4);vals=sorted(set(h));cnt=[h.count(v) for v in vals]
   def c(i,k):return F(D,math.gcd(i,D)) if k is None else F(2*D-k,i) if i==4 or (mode==2 and i==2) else F(D+(-k*pow(i,-1,D))%D)
  @functools.lru_cache(None)
  def dp(rem,last,n):
   if not any(rem):return c(last,None)
   best=None
   for i,v in enumerate(vals):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n)*(c(last,v) if last is not None else 1)
    if last is not None and n==1:z=min(z,c(last,None)*dp(q,v,2))
    best=z if best is None else min(z,best)
   return best
  z=dp(tuple(cnt),None,0);pure=None
  if mode in (2,4):
   b=D-mode;u=(-pow(b,-1,D))%D;cycle=F(D*(D-3),2) if mode==2 else F(D*(D-6));pure=cycle*D*(2*D-b)*(D+u)*(2*D-1)**(D-6)
  assert z>ref and (pure is None or pure>ref),(D,mode,z/ref,pure/ref if pure else None)
  rows.append({'D':D,'mode':mode,'path':str(z),'pure':str(pure) if pure else None,'ref':ref,'ratios':[float(z/ref),float(pure/ref) if pure else None]})
print(json.dumps(rows,indent=2))
```

### finite_results.json

```json
[
  {
    "D": 8,
    "mode": 1,
    "path": "3499200",
    "pure": null,
    "ref": 952560,
    "ratios": [
      3.673469387755102,
      null
    ]
  },
  {
    "D": 9,
    "mode": 1,
    "path": "139283550",
    "pure": null,
    "ref": 38740086,
    "ratios": [
      3.595334042366349,
      null
    ]
  },
  {
    "D": 10,
    "mode": 1,
    "path": "6307536400",
    "pure": null,
    "ref": 1439474400,
    "ratios": [
      4.381832980148865,
      null
    ]
  },
  {
    "D": 11,
    "mode": 1,
    "path": "320226191208",
    "pure": null,
    "ref": 81192375000,
    "ratios": [
      3.944042666666667,
      null
    ]
  },
  {
    "D": 12,
    "mode": 1,
    "path": "18013006973520",
    "pure": null,
    "ref": 3727806156360,
    "ratios": [
      4.8320664267341416,
      null
    ]
  },
  {
    "D": 13,
    "mode": 1,
    "path": "1111950683593750",
    "pure": null,
    "ref": 216021983164130,
    "ratios": [
      5.14739596084954,
      null
    ]
  },
  {
    "D": 14,
    "mode": 1,
    "path": "74730855352872600",
    "pure": null,
    "ref": 14538501972618624,
    "ratios": [
      5.140203268095877,
      null
    ]
  },
  {
    "D": 15,
    "mode": 1,
    "path": "5431475453365353600",
    "pure": null,
    "ref": 1260194471119202580,
    "ratios": [
      4.310029584990606,
      null
    ]
  },
  {
    "D": 16,
    "mode": 1,
    "path": "424475654287913068288",
    "pure": null,
    "ref": 75537109375000000000,
    "ratios": [
      5.619432061936949,
      null
    ]
  },
  {
    "D": 17,
    "mode": 1,
    "path": "35494205141394931774590",
    "pure": null,
    "ref": 7759725873037857890010,
    "ratios": [
      4.574157092935977,
      null
    ]
  },
  {
    "D": 18,
    "mode": 1,
    "path": "3161977180034695312500000",
    "pure": null,
    "ref": 571651468929412220162880,
    "ratios": [
      5.531302466442429,
      null
    ]
  },
  {
    "D": 19,
    "mode": 1,
    "path": "298956865802818194244277800",
    "pure": null,
    "ref": 50349761826813196064004912,
    "ratios": [
      5.937602382929488,
      null
    ]
  },
  {
    "D": 20,
    "mode": 1,
    "path": "29898237580603554566113491600",
    "pure": null,
    "ref": 4902133902599935176155968680,
    "ratios": [
      6.099025072478433,
      null
    ]
  },
  {
    "D": 21,
    "mode": 1,
    "path": "3153300845078011269591212242518",
    "pure": null,
    "ref": 598320538010745542907714843750,
    "ratios": [
      5.270253392206603,
      null
    ]
  },
  {
    "D": 22,
    "mode": 1,
    "path": "349781086916301511617173348032360",
    "pure": null,
    "ref": 56727879781570530933736960118000,
    "ratios": [
      6.165946766618566,
      null
    ]
  },
  {
    "D": 23,
    "mode": 1,
    "path": "40708039636581133671606445312500000",
    "pure": null,
    "ref": 8190628378412699755551665433043260,
    "ratios": [
      4.970075280655101,
      null
    ]
  },
  {
    "D": 24,
    "mode": 1,
    "path": "4959713942675803442926646502904440000",
    "pure": null,
    "ref": 772459991269195076213109284091751200,
    "ratios": [
      6.420674208028192,
      null
    ]
  },
  {
    "D": 25,
    "mode": 1,
    "path": "631320765118708973994310162912339078750",
    "pure": null,
    "ref": 99616020435545595879477697638124573750,
    "ratios": [
      6.337542519350002,
      null
    ]
  },
  {
    "D": 26,
    "mode": 1,
    "path": "83802889312101394634914285362723242361648",
    "pure": null,
    "ref": 14144305464565971930423660278320312500000,
    "ratios": [
      5.924850076381813,
      null
    ]
  },
  {
    "D": 27,
    "mode": 1,
    "path": "11581021440037720515026849360106988593282600",
    "pure": null,
    "ref": 2475186329813543920246064454607422342645000,
    "ratios": [
      4.678848335797863,
      null
    ]
  },
  {
    "D": 28,
    "mode": 1,
    "path": "1663545100909028484510230489997863769531250000",
    "pure": null,
    "ref": 250117938399718043167147216519753578207881800,
    "ratios": [
      6.651042750282415,
      null
    ]
  },
  {
    "D": 29,
    "mode": 1,
    "path": "248024141008636170579366835712490099043030852950",
    "pure": null,
    "ref": 36776682289615320056622224400113318414371992738,
    "ratios": [
      6.744059702162723,
      null
    ]
  },
  {
    "D": 30,
    "mode": 1,
    "path": "38330299455846050233882287899167121541055114284600",
    "pure": null,
    "ref": 6349242430339857243981449563600609026445952452800,
    "ratios": [
      6.036987857430786,
      null
    ]
  },
  {
    "D": 31,
    "mode": 1,
    "path": "6132495268669029011883063180218854175783868186300928",
    "pure": null,
    "ref": 932284316581478728583092357713962793350219726562500,
    "ratios": [
      6.577923879654869,
      null
    ]
  },
  {
    "D": 9,
    "mode": 2,
    "path": "153211905/2",
    "pure": "183854286",
    "ref": 38740086,
    "ratios": [
      1.9774337233014918,
      4.745840935923581
    ]
  },
  {
    "D": 11,
    "mode": 2,
    "path": "173455853571",
    "pure": "436851779364",
    "ref": 81192375000,
    "ratios": [
      2.1363564444444445,
      5.380453267489712
    ]
  },
  {
    "D": 13,
    "mode": 2,
    "path": "1191375732421875/2",
    "pure": "1547241210937500",
    "ref": 216021983164130,
    "ratios": [
      2.7575335504551104,
      7.162424806376911
    ]
  },
  {
    "D": 15,
    "mode": 2,
    "path": "2885471334600344100",
    "pure": "7657597003362451650",
    "ref": 1260194471119202580,
    "ratios": [
      2.28970321702626,
      6.0765200759543045
    ]
  },
  {
    "D": 17,
    "mode": 2,
    "path": "37466105427027983539845/2",
    "pure": "50509860649771059290754",
    "ref": 7759725873037857890010,
    "ratios": [
      2.41413846571621,
      6.50923260385704
    ]
  },
  {
    "D": 19,
    "mode": 2,
    "path": "156952354546479551978245845",
    "pure": "428387602997450071281800424",
    "ref": 50349761826813196064004912,
    "ratios": [
      3.117241251037981,
      8.508234944009548
    ]
  },
  {
    "D": 21,
    "mode": 2,
    "path": "3296632701672466327299903708087/2",
    "pure": "4542728316180240680681207023584",
    "ref": 598320538010745542907714843750,
    "ratios": [
      2.754905182289815,
      7.592465956932696
    ]
  },
  {
    "D": 23,
    "mode": 2,
    "path": "21202103977386007120628356933593750",
    "pure": "58894733270516686446189880371093750",
    "ref": 8190628378412699755551665433043260,
    "ratios": [
      2.5885808753411985,
      7.1905024315033295
    ]
  },
  {
    "D": 25,
    "mode": 2,
    "path": "655602333007890088378706707639736735625/2",
    "pure": "916527676245144003151503022720434633750",
    "ref": 99616020435545595879477697638124573750,
    "ratios": [
      3.290647077354809,
      9.200605206249566
    ]
  },
  {
    "D": 27,
    "mode": 2,
    "path": "5997314674305248123853189847198261950092775",
    "pure": "16861021827189611868204396598980256453975116",
    "ref": 2475186329813543920246064454607422342645000,
    "ratios": [
      2.4229750310381792,
      6.812021230118766
    ]
  },
  {
    "D": 29,
    "mode": 2,
    "path": "256291612375590709598679063569573102344465214715/2",
    "pure": "361972351305772557754183763856285961829713834116",
    "ref": 36776682289615320056622224400113318414371992738,
    "ratios": [
      3.4844308461174065,
      9.842441698662501
    ]
  },
  {
    "D": 31,
    "mode": 2,
    "path": "3162067872907468084252204452300346684388557033561416",
    "pure": "8968278708504801721715304006955293613481338483118154",
    "ref": 932284316581478728583092357713962793350219726562500,
    "ratios": [
      3.391742000447042,
      9.619682052992042
    ]
  },
  {
    "D": 8,
    "mode": 3,
    "path": "3706560",
    "pure": null,
    "ref": 952560,
    "ratios": [
      3.891156462585034,
      null
    ]
  },
  {
    "D": 11,
    "mode": 3,
    "path": "320226191208",
    "pure": null,
    "ref": 81192375000,
    "ratios": [
      3.944042666666667,
      null
    ]
  },
  {
    "D": 14,
    "mode": 3,
    "path": "72147566525859720",
    "pure": null,
    "ref": 14538501972618624,
    "ratios": [
      4.962517229198736,
      null
    ]
  },
  {
    "D": 16,
    "mode": 3,
    "path": "321377203151569856256",
    "pure": null,
    "ref": 75537109375000000000,
    "ratios": [
      4.254560517481675,
      null
    ]
  },
  {
    "D": 17,
    "mode": 3,
    "path": "33462550301651787531600",
    "pure": null,
    "ref": 7759725873037857890010,
    "ratios": [
      4.3123366532729746,
      null
    ]
  },
  {
    "D": 19,
    "mode": 3,
    "path": "222197670529121630857233500",
    "pure": null,
    "ref": 50349761826813196064004912,
    "ratios": [
      4.413082852177322,
      null
    ]
  },
  {
    "D": 20,
    "mode": 3,
    "path": "27707890505101462656508107600",
    "pure": null,
    "ref": 4902133902599935176155968680,
    "ratios": [
      5.6522100488536395,
      null
    ]
  },
  {
    "D": 22,
    "mode": 3,
    "path": "256411818012455607606117975049000",
    "pure": null,
    "ref": 56727879781570530933736960118000,
    "ratios": [
      4.52003175510461,
      null
    ]
  },
  {
    "D": 23,
    "mode": 3,
    "path": "37240317741613111173654785156250000",
    "pure": null,
    "ref": 8190628378412699755551665433043260,
    "ratios": [
      4.546698497488185,
      null
    ]
  },
  {
    "D": 25,
    "mode": 3,
    "path": "457880994481701014105763414859498672500",
    "pure": null,
    "ref": 99616020435545595879477697638124573750,
    "ratios": [
      4.596459409638463,
      null
    ]
  },
  {
    "D": 26,
    "mode": 3,
    "path": "75891214939862337770325427630585245624528",
    "pure": null,
    "ref": 14144305464565971930423660278320312500000,
    "ratios": [
      5.36549603866966,
      null
    ]
  },
  {
    "D": 28,
    "mode": 3,
    "path": "1196292307675646189174441612556457519531250000",
    "pure": null,
    "ref": 250117938399718043167147216519753578207881800,
    "ratios": [
      4.782912874341022,
      null
    ]
  },
  {
    "D": 29,
    "mode": 3,
    "path": "222786596835827577783571613832973562649178590720",
    "pure": null,
    "ref": 36776682289615320056622224400113318414371992738,
    "ratios": [
      6.057822048258446,
      null
    ]
  },
  {
    "D": 31,
    "mode": 3,
    "path": "4379456149858927480822228521119407131681717342061216",
    "pure": null,
    "ref": 932284316581478728583092357713962793350219726562500,
    "ratios": [
      4.69755424602402,
      null
    ]
  },
  {
    "D": 9,
    "mode": 4,
    "path": "53255475",
    "pure": "248322672",
    "ref": 38740086,
    "ratios": [
      1.3746865456106627,
      6.40996697839029
    ]
  },
  {
    "D": 11,
    "mode": 4,
    "path": "133427579670",
    "pure": "518885032050",
    "ref": 81192375000,
    "ratios": [
      1.6433511111111112,
      6.3908098765432095
    ]
  },
  {
    "D": 13,
    "mode": 4,
    "path": "1841217041015625/4",
    "pure": "2823199462890625",
    "ref": 216021983164130,
    "ratios": [
      2.1308213798971307,
      13.069037796702402
    ]
  },
  {
    "D": 15,
    "mode": 4,
    "path": "2232649765686239100",
    "pure": "10605086387009635725",
    "ref": 1260194471119202580,
    "ratios": [
      1.7716708149841196,
      8.415436371174568
    ]
  },
  {
    "D": 17,
    "mode": 4,
    "path": "57973868397611721898497/4",
    "pure": "101224214662496657283090",
    "ref": 7759725873037857890010,
    "ratios": [
      1.8677808129488571,
      13.044818376150749
    ]
  },
  {
    "D": 19,
    "mode": 4,
    "path": "121341316119967384722677460",
    "pure": "630974843823830400557922792",
    "ref": 50349761826813196064004912,
    "ratios": [
      2.4099680260125567,
      12.531833735265295
    ]
  },
  {
    "D": 21,
    "mode": 4,
    "path": "5092052800066166523861407329425/4",
    "pure": "9515452202143846534488488443875",
    "ref": 598320538010745542907714843750,
    "ratios": [
      2.1276441625235987,
      15.903602830984473
    ]
  },
  {
    "D": 23,
    "mode": 4,
    "path": "16355908782554919778770446777343750",
    "pure": "89594033664439727232598114013671875",
    "ref": 8190628378412699755551665433043260,
    "ratios": [
      1.9969052466917816,
      10.938603184656094
    ]
  },
  {
    "D": 25,
    "mode": 4,
    "path": "1010324368258535933298586665396502505625/4",
    "pure": "1968837230452531562325450937695748472500",
    "ref": 99616020435545595879477697638124573750,
    "ratios": [
      2.5355469025994783,
      19.764263035647218
    ]
  },
  {
    "D": 27,
    "mode": 4,
    "path": "4615864259672177176703558530671214025036922",
    "pure": "26156564138142337334653498340470212808542558",
    "ref": 2475186329813543920246064454607422342645000,
    "ratios": [
      1.8648552652680055,
      10.567513169852031
    ]
  },
  {
    "D": 29,
    "mode": 4,
    "path": "394082801824833026587216194520956490701704577465/4",
    "pure": "790186541094921607156930933629199937765981998917",
    "ref": 36776682289615320056622224400113318414371992738,
    "ratios": [
      2.678890381692415,
      21.486074651112496
    ]
  },
  {
    "D": 31,
    "mode": 4,
    "path": "2428547425900720002011881162425031152586822800070680",
    "pure": "14094248453888107154533238889073841510548525178981625",
    "ref": 932284316581478728583092357713962793350219726562500,
    "ratios": [
      2.604942915703841,
      15.117972278638364
    ]
  }
]
```

## Next falsifiable question

Can the remaining small extra4 cases D5–7 and D10,13,a3 be closed by exact matching/row bounds and finite signed-cycle enumeration, or is there a valid primitive sparse improvement? Evidence required: complete exact finite lattice/profile verification or an explicit improving cyclic kernel with signed-box and dual proof. Next action: derive compensated inverse witnesses for D10,13 where B inverse fails at h4, then use finite motif/cycle certificates for residual tiny cases. Extra2+3 and triple2 exception regions remain separate.
