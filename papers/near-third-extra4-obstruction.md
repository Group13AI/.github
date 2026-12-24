# Third-offset extra-four slack-three profiles: exact functional-graph obstruction

**Group 13 mathematical research grid.** Scope odd D≥11, D coprime3, d=D−3,s=D−1, complementary-extra4 profile `{4,H,K,1^(D−4)}` where 3H=mD+4 with m=1 for D≡2 mod3 or m=2 for D≡1 mod3, K=D−H, both H,K≥5 and units. This covers inverse-class exceptional near cases 3H≡4 in the generic extra4 proof. (For even D such H is even when it is integral, hence not a unit.) Primitive residual, exact augmented cyclic quotient, positive integer shared weights and ≤2 nonzero rows per relation column. We prove all weighted rooted/cyclic graphs in this scope exceed the preceding minimum-denominator sparse reference. Small a≤4 and other profiles remain open. No live or archived data.

## 1. Strong partner and positive class of weak complement

No witness pair can overlap (both complements≥5), so matching automatic. Partner K's inverse class is admissible, with `α_K(H)=1, α_K(4)=3`, ordinary residue unit-positive; parent condition as in generic proof. Thus K and ordinary rows strong `D+ΣW α`. Extra E4 strict lower `[D+ΣW(D−h_child)]/4`, slopes≥1. H is the exceptional complement whose direct inverse class has g_E=D−3>f_E numerator D−4.

Use class j=(D−1)/2 (j≡1−2 H^(-1) modD since 3H≡4). Its fractional differences in numerator units are δ_H=2,δ_K=−2,δ_E=6−D,δ_O=−(D−3)/2. Only H can reject this class: ordinary rows never reject, strong K negative own coefficient offsets a positive H-child via slope1; E negative coefficient offsets any H child because `(D−6)(D−H)/4≥2` for D≥11,K≥5. Therefore primitive forces H's integral positive row difference, giving

`2 B_H≥D+2W_K+(D−6)W_E+(D−3)W_O/2`.

All slopes≥1. Retaining K child, if no other children, row congruence and positive bound give B_H−W_K a positive multiple of D, hence ≥D. If other children, subtract their weights from the bound to get

`B_H−W_K−W_E−W_O ≥D/2+(D−8)W_E/2+(D−7)W_O/4 ≥(3D−7)/4`

because there is at least one removed entry and D≥11. Thus safe retained K unary cost `(3D−3)/4` (W_K≥1), paying all deleted incoming weights. If retaining O or E, direct positive-class affine bound gives costs `(3D−3)/4` or D−3, paying deleted weights. Leaf D (unit). Other roles have their strong/strict unary costs.

## 2. Cycle cuts and pure weak E/H pair

All rows diagonal>incoming weight, defect budget≤2 by prime factors of D (all h units) and cyclic augmented quotient. Cut attached cycles retaining child with stated row lower and pay negative signed determinant term via diagonal reduction at least deleted weight. Cut pure cycle at strong K/O leaf D if present. Retain pure E/H two-cycle for separate comparison.

Let X be E diagonal,Y H diagonal,u incoming H weight at E,v incoming E weight at H. Since 4≡3H modD, row congruences give `3X+u=kD`,`Y+3v=lD`. Strict E `4X≥D+u(D−H)` implies `u≤(4k−3)/(3−m)`; positive class H bound `2Y≥D+(D−6)v` implies v≤2l−1. Exact determinant is `XY−uv=D(kl D−3kv−l u)/3`. For m1, u≤2k−2 by integrality, so determinant≥`D[(D−8)kl+3k+2l]/3 ≥D(D−3)/3`; for m2, u≤4k−3, lower is `D[(D−10)kl+3k+3l]/3≥D(D−4)/3`. The stated D ranges ensure positive coefficients. Thus use weaker common bound `D(D−4)/3`.

Other component has ≤1 leaf, only strong K/O, cuts to one path. Its minimum is `D(2D−K)(D+u_K)Q^(D−6)` with K interior, u_K=−K^(-1) modD. For large D this is at least `(4/3)D³ Q^(D−6)` because H≥D/3. Combined pure-cycle lower, relative to explicit parameter1 prior reference, is at least `[4D²(D−4)/(9(D−3)(D−2)^2)·D/(2D−1)]` times the common power `[1+6/(2D−7)]^(D−5)` (equivalently `4D³(D−4)/(9(D−3)(D−2)^2(2D−1))` prefactor). Even the simpler lower `(2/9)(D−4)/(D−3)` times power suffices D≥31. Small pure cases checked exactly below.

## 3. Compressed path comparison and finite remainder

All other graphs reduce to one/two paths. Let s0=1/D, normalized H=(m+4s0)/3, K=1−H, E=4s0, O=s0. Strong K costs K→H=1+s0,K→E=1+3s0,K→O=1+y, y relaxed [s0,1−s0]. Weak H costs to K/O `(3−3s0)/4`, to E `1−3s0`; E strict `(2−successor)/4`; ordinary standard, leaves1. All positive affine in s0,y. The 654 compressed motifs over H,K,E evaluate exactly at s0∈{0,1/20}, y endpoints: min `2^(1−R)M=2941029/32000000` for m1, `11530701/128000000` for m2, both >9/100. The common determinant ratio to prior explicit parameter1 is thus >`(9/100)[1+6/(2D−7)]^(D−5)`. At D31 the degree-four binomial lower is >100/9; this proves all larger cases. Exact rational path DP and pure-cycle formula at ten small admissible profiles D11…41 all exceed the true previous reference, min path ratio1.8781155556 at D11 and pure ratio4.30686067 at D17. Thus both third-offset regions excluded all D≥11 in stated scope.

Together with generic and half-offset extra4 results, all complementary-extra4 profiles with both complementary numerators ≥5 are now excluded. Smaller a≤4 remain unconstrained by these arguments.

## Appendix: exact third-offset path and pure-cycle verifier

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

### probe3.py

```python
import sys,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for m in (1,2):
 best=None
 for R,bs in motifs('ABF'):
  for s in (F(0),F(1,20)):
   for y in (s,1-s):
    H={'O':s,'A':(m+4*s)/3,'B':(3-m-4*s)/3,'F':4*s} # A weak (m=1 small,m=2 large), B strong
    def c(i,j):
     if j=='0':return F(1)
     if i=='O':return 2-H[j]
     if i=='F':return (2-H[j])/4
     if i=='A':return (3-3*s)/4 if j in ('O','B') else 1-3*s
     return 1+y if j=='O' else 1+s if j=='A' else 1+3*s
    z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
    if best is None or z<best[0]:best=(z,R,bs,s,y)
 print(m,best,float(best[0]))
```

### probe3_results.txt

```text
1 (Fraction(2941029, 32000000), 5, (('O', 'A', 'O', 'B', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20)) 0.09190715625
2 (Fraction(11530701, 128000000), 5, (('O', 'A', 'O', 'B', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20)) 0.0900836015625
```

### finite3.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for D in range(11,42,2):
 if D%3==0:continue
 m=1 if D%3==2 else 2;w=(m*D+4)//3;a=D-w
 if min(w,a)<5:continue
 d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);vals=[1,4,a,w];cnt=[D-4,1,1,1]
 def c(h,k):
  if not k:return F(D)
  if h==4:return F(2*D-k,4)
  if h==w:return F(3*D-3,4) if k in (1,a) else F(D-3)
  return F(D+(-k*pow(h,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,n):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else n)*(c(last,v) if last else 1)
   if last and n==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(best,z)
  return best
 z=f(tuple(cnt),0,0);u=(-pow(a,-1,D))%D;pure=F(D*(D-4),3)*D*(2*D-a)*(D+u)*(2*D-1)**(D-6)
 assert z>ref and pure>ref,(D,float(z/ref),float(pure/ref))
 rows.append({'D':D,'m':m,'path':str(z),'pure':str(pure),'ref':ref,'ratios':[float(z/ref),float(pure/ref)]})
print(json.dumps(rows,indent=2))
```

### finite3_results.json

```json
[
  {
    "D": 11,
    "m": 1,
    "path": "152488662480",
    "pure": "368984911680",
    "ref": 81192375000,
    "ratios": [
      1.8781155555555555,
      4.544575912208505
    ]
  },
  {
    "D": 17,
    "m": 1,
    "path": "17209311583706633587680",
    "pure": "33420058174284610658544",
    "ref": 7759725873037857890010,
    "ratios": [
      2.2177731359689585,
      4.3068606702212
    ]
  },
  {
    "D": 19,
    "m": 2,
    "path": "139749264311609910419149446",
    "pure": "493278828574650020503058370",
    "ref": 50349761826813196064004912,
    "ratios": [
      2.775569520910584,
      9.797043931833654
    ]
  },
  {
    "D": 23,
    "m": 1,
    "path": "18993495389519468982052001953125000",
    "pure": "55928682322569141323071289062500000",
    "ref": 8190628378412699755551665433043260,
    "ratios": [
      2.31893018606227,
      6.828375032857713
    ]
  },
  {
    "D": 25,
    "m": 2,
    "path": "287341554457352050201974973630284360000",
    "pure": "782207564911680581105376317104662980000",
    "ref": 99616020435545595879477697638124573750,
    "ratios": [
      2.8844914020960135,
      7.852226594594703
    ]
  },
  {
    "D": 29,
    "m": 1,
    "path": "113112330800906285633942995294827626715400858560",
    "pure": "251766617759109418695104881244502981195943527000",
    "ref": 36776682289615320056622224400113318414371992738,
    "ratios": [
      3.075653478205291,
      6.845821919890829
    ]
  },
  {
    "D": 31,
    "m": 2,
    "path": "2745217335316847677081847934942647710539554210685450",
    "pure": "10835534305868263478364235084391274198659063972764335",
    "ref": 932284316581478728583092357713962793350219726562500,
    "ratios": [
      2.944613876358097,
      11.622564182566373
    ]
  },
  {
    "D": 35,
    "m": 1,
    "path": "2496263968616684496860094449436558978363782438312344467149100",
    "pure": "7991587999686358145905334508847430065182001083992214763984800",
    "ref": 896306117196762669345975552957559633918884848926955852365920,
    "ratios": [
      2.7850573824307494,
      8.916136849183186
    ]
  },
  {
    "D": 37,
    "m": 2,
    "path": "88722710825207929956314708996174409219122159020962259616372342880",
    "pure": "258370665837513308987752579646961294624914305834115481495486774123",
    "ref": 29749646324218609252250765291883835632993155768992637812096535850,
    "ratios": [
      2.982311448623189,
      8.684831510994426
    ]
  },
  {
    "D": 41,
    "m": 1,
    "path": "161003428741199664541172707258913899968767821957015553893908504072303542160",
    "pure": "378281597297505209117360461179830813006673487789373314956162775646676816288",
    "ref": 58684121049266701140333048794224882205305959814722882583737373352050781250,
    "ratios": [
      2.743560367991769,
      6.4460639528012855
    ]
  }
]
```

## Next falsifiable question

Can the four small complementary-extra4 cases a=1,2,3,4 be handled by tailored inverse witness matching and marked-class bounds, especially duplicate4 cycles? Evidence required: complete row inequalities and exact comparison, or verified sparse improvement. Next action: derive the inverse B class when a≤3 and classify sharing witnesses C4/B, then test duplicate4 pure cycle bound and ordinary-run normalized motifs. Extra2+3 and triple2 small/near cases remain separate.
