# Remaining small-complement extra-two-plus-two profiles: universal sparse obstruction

> **Erratum (December 24, 2026):** The normalized a2 B→E corner coefficient and all-D threshold are corrected in the [exact corner erratum](small-double2-corner-erratum.md). The finite verifier used the correct inverse, and the conclusion remains unchanged.

**Group 13 mathematical research grid.** Scope: D=d+2=s, top carry profile `{2,2,a,D−a,1^(D−4)}` with smaller complementary unit a=1 at every D≥5, or a=2 at every odd D≥5 (three numerator-2 roles). Primitive residual x=A f, exact augmented cyclic quotient, positive integer offdiagonal weights and at most two nonzero rows per column. Every weighted rooted/cyclic functional graph in these profiles exceeds the earlier minimum-denominator sparse reference. Combined with generic a≥3 obstruction and prior support-four LP theorem (D4), this closes the extra2+2 profile family in the stated model. It does not close extra3 tiny cases, other denominator profiles or dense relation matrices. No live or archived data.

## 1. a1 matching and compensated weak cycle ratio

Write B=D−1, two E numerator2, O all ones. Ordinary witnesses cannot overlap; the E witness sets are disjoint (their f-sum≥1), but B can overlap either E. Use inverse B class j=D−1 with λ_B=−1/D, λ_E=2/D for each E, λ_O=1/D. These are congruent to j f and ≤f for D≥4. Thus y=Aλ is balanced integral ≤x and differs from zero and x. Primitivity forces a negative row. At any strict E witness row with E coefficient M, B coefficient N, other E coefficient M' and ordinary sum S, strictness gives `N≤2M−D−(D−2)M'−(D−1)S`. Then `D y=2M−N+2M'+S>0`. A negative row must contain B elsewhere, with W≥D+Σ other coefficients weighted by their h≥D+Σother coefficients. Hence x≤W/D+(D−1)(W−D)/D<W; it is a B strict witness not shared with any E. Ordinary cannot overlap B by the fraction-sum rule. This yields automatic strict matching, without sparsity assumptions.

At the matched B row, the same negative inverse class gives necessary diagonal `B_B≥D+Σ W h_child` because its parent g_k=h_k and strict parent inequality `B_parent h_parent≥D+W` guarantees positivity there. Ordinary rows strong as before. Each E weak strict affine `[D+Σ W(D−h_child)]/2` has slope at least1 except B child slope1/2. If an E cycle row receives B, its diagonal/weight ratio>1/2. Its next parent receives E, slope≥2 at ordinary or B, or `(D−2)/2≥2` at the other E when D≥6; hence ratios compensate. For D5 the next parent could be the other E with slope1.5, but then its next parent on the cycle is non-E (both E exhausted), with slope≥2 receiving E, so the three ratios compensate (>1/2,>1.5,>2). If the cycle has length two through B, compensation is direct. Thus the product of diagonal factors exceeds cycle edge product, and cutting an edge saves at least its slope times its weight, enough to pay negative cancellation because the other compensating ratios supply the missing factor. In the exceptional three-ratio pattern, cutting E with slope1/2 leaves product>3, cutting the other E with slope1.5 leaves >1, cutting its next parent with slope≥2 leaves >.75; any other cut retains all compensating factors. This handles every cycle containing the potentially small diagonal. Other cycles have all slopes≥1.

At an odd prime dividing D every numerator is unit; if D a power of two≥8, every leaf row vanishes mod2 (E leaf diagonal D/2 even). Any component containing B or O has nonzero numerator null vector mod2; an all-E rooted component has a zero leaf row, and a pure E-E cycle has determinant zero mod2 because X+u,Y+v≡0 mod(D/2) and D/2 even. Hence raw defect contributes at least max(1,leaves) per component, with sum≤2. Cut attached cycles at attached recipient retaining one child, pure cycles at strong O/B except the pure weak E-E two-cycle, and detach branches retaining child to obtain one/two paths. The unary comparison costs are usual D+α strong rows, weak E `(2D−k)/2`, E leaf D/gcd(D,2), others D. The exceptional pure E-E 2cycle has determinant ≥D(D−2) by the previously proved odd/even congruence argument. Its remaining one-component path contains only B and ordinary rows, all strong.

## 2. a2 triple-two profile

Here D odd, with three E numerator2, B=D−2, ordinary O. No h-pairs sum>D, so matching automatic. Inverse class j=(D−1)/2 for B gives λ_B=−1/D, g_E=1 and g_O=(D+1)/2, all other g/D≤f. Parent positivity from strict parent inequality uses 2g_k≥k, true at both roles. Thus B strong `B_B≥D+ΣW g_child`, ordinary strong, each E weak strict with slope `(D−h_child)/2≥1`. Every cycle diagonal exceeds incoming weight. All numerators units modulo any p|D, so the usual ≤2 component/leaf budget applies.

Any attached cycle cuts at an attached recipient and any pure cycle with strong row cuts there to D leaf, as usual. Pure cycles entirely E can have length two or three. For the two-cycle, same congruence argument yields determinant≥D(D−2). For the three-cycle (positive determinant sign), row congruence gives diagonal X=kD−u with u incoming weight and strict `2k≥u+1`; hence each diagonal ≥D−1, and determinant≥(D−1)^3. The residual single component of a pure cycle has at most one leaf, and includes at most one remaining E plus B/O, so any cycle there can be cut to a single path (if pure it contains strong row). All other graphs reduce to one/two paths with the same strict weak E unary costs, E leaf D since D odd.

## 3. Universal comparisons and exact finite residual

For ordinary-run compression let s=1/D, H(O)=s,H(E)=2s,H(B)=1−a s. Normalized costs: O→k=2−H(k), E→k=(2−H(k))/2, B→k=1+H(k) for a1 (b=−1), B→O=(3+s)/2 and B→E=1+2s for a2; leaves1 except E leaf1/g. Marked specials are E,E,B for a1, E,E,E,B for a2. Exact enumeration of all one/two compressed path motifs and appropriate single-path remainders gives minima at the s=0,1/20 endpoints; all factors positive affine, so log concavity extends across the interval.

- a1 path: `2^(1−R)M≥242144721/1024000000>1/6` (327 motifs, both g=1,2); pure-two remainder B only: `2^(1−R)M≥1/2`.
- a2 path: `2^(−R)M≥1/8` (1,136 motifs); pure-two remainder E,B: `2^(−R)M≥1/4`; pure-three remainder B only: even the conservative `2^(−1−R)M≥3/16` suffices.

In a1 ordinary count D−3, compare determinant to prior explicit reference `R1=D(D−2)(D−1)^2(2D−5)^(D−4)` as in other two-slack comparisons: ratio at least `(1/6)[1+4/(2D−5)]^(D−4)` after harmless favorable prefactor drop. For pure two-cycle the same formula uses 1/2 instead. D≥31 strict >1 by monotone degree-four binomial at D31>6. In a2 ordinary count D−4 and exponent −R yields ratio ≥`(1/8)[1+4/(2D−5)]^(D−4)`; preceding d=D−2 odd comparator ratio≤4/5 (a0=(d−1)/2,u0=2). At D≥51 degree-four binomial >32/5, hence >4/5. Pure 2cycle remainder ratio ≥1/4 times that power (cycle factor D(D−2) cancels the reference (1−2s)); pure 3cycle ratio ≥3/16 times power (cycle `(D−1)^3` cancels remaining prefactor up to `(1−s)/(1−2s)>1`, using conservative extra factor 1/2). Thus large ranges excluded.

For finite D5…61 run exact count-state DP over paths and necessary pure-cycle remainders, with a slight strengthening for small D: E unary cost uses integer ceiling `ceil((2D−k)/2)`. This remains safe after all cuts because original diagonal B and removed weights are integers, and B minus paid integer weights is ≥the rational unary lower. This is essential for a2 at D7 where the weaker rational relaxation dips slightly below reference; the integer ceiling restores the strict bound. All finite cases pass exactly: 57 a1 profiles minimum path ratio1.5 at D5, pure2 ratio≥2.25; 29 a2 profiles minimum path ratio1.0666667 at D7, pure2 ratio≥1.875 and pure3≥1.8666667. Exact products recorded. Therefore the entire a1, a2 profile scope is excluded, including the triple-E weak pure cycle. Together with generic a,b≥3 and D4 support-four LP exclusion, complementary-extra2+2 has no strict improvement in the studied two-sparse model.

## Appendix: exact compressed motifs and finite path/pure-cycle replay

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks):
 for R in range(1,len(sp)+blocks+1):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in (range(1,len(seq)+1) if blocks==2 else [len(seq)]):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,mode,g,power):
 H={'O':s,'E':2*s,'B':1-mode*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/2
  return 1+H[b] if mode==1 else (3+s)/2 if b=='O' else 1+2*s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)
for mode,sp,blocks,power,gs in ((1,'EEB',2,1,(1,2)),(1,'B',1,1,(1,)),(2,'EEEB',2,0,(1,)),(2,'EB',1,0,(1,)),(2,'B',1,-1,(1,))):
 for g in gs:
  best=None;mins=[];S=0
  for R,bs in motifs(sp,blocks):
   z=min(score(s,R,bs,mode,g,power) for s in (F(0),F(1,20)));S+=1
   if best is None or z<best:best=z;mins=[]
   if z==best:mins.append((R,bs))
  print(mode,sp,blocks,g,S,best,float(best),mins[:2])
```

### probe_results.txt

```text
1 EEB 2 1 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'B', 'O', 'E', 'O', 'E', 'O')]), (5, [('O', 'B', 'O', 'E', 'O'), ('O', 'E', 'O')])]
1 EEB 2 2 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'B', 'O', 'E', 'O', 'E', 'O')]), (5, [('O', 'B', 'O', 'E', 'O'), ('O', 'E', 'O')])]
1 B 1 1 3 1/2 0.5 [(2, [('O', 'B', 'O')])]
2 EEEB 2 1 1136 1/8 0.125 [(2, [('O',), ('E', 'E', 'B', 'E', 'O')]), (2, [('E', 'O'), ('E', 'B', 'E', 'O')])]
2 EB 1 1 14 1/4 0.25 [(2, [('O', 'B', 'E', 'O')])]
2 B 1 1 3 3/16 0.1875 [(2, [('O', 'B', 'O')])]
```

### finite_ceil.py

```python
import math,functools,json
from fractions import Fraction as F

def path_min(D,vals,cnt,mode,blocks):
 def c(H,k):
  if not k:return F(D,math.gcd(D,H))
  return F((2*D-k+1)//2) if H==2 else F(D+(-k*pow(H,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b<blocks:z=min(z,c(last,0)*f(q,v,b+1))
   best=z if best is None else min(z,best)
  return best
 return f(tuple(cnt),0,0)
rows=[]
for mode in (1,2):
 for D in range(5,62):
  if mode==2 and D%2==0:continue
  d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
  if mode==1:
   vals=[1,2,D-1];cnt=[D-3,2,1];pure2=D*(D-2)*path_min(D,[1,D-1],[D-3,1],mode,1);pure3=None
  else:
   vals=[1,2,D-2];cnt=[D-4,3,1];pure2=D*(D-2)*path_min(D,[1,2,D-2],[D-4,1,1],mode,1);pure3=(D-1)**3*path_min(D,[1,D-2],[D-4,1],mode,1)
  z=path_min(D,vals,cnt,mode,2)
  rows.append({'D':D,'mode':mode,'path':str(z),'pure2':str(pure2),'pure3':str(pure3) if pure3 else None,'ref':ref,'ratios':[float(z/ref),float(pure2/ref),float(pure3/ref) if pure3 else None]})
  if z<=ref or pure2<=ref or (pure3 and pure3<=ref):print('BAD',D,mode,float(z/ref),float(pure2/ref),float(pure3/ref) if pure3 else None)
open('math-radio-two-slack-double2-small/finite_results.json','w').write(json.dumps(rows,indent=2))
for mode in (1,2):
 z=[r for r in rows if r['mode']==mode];print(mode,len(z),min((r['ratios'][0],r['D']) for r in z),min((r['ratios'][1],r['D']) for r in z),min((r['ratios'][2],r['D']) for r in z) if mode==2 else None)
```

### finite_results.json

```json
[
  {
    "D": 5,
    "mode": 1,
    "path": "1800",
    "pure2": "2700",
    "pure3": null,
    "ref": 1200,
    "ratios": [
      1.5,
      2.25,
      null
    ]
  },
  {
    "D": 6,
    "mode": 1,
    "path": "44100",
    "pure2": "77616",
    "pure3": null,
    "ref": 29400,
    "ratios": [
      1.5,
      2.64,
      null
    ]
  },
  {
    "D": 7,
    "mode": 1,
    "path": "1467648",
    "pure2": "2649920",
    "pure3": null,
    "ref": 833490,
    "ratios": [
      1.7608465608465609,
      3.1793062904174016,
      null
    ]
  },
  {
    "D": 8,
    "mode": 1,
    "path": "57153600",
    "pure2": "104976000",
    "pure3": null,
    "ref": 34435632,
    "ratios": [
      1.6597226965371217,
      3.0484702589457338,
      null
    ]
  },
  {
    "D": 9,
    "mode": 1,
    "path": "2546899200",
    "pure2": "4735640700",
    "pure3": null,
    "ref": 1295526960,
    "ratios": [
      1.965917559909367,
      3.655377962956479,
      null
    ]
  },
  {
    "D": 10,
    "mode": 1,
    "path": "127727612100",
    "pure2": "239686383200",
    "pure3": null,
    "ref": 73811250000,
    "ratios": [
      1.7304626611796983,
      3.2472879567816557,
      null
    ]
  },
  {
    "D": 11,
    "mode": 1,
    "path": "7116137582400",
    "pure2": "13449500030736",
    "pure3": null,
    "ref": 3417155643330,
    "ratios": [
      2.082473941826472,
      3.9358757500520327,
      null
    ]
  },
  {
    "D": 12,
    "mode": 1,
    "path": "435914768759184",
    "pure2": "828598320781920",
    "pure3": null,
    "ref": 199404907536120,
    "ratios": [
      2.186078437814891,
      4.155355708243182,
      null
    ]
  },
  {
    "D": 13,
    "mode": 1,
    "path": "29112890625000000",
    "pure2": "55597534179687500",
    "pure3": null,
    "ref": 13500037546003008,
    "ratios": [
      2.1565044190280442,
      4.118324411338278,
      null
    ]
  },
  {
    "D": 14,
    "mode": 1,
    "path": "2104919092439244900",
    "pure2": "4035466189055120400",
    "pure3": null,
    "ref": 1176181506377922408,
    "ratios": [
      1.7896209734851136,
      3.430989321947792,
      null
    ]
  },
  {
    "D": 15,
    "mode": 1,
    "path": "163779875209170662400",
    "pure2": "315025576295190508800",
    "pure3": null,
    "ref": 70816040039062500000,
    "ratios": [
      2.3127511100427083,
      4.4485059616637805,
      null
    ]
  },
  {
    "D": 16,
    "mode": 1,
    "path": "13643860316397205766400",
    "pure2": "26317490565850610233856",
    "pure3": null,
    "ref": 7303271409917983896480,
    "ratios": [
      1.8681847559257594,
      3.6035208180967984,
      null
    ]
  },
  {
    "D": 17,
    "mode": 1,
    "path": "1211535535492947004572672",
    "pure2": "2342617539332065497122940",
    "pure3": null,
    "ref": 539893053988889319042720,
    "ratios": [
      2.244028750771592,
      4.339039967312258,
      null
    ]
  },
  {
    "D": 18,
    "mode": 1,
    "path": "114226425628753368164062500",
    "pure2": "221338402602428671875000000",
    "pure3": null,
    "ref": 47699774362244080481688864,
    "ratios": [
      2.394695303195549,
      4.640240033873728,
      null
    ]
  },
  {
    "D": 19,
    "mode": 1,
    "path": "11395532296483893521781883200",
    "pure2": "22122808069408546374076557200",
    "pure3": null,
    "ref": 4657027207469938417348170246,
    "ratios": [
      2.4469542025018227,
      4.750414177079156,
      null
    ]
  },
  {
    "D": 20,
    "mode": 1,
    "path": "1199251529621987022040774496400",
    "pure2": "2332062531287077256156852344800",
    "pure3": null,
    "ref": 569829083819757659912109375000,
    "ratios": [
      2.1045811168201474,
      4.092564941849705,
      null
    ]
  },
  {
    "D": 21,
    "mode": 1,
    "path": "132770561898021527140682620737600",
    "pure2": "258570669296396924106479403886476",
    "pure3": null,
    "ref": 54149339791499143164021643749000,
    "ratios": [
      2.451933161313724,
      4.775139831658477,
      null
    ]
  },
  {
    "D": 22,
    "mode": 1,
    "path": "15425345933008896662317344648227076",
    "pure2": "30081173474801929999076907930782960",
    "pure3": null,
    "ref": 7834514101090408461832027805519640,
    "ratios": [
      1.9688963136669824,
      3.839571042525181,
      null
    ]
  },
  {
    "D": 23,
    "mode": 1,
    "path": "1876446779438597018767382812500000000",
    "pure2": "3663723567292302030444580078125000000",
    "pure3": null,
    "ref": 740274158299645281370896397254594900,
    "ratios": [
      2.5347997878902806,
      4.949144213959329,
      null
    ]
  },
  {
    "D": 24,
    "mode": 1,
    "path": "238517152334136365573472363639677160000",
    "pure2": "466213110611525523635104771273017360000",
    "pure3": null,
    "ref": 95631379618123772044298589732599590800,
    "ratios": [
      2.4941306220467125,
      4.875105979577128,
      null
    ]
  },
  {
    "D": 25,
    "mode": 1,
    "path": "31620935713771858175715013377174548640000",
    "pure2": "61869434981633479451442395965409229717500",
    "pure3": null,
    "ref": 13600293715928819163868904113769531250000,
    "ratios": [
      2.325018589615977,
      4.549124914057649,
      null
    ]
  },
  {
    "D": 26,
    "mode": 1,
    "path": "4364733818338614303901785695975168873002500",
    "pure2": "8547894709834342252761257106997770720888096",
    "pure3": null,
    "ref": 2383512762042671923199913919251591885510000,
    "ratios": [
      1.8312189839495698,
      3.5862592581668373,
      null
    ]
  },
  {
    "D": 27,
    "mode": 1,
    "path": "626301639477239925452652013394585943124723008",
    "pure2": "1227588272643998374592846032171340790887955600",
    "pure3": null,
    "ref": 241185154885442398768320530215476664700457450,
    "ratios": [
      2.5967669518247063,
      5.089816880425644,
      null
    ]
  },
  {
    "D": 28,
    "mode": 1,
    "path": "93286490658667828092919848246803283691406250000",
    "pure2": "182989961099993133296125353899765014648437500000",
    "pure3": null,
    "ref": 35508520831352722813290423558730100538014337816,
    "ratios": [
      2.627157889840888,
      5.1534098524999585,
      null
    ]
  },
  {
    "D": 29,
    "mode": 1,
    "path": "14403772337094130202535081422117943529610088052800",
    "pure2": "28274752074984523446047819271223871290905517236300",
    "pure3": null,
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratios": [
      2.346808190945693,
      4.606808425848752,
      null
    ]
  },
  {
    "D": 30,
    "mode": 1,
    "path": "2302555845883323446192500294514253515430525079524900",
    "pure2": "4522975335789833927598109972101720341844503485582800",
    "pure3": null,
    "ref": 902210628949818124435250668755447864532470703125000,
    "ratios": [
      2.5521267118782682,
      5.013214420954696,
      null
    ]
  },
  {
    "D": 31,
    "mode": 1,
    "path": "380637637365663869703086680151515086772791818460057600",
    "pure2": "748164422777621539449733707986700209445631918728713216",
    "pure3": null,
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratios": [
      2.6428231016048405,
      5.194615629709959,
      null
    ]
  },
  {
    "D": 32,
    "mode": 1,
    "path": "64998825597658892164724780280585644427930157678460273664",
    "pure2": "127833278230567436203256851956614847001860559846295439360",
    "pure3": null,
    "ref": 33646262062322571179753151697215247826508984608703620160,
    "ratios": [
      1.931829023897583,
      3.7993307545956627,
      null
    ]
  },
  {
    "D": 33,
    "mode": 1,
    "path": "11453713084497802732651562870776072906494140625000000000000",
    "pure2": "22538312368420969244426659359974401275962591171264648437500",
    "pure3": null,
    "ref": 4253683936418536763624281611679925284558723707650093949312,
    "ratios": [
      2.6926572955821104,
      5.2985395025370625,
      null
    ]
  },
  {
    "D": 34,
    "mode": 1,
    "path": "2080732631645143582791194898024164236372842358093087226028900",
    "pure2": "4096502077361972306248229441105425273446624440543231416534400",
    "pure3": null,
    "ref": 870697370991140878793233394301629358664059567529042828012608,
    "ratios": [
      2.3897311522562465,
      4.704851781852518,
      null
    ]
  },
  {
    "D": 35,
    "mode": 1,
    "path": "389334200800536852939641988590238273456494200572682113236462400",
    "pure2": "766880601403825617771249833927311893304876552512108280137910800",
    "pure3": null,
    "ref": 145360758789763110361357065366651645420966669917106628417968750,
    "ratios": [
      2.678399617902623,
      5.275705821768402,
      null
    ]
  },
  {
    "D": 36,
    "mode": 1,
    "path": "74971292814751680838552615391524526349677301293984847120725264400",
    "pure2": "147739347636580046974911031473583842129078371692799527305657786336",
    "pure3": null,
    "ref": 28945601828969457650838582446157245480750097504965809763120953800,
    "ratios": [
      2.5900754545624474,
      5.104034405970407,
      null
    ]
  },
  {
    "D": 37,
    "mode": 1,
    "path": "14845140307153679861198485880483709245406515915424878905842922869312",
    "pure2": "29266461022204978430063373012836324939825345805486547534281379576460",
    "pure3": null,
    "ref": 6250981886947424165196744340034555502824851735649937031683131437680,
    "ratios": [
      2.374849355771064,
      4.6818982283912565,
      null
    ]
  },
  {
    "D": 38,
    "mode": 1,
    "path": "3020370945783000835759802508301286039227306901011615991592407226562500",
    "pure2": "5956903983647992882798733946247971005050203530117869377136230468750000",
    "pure3": null,
    "ref": 1101705814385783985283838389596594504298728067030951720862063094776088,
    "ratios": [
      2.7415403516472305,
      5.40698243202887,
      null
    ]
  },
  {
    "D": 39,
    "mode": 1,
    "path": "630972338816408673039897131077113822293071982034921678260786544567532800",
    "pure2": "1244903180947332624301015877035108919468810302505188269643338549496468800",
    "pure3": null,
    "ref": 228540978753204174568383014039632671684693920547470799582285806833945794,
    "ratios": [
      2.760871780013598,
      5.447177078434031,
      null
    ]
  },
  {
    "D": 40,
    "mode": 1,
    "path": "135250230530660906890906839172254574317261201404458264004733667315712769600",
    "pure2": "266943584518766628853716194079624084221182200273625054925845147456784835200",
    "pure3": null,
    "ref": 57252801023674830380812730530951104590542399819241836667060852050781250000,
    "ratios": [
      2.3623338616172345,
      4.662541914907914,
      null
    ]
  },
  {
    "D": 41,
    "mode": 1,
    "path": "29727742989284193148931861606232026469131513177626426830234829354354227974400",
    "pure2": "58693712564467978848422344258804357259991531330076176472944891206503128856956",
    "pure3": null,
    "ref": 12058752936808803234754542474444758521949642126456558141761224995056450788000,
    "ratios": [
      2.4652418989812444,
      4.867311974301095,
      null
    ]
  },
  {
    "D": 42,
    "mode": 1,
    "path": "6695985907059235435549212091249174746020980874141012940207119318524555783990596",
    "pure2": "13224671749813600027378574742978738939196702261837098727833216024688593220017120",
    "pure3": null,
    "ref": 2558820617608134553774862990945521372936908512124208138785843356695441288033680,
    "ratios": [
      2.6168250564271007,
      5.16826840412729,
      null
    ]
  },
  {
    "D": 43,
    "mode": 1,
    "path": "1544689151110015195286782051976582350835623815009814468212425708770751953125000000",
    "pure2": "3051724314976418909055802409942397671577181970129933912539854645729064941406250000",
    "pure3": null,
    "ref": 555758651124012786129082047471668236607245177765905370595650964819307366650879844,
    "ratios": [
      2.7794243921995756,
      5.4910963757457605,
      null
    ]
  },
  {
    "D": 44,
    "mode": 1,
    "path": "364753015662560323029306271218192479049690826122862595309893736348113768478208608400",
    "pure2": "720826132628986165683658796663750848268020702354213046653516339976207522995875746400",
    "pure3": null,
    "ref": 174738533181960907203704123900683126637491436893882823126212311721911814828148611992,
    "ratios": [
      2.0874217553533607,
      4.125169872396528,
      null
    ]
  },
  {
    "D": 45,
    "mode": 1,
    "path": "88116310182215019096272798010023273522905462877145581686481960906629111911368147457600",
    "pure2": "174184462328169875042064048545640014345123557040721147269714082845903724837193130330700",
    "pure3": null,
    "ref": 31336952461860401750974333630751804842987826222017121772296377457678318023681640625000,
    "ratios": [
      2.8118978796505396,
      5.558436562718293,
      null
    ]
  },
  {
    "D": 46,
    "mode": 1,
    "path": "21766675341048524616181340149227507361333666212870765081942624123609399420741499969904100",
    "pure2": "43038897810152243241081523929633056530755555316708416487949761477003474212666155989874576",
    "pure3": null,
    "ref": 10354594532487261218846759854624988300814675578567621190612223870483162866772283436002760,
    "ratios": [
      2.102127251120859,
      4.156502475796504,
      null
    ]
  },
  {
    "D": 47,
    "mode": 1,
    "path": "5495342240234765482417543277447295857586141136953297130391777622583022179924008284825146368",
    "pure2": "10868623476078683149299347172077945729677694072849503067433643360354417685719269693758618880",
    "pure3": null,
    "ref": 1999091117661495180005502317962688652424000331850039423658898194704897452682008114739366960,
    "ratios": [
      2.7489203426920974,
      5.436782435806441,
      null
    ]
  },
  {
    "D": 48,
    "mode": 1,
    "path": "1417299953289897333828811051300401644280847956598832281392221397254616022109985351562500000000",
    "pure2": "2803802985910752081861432455492419730877005690510139008458129246719181537628173828125000000000",
    "pure3": null,
    "ref": 504440168854562637564732684997017346836924822362463892056585866263025557845777344829594437280,
    "ratios": [
      2.8096492721984743,
      5.558246862610834,
      null
    ]
  },
  {
    "D": 49,
    "mode": 1,
    "path": "373249484793392468940781514920440337798087581780216221362112224580100574611201892784676132480000",
    "pure2": "738560938009147684852874534080853949662101252315974719266436472161752829710273189759261496517500",
    "pure3": null,
    "ref": 155624880786098142739675032741303711487077993896603471392054354116254527322847782694170269789920,
    "ratios": [
      2.398392100980389,
      4.7457767310631915,
      null
    ]
  },
  {
    "D": 50,
    "mode": 1,
    "path": "100327752440766713670614327548655609455785732069747777049765266312240422783176239138130234251502500",
    "pure2": "198566213910255486615060093507376699764220657557451660366715762397237188282238020984754216227880000",
    "pure3": null,
    "ref": 41526012661193042369249467849433683516667975008867832261992209691925381775945425033569335937500000,
    "ratios": [
      2.416021814069454,
      4.781730804022509,
      null
    ]
  },
  {
    "D": 51,
    "mode": 1,
    "path": "27513691813976815667246452756289487097581357108340646714792496019245875652762233462354532864002760000",
    "pure2": "54466104314948504294881077876350668658372054531671144236603225119699135442208117362077033257579863696",
    "pure3": null,
    "ref": 9648806163542618867301186786714690344558324598853766961937495997073674665531377467132448673937654250,
    "ratios": [
      2.8515125444156495,
      5.64485423292522,
      null
    ]
  },
  {
    "D": 52,
    "mode": 1,
    "path": "7695044135533890750630014551731829718602272995496806772629885784595887742881889653644084221203158688144",
    "pure2": "15236246558246650275180536309657409861899925385162843090751215605793472462838036030860066797076611781600",
    "pure3": null,
    "ref": 2686255894610001475325458606339410255408285716921676298009374209349771957437744194514913679929316962600,
    "ratios": [
      2.8645983247441436,
      5.671926709893248,
      null
    ]
  },
  {
    "D": 53,
    "mode": 1,
    "path": "2194032226962357554086420048546712462750282318485659096947347701343263406670303083956241607666015625000000",
    "pure2": "4345060124032331620611234970402235664951095345965497213074351679250434742129982623737305402755737304687500",
    "pure3": null,
    "ref": 774093093931299752314139497186830295967009011127518874312470093388960352134628253327171338060948023640096,
    "ratios": [
      2.834326057373503,
      5.613097646906475,
      null
    ]
  },
  {
    "D": 54,
    "mode": 1,
    "path": "637508481013344299463367384103422631438626934270959182188079538209196304498484545622630311268479622931028100",
    "pure2": "1262761548009344137491696733766978825676226508466933744996252955000344691430960488374622659984984201491007600",
    "pure3": null,
    "ref": 240385774689320648823157882211155505579230772733713352681715115594605037822829543257171729766927218765939640,
    "ratios": [
      2.652022491086558,
      5.253062705733575,
      null
    ]
  },
  {
    "D": 55,
    "mode": 1,
    "path": "188706713793778817839453229315764214276648169322685116532811434442579430813353148975970421689205063742509753600",
    "pure2": "373854144577043974848601270835792135074141452049777749729098647727977150826042915512407793586604133484389179200",
    "pure3": null,
    "ref": 67907237518363788761581053086956471960655638432069815004167423837297547743574455125781241804361343383789062500,
    "ratios": [
      2.778889565972226,
      5.505365234095182,
      null
    ]
  },
  {
    "D": 56,
    "mode": 1,
    "path": "56885304044897066322474486275689026702154744008754963868323038283862883281530089773831723531596454127586642113600",
    "pure2": "112717524775243972078318039912885959025691086144951158157596129412718718145286399373337967222607982162232837298816",
    "pure3": null,
    "ref": 24622814793665067976692729868798029731723369570406812632749411478345897838453034849719517321554645836615419960720,
    "ratios": [
      2.3102681200986193,
      4.577767640287974,
      null
    ]
  },
  {
    "D": 57,
    "mode": 1,
    "path": "17457512840036912482862543388992547707309545597023807264067516393857239637910780256707145894730672874268511034013952",
    "pure2": "34597717570417541798785302028886697704377814376754771092531764792035313886994738295738173385124723186727932422320380",
    "pure3": null,
    "ref": 6054987822949258068284345059241464810643977831198413972510953563939131636837472624156252837524017360223377718397440,
    "ratios": [
      2.883162336655819,
      5.7139202558405335,
      null
    ]
  },
  {
    "D": 58,
    "mode": 1,
    "path": "5452521919450593275265445681871103811225477595330604024430761672504256543431845196678864340356085449457168579101562500",
    "pure2": "10807707344186463740446128098260975236778108868553120934851986817767747657648840586830374377314001321792602539062500000",
    "pure3": null,
    "ref": 1909912141776703669936517491859913436933282886562590344190703500156561341214969162572669176296193825791124436654594992,
    "ratios": [
      2.854854838703922,
      5.658745817560251,
      null
    ]
  },
  {
    "D": 59,
    "mode": 1,
    "path": "1732659338875962842868276485377091911821498031547369272914188085334338599155573074361675763197507911640873623111281428800",
    "pure2": "3434930181618250950977567146545727098673475140424912509234459078803419773415135800510706202367473324236916228456936934800",
    "pure3": null,
    "ref": 596326541650833311066213255145940193580698699458248328633598814278525082036924105020788779809223774848699236517920344960,
    "ratios": [
      2.905554621264008,
      5.7601497530349794,
      null
    ]
  },
  {
    "D": 60,
    "mode": 1,
    "path": "560018158636097480345977631316989572230456228640971815877352966069474786729513253095922302490293384492373751826628796195600",
    "pure2": "1110383605546206495072662341669020978895319991404765145988362588857085601266044376003463295543810669280770937979716159535200",
    "pure3": null,
    "ref": 210200156588896276821578235514535588238138556356265374082086118617476362917046398626208514315294451080262660980224609375000,
    "ratios": [
      2.66421380328163,
      5.282506081657515,
      null
    ]
  },
  {
    "D": 61,
    "mode": 1,
    "path": "184052159399375755700631487153998151324162440928107636187349578549791992278284075018556650351575568014016476483127093712526400",
    "pure2": "364985657208928755540780051886775778417554351607155670761524622574156953576297225432632201905527216681128784892512311670479436",
    "pure3": null,
    "ref": 69595757143479907292553645082347679870300982182445477324460587635240526343730449741586620975220768602165030740619945133837440,
    "ratios": [
      2.644588793249715,
      5.24436649861381,
      null
    ]
  },
  {
    "D": 5,
    "mode": 2,
    "path": "1600",
    "pure2": "2250",
    "pure3": "2240",
    "ref": 1200,
    "ratios": [
      1.3333333333333333,
      1.875,
      1.8666666666666667
    ]
  },
  {
    "D": 7,
    "mode": 2,
    "path": "889056",
    "pure2": "1605240",
    "pure3": "1945944",
    "ref": 833490,
    "ratios": [
      1.0666666666666667,
      1.9259259259259258,
      2.3346938775510204
    ]
  },
  {
    "D": 9,
    "mode": 2,
    "path": "1483194240",
    "pure2": "2757814290",
    "pure3": "3486422016",
    "ref": 1295526960,
    "ratios": [
      1.1448578731236903,
      2.1287201078393614,
      2.691122704231489
    ]
  },
  {
    "D": 11,
    "mode": 2,
    "path": "4038125691600",
    "pure2": "7632057557124",
    "pure3": "9928449531000",
    "ref": 3417155643330,
    "ratios": [
      1.1817213241316886,
      2.2334533026088916,
      2.9054718506543584
    ]
  },
  {
    "D": 13,
    "mode": 2,
    "path": "16220039062500000",
    "pure2": "30975769042968750",
    "pure3": "41132812500000000",
    "ref": 13500037546003008,
    "ratios": [
      1.2014810334584818,
      2.294495029174184,
      3.0468665260992776
    ]
  },
  {
    "D": 15,
    "mode": 2,
    "path": "90008336591246808000",
    "pure2": "173128280076020646000",
    "pure3": "233471624191406303640",
    "ref": 70816040039062500000,
    "ratios": [
      1.2710162350450227,
      2.444760819448845,
      3.296874889680673
    ]
  },
  {
    "D": 17,
    "mode": 2,
    "path": "658797942700710239860224",
    "pure2": "1273847584518951440354730",
    "pure3": "1738557892617329906343936",
    "ref": 539893053988889319042720,
    "ratios": [
      1.2202378560593001,
      2.359444291989662,
      3.220189405609779
    ]
  },
  {
    "D": 19,
    "mode": 2,
    "path": "6144347819320369615122934320",
    "pure2": "11928378945532445950346684220",
    "pure3": "16436555925533742208654342584",
    "ref": 4657027207469938417348170246,
    "ratios": [
      1.3193712524300367,
      2.561371968452139,
      3.5294094694506555
    ]
  },
  {
    "D": 21,
    "mode": 2,
    "path": "71095544785747669189522955450400",
    "pure2": "138458573470243585746595955739654",
    "pure3": "192284796452073679605553736448000",
    "ref": 54149339791499143164021643749000,
    "ratios": [
      1.3129531229651095,
      2.5569762069745505,
      3.551009064791226
    ]
  },
  {
    "D": 23,
    "mode": 2,
    "path": "999034164978882672028930664062500000",
    "pure2": "1950593565919512655097808837890625000",
    "pure3": "2726570086367224683821868896484375000",
    "ref": 740274158299645281370896397254594900,
    "ratios": [
      1.3495461833675106,
      2.6349610398394576,
      3.6831896072530124
    ]
  },
  {
    "D": 25,
    "mode": 2,
    "path": "16753635484141290634699869724955118000000",
    "pure2": "32780116650394504418935335381986836781250",
    "pure3": "46073013077864984362059555585771957734400",
    "ref": 13600293715928819163868904113769531250000,
    "ratios": [
      1.2318583579205529,
      2.410250641278582,
      3.3876483876156107
    ]
  },
  {
    "D": 27,
    "mode": 2,
    "path": "330454301691832117000961271218302421473489296",
    "pure2": "647709984824966797376144503497412290610019700",
    "pure3": "914658393934211784554198995752089467392180984",
    "ref": 241185154885442398768320530215476664700457450,
    "ratios": [
      1.3701270372498282,
      2.6855300656154175,
      3.7923494684764254
    ]
  },
  {
    "D": 29,
    "mode": 2,
    "path": "7572509550320247398876630525429258031064017052320",
    "pure2": "14864913517784261156723385687035239935978982453470",
    "pure3": "21076968317942491214376238684809521045320631529216",
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratios": [
      1.2337898033100454,
      2.42194197358949,
      3.434072736727889
    ]
  },
  {
    "D": 31,
    "mode": 2,
    "path": "199483761795632243189681185345799146397830958137622400",
    "pure2": "392096416240526042447273352085242988864181072161615584",
    "pure3": "557934389699607480383210157114730247843309076138687000",
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratios": [
      1.3850450988431107,
      2.72238308872607,
      3.873820530420654
    ]
  },
  {
    "D": 33,
    "mode": 2,
    "path": "5985990322441159346702513627034553939819335937500000000000",
    "pure2": "11779072753631773519146059529760377137437462806701660156250",
    "pure3": "16813671299462015126048220634462097167968750000000000000000",
    "ref": 4253683936418536763624281611679925284558723707650093949312,
    "ratios": [
      1.4072484961073926,
      2.7691462106019493,
      3.95273169111351
    ]
  },
  {
    "D": 35,
    "mode": 2,
    "path": "202974150578379720030932518206263512128083731780041600902262000",
    "pure2": "399802890023330988330824692003167834875126866144597513195891500",
    "pure3": "572276642508267066421906744869169899568745465806503686462255160",
    "ref": 145360758789763110361357065366651645420966669917106628417968750,
    "ratios": [
      1.3963476268856267,
      2.7504182927496297,
      3.936940390741611
    ]
  },
  {
    "D": 37,
    "mode": 2,
    "path": "7722255754586431160673905957295599293843403917072134196514541348384",
    "pure2": "15224045874203959579877955031551123607847142753178474438344639772470",
    "pure3": "21845929316269576353351608779425603722970013987691204594837799799296",
    "ref": 6250981886947424165196744340034555502824851735649937031683131437680,
    "ratios": [
      1.2353668422414006,
      2.435464723708934,
      3.4947996508973596
    ]
  },
  {
    "D": 39,
    "mode": 2,
    "path": "327572977197219957204803737854644481119033149114883040110064183364767840",
    "pure2": "646298761797008073460170255642577650074879114839544169857044915793783640",
    "pure3": "929491014882723045563676667994718858538842351484199847902051614579114584",
    "ref": 228540978753204174568383014039632671684693920547470799582285806833945794,
    "ratios": [
      1.4333227195590075,
      2.8279338144207844,
      4.067064996192467
    ]
  },
  {
    "D": 41,
    "mode": 2,
    "path": "15405646940067028959896199885886849695790375582644147707731923618967226313600",
    "pure2": "30416524177294840302695059649697848868126122790983039130453216695198417452914",
    "pure3": "43832842657724494737598773874351298361099836364997541026163406370614662784000",
    "ref": 12058752936808803234754542474444758521949642126456558141761224995056450788000,
    "ratios": [
      1.2775489323644722,
      2.5223606733371047,
      3.6349399384348198
    ]
  },
  {
    "D": 43,
    "mode": 2,
    "path": "799190777379112139807466115126921617344099487177537699462845921516418457031250000",
    "pure2": "1578900146919617804551598305678753875535253238556529978814069181680679321289062500",
    "pure3": "2279514969895557451722337774905380811552906804655435655149631202220916748046875000",
    "ref": 555758651124012786129082047471668236607245177765905370595650964819307366650879844,
    "ratios": [
      1.4380177002422938,
      2.8409816810342368,
      4.101627505546293
    ]
  },
  {
    "D": 45,
    "mode": 2,
    "path": "45521738162038291496975321883536693576195665360323132698316889916346011649375581796000",
    "pure2": "89985378071343254937461031429904404088895047176630490101476620717900922821363817940750",
    "pure3": "130133039309638782245266393061977660322254335345890782178952313280128252818990068977920",
    "ref": 31336952461860401750974333630751804842987826222017121772296377457678318023681640625000,
    "ratios": [
      1.4526536432488741,
      2.8715420933437197,
      4.1527024514595405
    ]
  },
  {
    "D": 47,
    "mode": 2,
    "path": "2835074636931152532707796184579104471330842974552742672780525059320945358504702302856700736",
    "pure2": "5607177389204571526173027898139674958657645486060126694511577208534100342789309611273767760",
    "pure3": "8121320922666689376599522762106609645324879125214095310330948397351981489564483062331075224",
    "ref": 1999091117661495180005502317962688652424000331850039423658898194704897452682008114739366960,
    "ratios": [
      1.418181798660372,
      2.8048633399780987,
      4.0625066315971035
    ]
  },
  {
    "D": 49,
    "mode": 2,
    "path": "192319682989420160800621238306428949310808426158507286017302773036220894011008975271939310323200",
    "pure2": "380549233831929910195326486735681241279503305059303262566355617305612437411540763135751439133450",
    "pure3": "551958291177899041090289412170347821002442135629793705568892683323545953403824043116160414294016",
    "ref": 155624880786098142739675032741303711487077993896603471392054354116254527322847782694170269789920,
    "ratios": [
      1.2357900742989674,
      2.445298154830292,
      3.5467226602187707
    ]
  },
  {
    "D": 51,
    "mode": 2,
    "path": "14160226384839933882057723115051501070975325259681029716314569067026199902783000199684749111081390000",
    "pure2": "28031584151429133112921468678555951520102753884064566426416320925085065327549227195295929340296719644",
    "pure3": "40710703203982257490004921430276640577948978404954961147997221347655767250740614760945602962203875000",
    "ref": 9648806163542618867301186786714690344558324598853766961937495997073674665531377467132448673937654250,
    "ratios": [
      1.4675625299991433,
      2.9051867843863044,
      4.2192476990371075
    ]
  },
  {
    "D": 53,
    "mode": 2,
    "path": "1127972476471829324543547520549147588874263308357265655661643483142083391612686682492494583129882812500000",
    "pure2": "2233836024965475603894488525347886589652988171691256503723410078485893698996278544655069708824157714843750",
    "pure3": "3248146682771614051136041275898023989163655268715989863224067306385968549875542521476745605468750000000000",
    "ref": 774093093931299752314139497186830295967009011127518874312470093388960352134628253327171338060948023640096,
    "ratios": [
      1.4571535197960779,
      2.885745968383135,
      4.196067253714428
    ]
  },
  {
    "D": 55,
    "mode": 2,
    "path": "96919323024819232294673308306834995373081915273036998743506528010728459305350937424585070772552076479811284000",
    "pure2": "192010606692174453006285220194988260723694864380087359993565573497249077300072827675523989661534069212575373000",
    "pure3": "279508690861270000630313510587984385888870677235294860048141630350090082952287699336079936865885751707757054680",
    "ref": 67907237518363788761581053086956471960655638432069815004167423837297547743574455125781241804361343383789062500,
    "ratios": [
      1.4272311253805585,
      2.8275425964758183,
      4.116036833123774
    ]
  },
  {
    "D": 57,
    "mode": 2,
    "path": "8957829673641156039039782334022267003308209008665099760308064942407979386984124809781222405245537515435612237929344",
    "pure2": "17752841652321359943441405359039664995395573657159947388493183551360201495569622351017314173661038156387860350360610",
    "pure3": "25869618084253543507783625011587596615066459749883872015568352098672066982052072226368959588169640951593507099155456",
    "ref": 6054987822949258068284345059241464810643977831198413972510953563939131636837472624156252837524017360223377718397440,
    "ratios": [
      1.4794133259343178,
      2.931936805064345,
      4.272447582174161
    ]
  },
  {
    "D": 59,
    "mode": 2,
    "path": "888296433135981520154263115508853816331277979421507409290336598164997808883320155929867674038152560398219967176282316560",
    "pure2": "1761013350946450879283228512880067211983737468716418820617495473591667772723799678922796527396087819647957479518022226260",
    "pure3": "2568659312353770865762940848721795929275785984791425289047859570085909636437406595109007474892456149874301168514719956984",
    "ref": 596326541650833311066213255145940193580698699458248328633598814278525082036924105020788779809223774848699236517920344960,
    "ratios": [
      1.489614114234924,
      2.9531024161214945,
      4.307471046388199
    ]
  },
  {
    "D": 61,
    "mode": 2,
    "path": "94283184293761800740806025744176872239237038188045540638227729987583394604831471647069209184364823764044963892916211828477600",
    "pure2": "186968792409212637635726171607688525254420337673460309615641045661488292801081076691229745657550132458754721453202454512083774",
    "pure3": "272965229835412705354956440408191591343079828291732960715923855941026523066375829175778563681376637777223050876700662345696000",
    "ref": 69595757143479907292553645082347679870300982182445477324460587635240526343730449741586620975220768602165030740619945133837440,
    "ratios": [
      1.354726037384518,
      2.6864969946911317,
      3.922153318522888
    ]
  }
]
```

## Next falsifiable question

Can the tiny remaining extra3 profiles D5 with a1/a2 and D7 with a2 be decided exactly (including potential unmatched witnesses and small-weight cycles), or do they contain a genuine sparse improvement? Evidence required: complete finite relation-lattice and row-weight enumeration, or an exact primitive/full LP obstruction that covers those profiles. Next action: derive alternate fractional-class witnesses for these three small configurations, and if necessary enumerate bounded determinant candidates using the strict diagonal constraints. D4 support-four case is already closed by independent LP certificate.
