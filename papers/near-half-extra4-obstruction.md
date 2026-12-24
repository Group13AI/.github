# Half-offset extra-four slack-three profiles: exact functional graph obstruction

**Group 13 mathematical research grid.** Scope D≡2 mod4, D≥14, d=D−3,s=D−1 and top complementary-extra4 profile `{4,a,b,1^(D−4)}` with a=(D−4)/2,b=(D+4)/2 (both unit). This is the inverse-class exceptional case 2b≡4 mod D left out of the generic extra4 theorem. Primitive integral residual, exact augmented cyclic quotient, positive integer weights and relation columns nonzero on at most two rows. Every weighted rooted/cyclic functional graph here exceeds the previous minimum-denominator reference. The inverse-failure r3 cases 3H≡4, small complementary roles and other profiles remain separate. No live or archived data.

No numerator pair sums above D (a≥5), so strict matching automatic. A inverse-class row bound holds: complementary partner residue1, ordinary positive residue≤D−1, extra4 residue ≤D−4 because the only possible inverse violation for A would rA≡4 for r=1,2,3, impossible for A=(D−4)/2 and D≥14. Parent condition follows since b≥4. Thus A and ordinary rows strong, slope≥1. Extra E4 uses strict affine lower `[D+ΣW(D−k)]/4` with min slope a/4≥1. B inverse class fails at extra4, but a positive class supplies another lower.

## 1. Necessary B rejection and strengthened retaining-A cost

Take positive class j=D−1. Differences from f in numerator units are δ_B=4,δ_A=−4,δ_E=8−D,δ_O=2−D. Ordinary never rejects any positive class. A strong bound with B-child slope1 means its negative δ offsets any positive B contribution. At E, strict B-child slope a/4 offsets δ_B=4 because `(D−8)a/4≥4` for D≥14; other contributions nonpositive. Hence a primitive residual must reject this class at B. Integral positive row difference gives

`4 B_B ≥ D+4W_A+(D−8)W_E+(D−2)W_O`. (1)

All slopes≥1. If retaining A child and deleting all E/O incoming contributions, then with no E/O, B-row congruence `b B_B+a W_A≡0` (a≡−b, unit) gives B_B≡W_A modD. By (1), B_B>W_A hence B_B≥D+W_A. If one or more E/O entries, subtract their total weights from (1):

`B_B−W_A−W_E−W_O≥D/4+(D−12)W_E/4+(D−6)W_O/4 ≥D/2−3`.

Thus retain A at unary lower cost D/2−2 (W_A≥1), paying all deleted weights. Retaining E or ordinary child instead, (1) gives safe costs D/2−2 and (D−1)/2 respectively, again paying deleted weights. Strong and E strict rows have monotone slopes≥1, all diagonal bounds exceed incoming weights. Leaf B is unit, so D.

Rank budget: an odd prime divides D≡2 mod4,D≥14, and all h roles units at that prime (a,b units, E4). Thus sum max(1,leaves) per component ≤2 as before. Cut attached cycles retaining child with the stated unary lower and at least deleted-edge-weight saving; this pays negative determinant cancellation since every other row ratio>1. Pure cycles with A/ordinary strong row cut there to leaf D. Remaining branches cut to one/two paths. Only pure weak E,B two-cycle needs separate treatment. Unary costs: A/ordinary strong D+α, E `(2D−k)/4` and E leaf D/2, B costs above, other leaves D. These are necessary arithmetic comparison costs, not assertions of actual feasibility.

## 2. Pure weak E,B cycle

Let X E diagonal,Y B diagonal,u incoming B weight at E,v incoming E weight at B. Since 2b≡4 modD and b unit, row congruences give `2X+u=kD`, `Y+2v=lD`, k,l positive integers. Strict inequalities `4X≥D+u(D−4)/2`, `b Y≥D+v(D−4)` yield u≤4k−2 and v≤[l(D+4)−2]/4. Therefore determinant

`XY−uv = D(klD−2kv−l u)/2 ≥ D[(D−12)kl+2k+4l]/4 ≥ D(D−6)/4>0`.

The remaining component has at most one leaf and only strong A/ordinary rows, reduces to one path. Its minimum is ≥`D(2D−a)(D+u_A)Q^(D−6)` by placing A interior, where u_A=−a^(-1) modD and Q=2D−1. Thus pure-cycle total lower ≥`D³(D−6)(3D+4) Q^(D−6)/8`. Compared to preceding parameter1 determinant `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`, the ratio is at least `[(D−6)/(D−3)]·(3/16)·[1+6/(2D−7)]^(D−5)`. For D≥101, this is already far above one by the monotone degree-six binomial bound used in generic slack-three theorem. Small D pure case checked exactly below.

## 3. All other graph comparisons

Use s0=1/D, A normalized numerator (1−4s0)/2, B=(1+4s0)/2, E=4s0, O=s0. A→O normalized strong 1+y, y=−a^(-1) modD / D relaxed to [s0,1−s0], A→B=1+s0,A→E=1+2s0 (since 2a≡−4). B→A or E=(1−4s0)/2, B→O=(1−s0)/2, E unary (2−H(k))/4, E leaf1/2, others as usual. All affine positive for s0∈[0,1/20]. The existing 654 compressed one/two-path motifs over A,B,E and R ordinary representatives apply. Exact Fraction corner check gives minimum `2^(1−R) M=5733/100000>.057` (M normalized compressed product). Ordinary count D−4 gives restored determinant ratio ≥`(57/1000)[1+6/(2D−7)]^(D−5)` (drop favorable `(1−3s0)(1−2s0)^2` denominator). At D101 previous exact degree-six binomial lower exceeds 1000/57, giving strict exclusion for all larger D.

Finite D14,18,…,98 (22 denominators) exact rational count-state DP of path costs and exact pure-cycle lower plus strong remainder: every value exceeds the **optimized** preceding reference, min ratio path1.446872031 at D14, pure3.832457145 at D18. This fills the finite gap and proves the half-offset extra4 scope all D≥14.

## Appendix: exact path motif and finite comparison verifiers

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks=2):
 out=set()
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;bs=[]
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in (('O',k) if bits[off+i] else (k,)))+(('O',) if bits[off+len(z)] else ());off+=len(z)+1
     if w:bs.append(w)
    R=sum(z.count('O') for z in bs)
    if R:out.add((R,tuple(bs)))
 return out

def score(s,x,y,t,R,bs,extras,g,power):
 H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
 def c(a,b):
  if b=='0':return F(1,g.get(a,1))
  if a=='O':return 2-H[b]
  if a in extras:return (2-H[b])/extras[a]
  if b=='O':return 1+y if a=='A' else 2-y
  if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
  return 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)

def run(sp,extras,g,power,blocks=2):
 M=motifs(sp,blocks);sig={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))):bs for R,bs in M};Rmax=max(R for R,_ in sig);breaks=sorted({F(0),F(1)}|{F(j,m) for m in extras.values() for j in range(1,m)});best=None;ct=0
 for s in (F(0),F(1,20)):
  for x in (s,F(1,2)):
   for lo,hi in zip(breaks,breaks[1:]):
    t={k:int((lo+hi)*m/2) for k,m in extras.items()}
    for y in (max(lo,s),min(hi,1-s)):
     H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
     def c(a,b):
      if b=='0':return F(1,g.get(a,1))
      if a=='O':return 2-H[b]
      if a in extras:return (2-H[b])/extras[a]
      if b=='O':return 1+y if a=='A' else 2-y
      if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
      return 1+s
     C={(a,b):c(a,b) for a in H for b in (*H,'0')};L=math.lcm(*(z.denominator for z in C.values()));C={k:int(v*L) for k,v in C.items()};zmin=None;w=None
     for (R,edges),bs in sig.items():
      # common denominator L^(Rmax+len(sp))*2^(Rmax-power)
      z=math.prod(C[e] for e in edges)*(2*L)**(Rmax-R);ct+=1
      if zmin is None or z<zmin:zmin=z;w=(R,bs)
     z=F(zmin,L**(Rmax+len(sp))*2**(Rmax-power))
     if best is None or z<best[0]:best=(z,*w,s,x,y)
 return {'sp':sp,'g':g,'power':power,'blocks':blocks,'motifs':len(M),'signatures':len(sig),'corners':ct,'minimum':str(best[0]),'float':float(best[0]),'witness':str(best)}
if __name__=='__main__':
 out=[]
 for g in (1,2,4):out.append(run('ABF',{'F':4},{'F':g},1))
 for e,f in itertools.product((1,2),(1,3)):out.append(run('ABEF',{'E':2,'F':3},{'E':e,'F':f},0))
 for e in (1,2):out.append(run('ABEEE',{'E':2},{'E':e},-1))
 print(json.dumps(out,indent=2))
```

### probe2.py

```python
import sys,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
best=None
for R,bs in motifs('ABF'):
 for s in (F(0),F(1,20)):
  for y in (s,1-s):
   H={'O':s,'A':(1-4*s)/2,'B':(1+4*s)/2,'F':4*s}
   def c(i,j):
    if j=='0':return F(1,2) if i=='F' else F(1)
    if i=='O':return 2-H[j]
    if i=='F':return (2-H[j])/4
    if i=='B':return (1-4*s)/2 if j in ('A','F') else (1-s)/2
    return 1+y if j=='O' else 1+s if j=='B' else 1+2*s
   z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
   if best is None or z<best[0]:best=(z,R,bs,s,y)
print(best,float(best[0]))
```

### probe2_results.txt

```text
(Fraction(5733, 100000), 4, (('O',), ('O', 'B', 'F', 'O', 'A', 'O')), Fraction(1, 20), Fraction(1, 20)) 0.05733
```

### finite2.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for D in range(14,102,4):
 a=(D-4)//2;b=D-a;d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);vals=[1,4,a,b];cnt=[D-4,1,1,1]
 def c(h,k):
  if not k:return F(D,2) if h==4 else F(D)
  if h==4:return F(2*D-k,4)
  if h==b:return F(D-4,2) if k in (a,4) else F(D-1,2)
  return F(D+(-k*pow(h,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,n):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else n)*(c(last,v) if last else 1)
   if last and n==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=f(tuple(cnt),0,0);u=(-pow(a,-1,D))%D;pure=F(D*(D-6),4)*D*(2*D-a)*(D+u)*(2*D-1)**(D-6)
 assert z>ref and pure>ref,(D,float(z/ref),float(pure/ref))
 rows.append({'D':D,'path':str(z),'pure':str(pure),'ref':ref,'ratios':[float(z/ref),float(pure/ref)]})
print(json.dumps(rows,indent=2))
```

### finite2_results.json

```json
[
  {
    "D": 14,
    "path": "21035351877104880",
    "pure": "63659617522817400",
    "ref": 14538501972618624,
    "ratios": [
      1.4468720310195802,
      4.378691672822414
    ]
  },
  {
    "D": 18,
    "path": "912845731943880615234375",
    "pure": "2190829756665313476562500",
    "ref": 571651468929412220162880,
    "ratios": [
      1.5968571438353099,
      3.832457145204744
    ]
  },
  {
    "D": 22,
    "path": "105109624109393721486753788212740",
    "pure": "361021688953309310667252642770640",
    "ref": 56727879781570530933736960118000,
    "ratios": [
      1.85287418662774,
      6.3640962846384435
    ]
  },
  {
    "D": 26,
    "path": "24932950545704696357154878993819262628050",
    "pure": "64806418175167573697438859222544894213140",
    "ref": 14144305464565971930423660278320312500000,
    "ratios": [
      1.7627553794116098,
      4.581802785405003
    ]
  },
  {
    "D": 30,
    "path": "11320434075721573109919333480219030451026846999600",
    "pure": "42580991204628739913453595580567251267475080875400",
    "ref": 6349242430339857243981449563600609026445952452800,
    "ratios": [
      1.7829582347693758,
      6.706468003356662
    ]
  },
  {
    "D": 34,
    "path": "8977923702349466205259158447376990870645371368705586674046",
    "pure": "24882537937920935197067470405861578353371154317691962681988",
    "ref": 4382583449643340907976532569609619990151412304851611947776,
    "ratios": [
      2.048545978760564,
      5.677595925742361
    ]
  },
  {
    "D": 38,
    "path": "11610549862366316271348933714113726978212071117013692855834960937500",
    "pure": "45871656458685593524150087008095511009742040187120437622070312500000",
    "ref": 6419927343351408602093953646521975921820117998775611005512405260320,
    "ratios": [
      1.8085173307125366,
      7.145198692348302
    ]
  },
  {
    "D": 42,
    "path": "23207136239537041451946282036944842241265587153769633750382302660558351586410",
    "pure": "66794644386573443940533259577963959810544572062440010891017101859922627142420",
    "ref": 12352868862096822825846116681138533120045974861248181511072474385179778856000,
    "ratios": [
      1.8786839315314947,
      5.4072171519220245
    ]
  },
  {
    "D": 46,
    "path": "68679461210046699797315766230970042644635084361595158994788925727425376403535530045640",
    "pure": "279843177766309687233838868373952561820677284040529528441453383934136235196495517947160",
    "ref": 32033329183235077345440429933657400506165333471395280033902963623404502868652343750000,
    "ratios": [
      2.1440001074253217,
      8.736000437718102
    ]
  },
  {
    "D": 50,
    "path": "290520242721931159790230243690382128282591737409270672513707297346918344047265859108174488153750",
    "pure": "857259942471066475117882468285243185096396693767352660336247244105719310554644794556440812402500",
    "ref": 158800898761324635448647992593167052537834687649595378971484034812504619717191614994051295704000,
    "ratios": [
      1.8294622070028628,
      5.398331805158832
    ]
  },
  {
    "D": 54,
    "path": "1705705948928592185037058169691120714809814623398019239730667567733409571397814437060999555920258132963636",
    "pure": "7098911994619730278440764118152202558685086074655920941087953526634184022624634243157416692181687777095920",
    "ref": 788698624005475219338934582039411999664499747186528664393837453641582245571130673201268910477192325972928,
    "ratios": [
      2.1626840684290976,
      9.000791656725966
    ]
  },
  {
    "D": 58,
    "path": "13557852244201026601874410935386705447065941494979289153481998732739645407880080263396394002484157681465148925781250",
    "pure": "40719262598441803596713143101023133098466915034181347692198360693430786421437703737069568887818604707717895507812500",
    "ref": 6161215679492227508078807253263244895041240600166807200098865029973151490115323021071274817129701875315015923983360,
    "ratios": [
      2.200515766608967,
      6.6089656192327375
    ]
  },
  {
    "D": 62,
    "path": "142806944728583326674594439517454153218968047289077517975194458875972827182625198971626579821916588555960421434958687024170080",
    "pure": "603597953334210800985588792752366908009679889660990631618358168395387040995414893635749544663441268212409006991958107482045480",
    "ref": 70736671195012364789152885165664854950141981890354419575681253006310043169037506294727385253503076284167736162597321283572480,
    "ratios": [
      2.0188530548021126,
      8.533027397771729
    ]
  },
  {
    "D": 66,
    "path": "1956679546055078335706271637102651942276086386284402444920990097035317329921014785830589939451204780099030683829978491853180268115322030",
    "pure": "5954651314341614986462926205220077781882134798172405033435441150832207490291886112703084688618635883943675129528391885595828442940121220",
    "ref": 1039098754636673177936994783943883064472620536669080097452756324639674660852489630931405617531027019140310585498809814453125000000000000,
    "ratios": [
      1.8830544616899696,
      5.730592292379075
    ]
  },
  {
    "D": 70,
    "path": "34311610135551645392630809495553937928969169632797953922220990805910013003260961606236554665294940229031817151318481280193702374972225503582817100",
    "pure": "146741234398017974460937466959457355476531342985650233593349224972848301003205643408051873767658826032739421937330537829050352111039229413193358400",
    "ref": 15332191681643999619211170614003701878841750603562317986976404429663280485687223710556017501884807092456590202457126138490463948525444785793300080,
    "ratios": [
      2.2378803270918,
      9.5707931028347
    ]
  },
  {
    "D": 74,
    "path": "759060294163451527890867634627856215561087616141999038654065571385218270364955177385701614448235474549372432966414939240420635568108021776241130099308432026",
    "pure": "2333740245737222825880328798356378422043558992806248990646771359860889419586965967214286726802233874623416641135916032676272314353826568026178503178134773908",
    "ref": 335198330588187809753609614412158347443017624168814861672974497764015965490308494088261604445657882892765016717177317874126320274898042073183522906448578464,
    "ratios": [
      2.2645109623054918,
      6.962266911180919
    ]
  },
  {
    "D": 78,
    "path": "20915839587963039234895857255659893621071600621300897413233952578360395982501342445846374473338330253780455755649511160178082025407064747923868708312511444091796875000",
    "pure": "90284148681051524412809074182166924209849778718010638263810431327235394199790944359975829643637605566374970112726286287463221824634018730648676864802837371826171875000",
    "ref": 10612365107272385263667187252524207738410376977866771820656018903408966219926236363086633588004421471188094882184646550406261037589832688797474572889614783756948495400,
    "ratios": [
      1.9708933283524088,
      8.507448412152922
    ]
  },
  {
    "D": 82,
    "path": "709688448502812919756403473480350844970943244754016921894556287835176178113717602068118504186789378312617952007098910211908649225116817361210657258645439819305696966588933751750",
    "pure": "2199816616150546310493243161863664022506218088410109871510355161162667407433380380051706966432464428579399702933097093760179495046367850577637352549959114894982956851527983698500",
    "ref": 313408857915496902302681387714357864612432698275411443528947712137625460549851245744435911762085024082700718749309526372910157406280866141998093113311669667389789558137586076800,
    "ratios": [
      2.264417327649888,
      7.018999497275452
    ]
  },
  {
    "D": 86,
    "path": "29347847315118306375012218373922430271289324338729605870680182748598925124348287649507075305631451138752187224910207440553781088023186812017658642409201505855932925344957516756733891205220",
    "pure": "127633292437352274017295968778988769554080027580165422238718766895713140870907766288756948329059699331124717054933928388149257901191074432289016599544905820490301750024362800989620751157520",
    "ref": 13833284092556056743334041160671015231542163704959788437442830261604258268207357451167174833346135330747039905695780157828629135907284971229638109724291439306398387998342514038085937500000,
    "ratios": [
      2.121538682987861,
      9.22653591030015
    ]
  },
  {
    "D": 90,
    "path": "1465367804093731959573600285771672001046225175984198569358311538746275272563924358911799633735306332887411881616195867263211330400108390106220316117581306875549649003757867863945926450942884462521650",
    "pure": "4572544350922363872104781782886937428096880667672699631667996939431914730900238810229445585308005223867587503579172674846318192991488299695860694846422301314644190532848131018543324658404606076686100",
    "ref": 730299283767033346040058071812197825457278942618224666166148373452043091929311333956448459036802692486785427506520813603935419617689070339482264278038029537674833707034463434550309767298151592248000,
    "ratios": [
      2.0065305233972905,
      6.261192435156506
    ]
  },
  {
    "D": 94,
    "path": "87597257244110839164018613101991398918909518611049366897057465246040801677517490119963397786064863685800189132672752252029009863780755251306469217873470061001060659846240904297074508360033316272672717016195216",
    "pure": "383318469030420042887802498386856846781574548930961171342871367316888144882259659809780266439485122344434300205961623966631934359821913257389858241050322400841455780602787371689081941027012038234270435508132040",
    "ref": 37669775810920745960438322634473911117889646329707142100028403319429159082551284324268491828302654040321651137694908603525801470556789529021578205575755607962310360486604376261769192285839905353807621119448800,
    "ratios": [
      2.3253989533623862,
      10.17575657881386
    ]
  },
  {
    "D": 98,
    "path": "6220679170095125766793545564178889230891804765363644709711752425726605898887975282982422932759405412031319629114539606299157965101218465820111713215290210665068076817310853946938961622770136727922363206744194030761718750",
    "pure": "19518912293374058186309240686567252832805509038530715519863700160194586716820738029057481822802074895551440483464949002562172696696268312901492937952539899975474610261805156823881196581638164389005396515130996704101562500",
    "ref": 2932231308016461413796326553412674570405786792309030874927053039876966678359043119440346514925306369108077291824835579779399756926515717072829808491769164883522964417738468206045884338824098094884963454223204081206077440,
    "ratios": [
      2.1214831016531126,
      6.656675494873503
    ]
  }
]
```

## Next falsifiable question

Can the two third-offset extra4 families H satisfying 3H≡4 be excluded by an additional positive-class rejection and congruence bound, or do they produce a smaller primitive cyclic lattice? Evidence required: a rigorous scope-preserving row replacement/cycle comparison or exact feasible undershoot. Next action: split the smaller-weak A=(D+4)/3 (D≡2 mod3) and larger-weak B=(2D+4)/3 (D≡1 mod3); identify which positive class forces rejection at A/B versus E, and test whether row congruence upgrades the low unary costs. The small complements a≤4 remain separate.
