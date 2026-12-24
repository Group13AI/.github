# Generic complementary slack-four profiles: exact universal weighted obstruction

**Group 13 research grid.** Scope D=d+4=s+2, s=D−2, top numerator profile complementary units a,b=D−a plus extras `{5}`, `{2,4}`, `{3,3}`, `{2,2,3}`, or `{2,2,2,2}` and ordinary ones. Both a,b strictly exceed largest extra, and each complement H inverse-class residue on every extra k satisfies `(-k H^(-1) modD)≤D−k`. Primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual, nonnegative integer relation columns supported on at most two rows. Every weighted functional graph in this scope exceeds prior minimum-denominator sparse reference. Small and exceptional inverse complements, noncomplementary and isolated new families remain open. No private target or live optimizer work.

## 1. Local row inequalities and a unified p-adic rank budget

All numerator pairs sum≤D, hence strict witnesses pairwise disjoint and match. For complement H, signed inverse class j=H^(-1) modD assigns λ_H=−1/D and other λ=g_k/D, g_k=−j k modD; upper-safe by scope, ordinary and complementary pair automatic. Parent-safe `g_k(D−H)≥k` (equal for complementary pair, trivial O, extras smaller than D−H). Thus strong row bound `B_H≥D+Σg_k W_k`, ordinary likewise. Weak extra m strict affine `[D+Σ(D−k)W]/m`; all slopes>1 because D−max(h)>max extra (except strong complement equality slopes). Leaf bound D/gcd(D,h).

Unified rank argument: the least common multiple L of extras is respectively5,4,3,6,2, each strictly smaller than D in this generic region. Thus some prime p|D has exponent v_p(D)>max v_p(h_i) (complements and O units). Every leaf diagonal D/gcd(D,h) divisible by p. Every connected component has nonzero right null vector modp: choose minimum exponent e of its h coordinates, divide A h≡0 modD on the component by p^e; because v_p(D)>e, the resulting vector h/p^e is nonzero modulo p and annihilated by the component. This works even when all component h are nonunits, including mixed h2/4. The raw deficiency is therefore at least sum max(1,leaf count) over components, and cyclic augmented quotient permits at most two. No separate parity case needed.

Weighted matched graph is functional (each column at most one offdiagonal). A cycle determinant factor is diagonal product +(-1)^(length−1) weight product. All ratios diagonal/weight>1 and affine slopes≥1; cut attached cycle at attached recipient retaining child, saving at least removed weight in its diagonal cost enough to pay negative cycle cancellation. Pure strong cycle cut there to leaf D. Branches split retaining one child. Thus one/two arithmetic paths, except pure weak cycles of length2…#extras. Such pure weak factor monotone increasing in each positive incoming weight by all slopes≥1 and other ratios>1, hence lower at unit weights `∏ (2D−child)/m +(-1)^(length−1)`. The remainder must be one component with at most one leaf and contains both strong complements, so cuts to one path. These are lower comparisons, not feasible modified graphs.

## 2. Exact universal corner costs

Normalize s0=1/D, H(O)=s0,H(A)=x=a/D,H(B)=1−x,H(extra m)=m s0; y=−a^(-1) modD divided byD. Ordinary cost2−H(child), extra m cost(2−H(child))/m, leaves1/gcd(D,h). Complement costs A/B→O=1+y,2−y; A↔B=1+s0; A/B→extra m=1+m y−t_m,2−m y+t_m where t_m=floor(m y) on chosen branch. Relax x∈[s0,1/2], y∈[s0,1−s0], split at each j/m. All factors positive affine on each branch; log concavity reduces minima to corners then s0∈{0,1/20}. Compress O runs in one/two paths, K special count and R ordinary runs, normalize scaled product `2^(4−K−R) M`. Exact integer common denominator corner enumeration for every leaf divisor gives:

|Extras|motifs|signatures|exact minimum|
|---|---:|---:|---:|
|5|654|233|2528253/25600000|
|2+4|6,816|1,804|2408702751/40960000000|
|3+3|3,408|789|2142634221/40960000000|
|2+2+3|41,940|6,763|2445903826821/65536000000000|
|2×4|49,740|2,260|2792098376579421/104857600000000000|

Each family minimum identical across admissible divisor cases. Overall min>.0266275. Pure weak cycle normalized lower uses s0=1/20 (each weak-to-weak factor decreasing in s0), subtract `(1/20)^length` if even or ignore positive term if odd. Exact single-path remainder corner min with original K scale times these factors gives respective pure minima17/160,17/180,13357/192000,1629/32000 where applicable; all >.0509. Thus common normalized lower is the last path constant.

Restoring O factors (s=D−2) yields ratio to prior explicit R1=`D(D−4)(D−3)^2(2D−9)^(D−6)` at least `2792098376579421/104857600000000000 · [1+8/(2D−9)]^(D−6)`. Exponent 4−K−R≤0; denominator prefactor ≤1, safely dropped. At D51 monotone degree-eight binomial lower times this constant exceeds1.0829. This proves all D≥51.

## 3. Exact finite comparison

Enumerate all generic unit complementary pairs satisfying inverse scope through D51; exact transition signatures, denominator-scaled products and restoration of ordinary Q factors; include R0 signatures if ordinary count zero (notably D8 all-four-two extras). Evaluate all one/two-path and all ordered pure weak cycle subsets with one-path remainder. Counts respectively197,254,285,285,328 (1,349 total), zero undershoots. Exact closest ratios respectively6.6485858,3.5190898,2.7021920,2.1617536,1.4142857. D8,a3 four-two zero-O minimum exactly55440 vs39200. All actual comparisons rational/integer, rounded receipts for readability only. Combined with universal large bound closes the declared generic scope for all five partitions, not exceptional regions.

## Appendix: exact complete source and receipts

### `math-radio-three-slack-generic/probe.py`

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

### `math-radio-four-slack-generic/probe.py`

```python
import sys,itertools,json
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext,gs in [('ABF',{'F':5},[(1,),(5,)]),('ABEF',{'E':2,'F':4},list(itertools.product((1,2),(1,2,4)))),('ABFF',{'F':3},[(1,),(3,)]),('ABEEF',{'E':2,'F':3},list(itertools.product((1,2),(1,3)))),('ABEEEE',{'E':2},[(1,),(2,)])]:
 for g in gs:
  z=run(sp,ext,dict(zip(ext,g)),4-len(sp));out.append(z);print(z,flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-generic/pure.py`

```python
import sys,math,itertools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF',{'F':5}),('ABEF',{'E':2,'F':4}),('ABFF',{'F':3}),('ABEEF',{'E':2,'F':3}),('ABEEEE',{'E':2})]:
 weak=sp[2:]
 for n in range(2,len(weak)+1):
  for cyc in sorted(set(itertools.permutations(weak,n))):
   rem=list(sp)
   for ch in cyc:rem.remove(ch)
   rem=''.join(rem);s=F(1,20);C=math.prod((2-ext[j]*s)/ext[i] for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   for gs in itertools.product(*[[g for g in range(1,k+1) if k%g==0] for k in ext.values()]):
    m=run(rem,ext,dict(zip(ext,gs)),4-len(sp),1);v=F(m['minimum'])*C;out.append((str(v),sp,cyc,gs,m['minimum'],str(C)))
 print(sp,'min',min((F(r[0]),r[1:]) for r in out if r[1]==sp) if len(weak)>1 else None,flush=True)
print('all minima',min((F(r[0]),r[1:]) for r in out));print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-generic/finite.py`

```python
import math,itertools,json
from fractions import Fraction as F
import sys;sys.path.insert(0,"math-radio-three-slack-generic");from probe import motifs

def signature(labels,blocks):
 S={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))) for R,bs in motifs(labels,blocks)}
 for q in set(itertools.permutations(labels)):
  for cut in (range(1,len(q)+1) if blocks==2 else (len(q),)):
   bs=[q[:cut],q[cut:]];S.add((0,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))))
 return S
cache={}
def path(D,labels,extras,g,O,ha,hb,blocks):
 key=(labels,blocks);S=cache.get(key)
 if S is None:S=cache[key]=signature(labels,blocks)
 Rmax=max(r for r,_ in S);Q=2*D-1;H={'O':1,'A':ha,'B':hb,**extras};scale=math.prod(extras[k] for k in labels if k in extras);C={}
 for i in H:
  for j in (*H,'0'):
   if j=='0':z=F(D,g.get(i,1))
   elif i in extras:z=F(2*D-H[j],extras[i])
   else:z=F(D+(-H[j]*pow(H[i],-1,D))%D)
   if i in extras:z*=extras[i]
   C[i,j]=int(z);assert z.denominator==1
 Qp=[Q**k for k in range(Rmax+1)];best=min(math.prod(C[e] for e in sig)*Qp[Rmax-r] for r,sig in S if r<=O and (r>0 or O==0))
 return F(best*Q**(O-Rmax),scale) if O>=Rmax else F(best,scale*Q**(Rmax-O))
out=[]
for label,extras in (('ABF',{'F':5}),('ABEF',{'E':2,'F':4}),('ABFF',{'F':3}),('ABEEF',{'E':2,'F':3}),('ABEEEE',{'E':2})):
 rows=[];bad=[]
 for D in range(2*(max(extras.values())+1),52):
  d=D-4;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  for a in range(max(extras.values())+1,D//2+1):
   if math.gcd(a,D)>1:continue
   b=D-a
   if any((-k*pow(h,-1,D))%D>D-k for h in (a,b) for k in extras.values()):continue
   O=D-2-len(label);
   if O<0:continue
   g={k:math.gcd(v,D) for k,v in extras.items()};z=path(D,label,extras,g,O,a,b,2);pure=[]
   weak=label[2:]
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(label)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);P=math.prod(F(2*D-extras[cyc[(i+1)%n]],extras[k]) for i,k in enumerate(cyc))+(-1)**(n-1)
     pure.append(P*path(D,rem,extras,g,O,a,b,1))
   val=min([z,*pure]);rows.append((float(val/ref),D,a,str(val),ref))
   if val<ref:bad.append(rows[-1])
 out.append({'label':label,'profiles':len(rows),'minimum':min(rows),'undershoots':bad});print(label,len(rows),min(rows),len(bad),flush=True)
open('math-radio-four-slack-generic/finite_results.json','w').write(json.dumps(out,indent=2))

```

### `math-radio-four-slack-generic/probe_log.txt`

```text
{'sp': 'ABF', 'g': {'F': 1}, 'power': 1, 'blocks': 2, 'motifs': 654, 'signatures': 233, 'corners': 9320, 'minimum': '2528253/25600000', 'float': 0.0987598828125, 'witness': "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABF', 'g': {'F': 5}, 'power': 1, 'blocks': 2, 'motifs': 654, 'signatures': 233, 'corners': 9320, 'minimum': '2528253/25600000', 'float': 0.0987598828125, 'witness': "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 1, 'F': 1}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 1, 'F': 2}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 1, 'F': 4}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 1}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 2}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 4}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABFF', 'g': {'F': 1}, 'power': 0, 'blocks': 2, 'motifs': 3408, 'signatures': 789, 'corners': 18936, 'minimum': '2142634221/40960000000', 'float': 0.052310405786132816, 'witness': "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABFF', 'g': {'F': 3}, 'power': 0, 'blocks': 2, 'motifs': 3408, 'signatures': 789, 'corners': 18936, 'minimum': '2142634221/40960000000', 'float': 0.052310405786132816, 'witness': "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 1, 'F': 1}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 1, 'F': 3}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 1}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 3}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEEE', 'g': {'E': 1}, 'power': -2, 'blocks': 2, 'motifs': 49740, 'signatures': 2260, 'corners': 36160, 'minimum': '2792098376579421/104857600000000000', 'float': 0.0266275251062338, 'witness': "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEEE', 'g': {'E': 2}, 'power': -2, 'blocks': 2, 'motifs': 49740, 'signatures': 2260, 'corners': 36160, 'minimum': '2792098376579421/104857600000000000', 'float': 0.0266275251062338, 'witness': "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
[
  {
    "sp": "ABF",
    "g": {
      "F": 1
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 9320,
    "minimum": "2528253/25600000",
    "float": 0.0987598828125,
    "witness": "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABF",
    "g": {
      "F": 5
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 9320,
    "minimum": "2528253/25600000",
    "float": 0.0987598828125,
    "witness": "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 2
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 4
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 2
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 4
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABFF",
    "g": {
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 3408,
    "signatures": 789,
    "corners": 18936,
    "minimum": "2142634221/40960000000",
    "float": 0.052310405786132816,
    "witness": "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABFF",
    "g": {
      "F": 3
    },
    "power": 0,
    "blocks": 2,
    "motifs": 3408,
    "signatures": 789,
    "corners": 18936,
    "minimum": "2142634221/40960000000",
    "float": 0.052310405786132816,
    "witness": "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 1,
      "F": 1
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 1,
      "F": 3
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 1
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEEE",
    "g": {
      "E": 1
    },
    "power": -2,
    "blocks": 2,
    "motifs": 49740,
    "signatures": 2260,
    "corners": 36160,
    "minimum": "2792098376579421/104857600000000000",
    "float": 0.0266275251062338,
    "witness": "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEEE",
    "g": {
      "E": 2
    },
    "power": -2,
    "blocks": 2,
    "motifs": 49740,
    "signatures": 2260,
    "corners": 36160,
    "minimum": "2792098376579421/104857600000000000",
    "float": 0.0266275251062338,
    "witness": "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  }
]

```

### `math-radio-four-slack-generic/pure_log.txt`

```text
ABF min None
ABEF min (Fraction(17, 160), ('ABEF', ('E', 'F'), (1, 1), '1/4', '17/40'))
ABFF min (Fraction(17, 180), ('ABFF', ('F', 'F'), (1,), '1/4', '17/45'))
ABEEF min (Fraction(13357, 192000), ('ABEEF', ('E', 'E', 'F'), (1, 1), '1/8', '13357/24000'))
ABEEEE min (Fraction(1629, 32000), ('ABEEEE', ('E', 'E', 'E', 'E'), (1,), '1/16', '1629/2000'))
all minima (Fraction(1629, 32000), ('ABEEEE', ('E', 'E', 'E', 'E'), (1,), '1/16', '1629/2000'))
[
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      1,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      1,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      1,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      2,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      2,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      2,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      1,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      1,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      1,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      2,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      2,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      2,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/180",
    "ABFF",
    [
      "F",
      "F"
    ],
    [
      1
    ],
    "1/4",
    "17/45"
  ],
  [
    "17/180",
    "ABFF",
    [
      "F",
      "F"
    ],
    [
      3
    ],
    "1/4",
    "17/45"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      1,
      1
    ],
    "1/12",
    "9/10"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      1,
      3
    ],
    "1/12",
    "9/10"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      2,
      1
    ],
    "1/12",
    "9/10"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      2,
      3
    ],
    "1/12",
    "9/10"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      1,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      1,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      2,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      2,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      1,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      1,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      2,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      2,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      1,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      1,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      2,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      2,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      1,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      1,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      2,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      2,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      1,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      1,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      2,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      2,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "45765352269/819200000000",
    "ABEEEE",
    [
      "E",
      "E"
    ],
    [
      1
    ],
    "5085039141/81920000000",
    "9/10"
  ],
  [
    "45765352269/819200000000",
    "ABEEEE",
    [
      "E",
      "E"
    ],
    [
      2
    ],
    "5085039141/81920000000",
    "9/10"
  ],
  [
    "6859/128000",
    "ABEEEE",
    [
      "E",
      "E",
      "E"
    ],
    [
      1
    ],
    "1/16",
    "6859/8000"
  ],
  [
    "6859/128000",
    "ABEEEE",
    [
      "E",
      "E",
      "E"
    ],
    [
      2
    ],
    "1/16",
    "6859/8000"
  ],
  [
    "1629/32000",
    "ABEEEE",
    [
      "E",
      "E",
      "E",
      "E"
    ],
    [
      1
    ],
    "1/16",
    "1629/2000"
  ],
  [
    "1629/32000",
    "ABEEEE",
    [
      "E",
      "E",
      "E",
      "E"
    ],
    [
      2
    ],
    "1/16",
    "1629/2000"
  ]
]

```

### `math-radio-four-slack-generic/finite_results.json`

```text
[
  {
    "label": "ABF",
    "profiles": 197,
    "minimum": [
      6.6485857609536865,
      28,
      9,
      "17065988165442784796614411815490722656250000",
      2566859897584415917292214989963252799780000
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "profiles": 254,
    "minimum": [
      3.5190897891581567,
      12,
      5,
      "311698099440",
      88573500000
    ],
    "undershoots": []
  },
  {
    "label": "ABFF",
    "profiles": 285,
    "minimum": [
      2.7021919879062737,
      9,
      4,
      "2895750",
      1071630
    ],
    "undershoots": []
  },
  {
    "label": "ABEEF",
    "profiles": 285,
    "minimum": [
      2.1617535903250187,
      9,
      4,
      "2316600",
      1071630
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEE",
    "profiles": 328,
    "minimum": [
      1.4142857142857144,
      8,
      3,
      "55440",
      39200
    ],
    "undershoots": []
  }
]
```

### `math-radio-four-slack-generic/finite_log.txt`

```text
ABF 197 (6.6485857609536865, 28, 9, '17065988165442784796614411815490722656250000', 2566859897584415917292214989963252799780000) 0
ABEF 254 (3.5190897891581567, 12, 5, '311698099440', 88573500000) 0
ABFF 285 (2.7021919879062737, 9, 4, '2895750', 1071630) 0
ABEEF 285 (2.1617535903250187, 9, 4, '2316600', 1071630) 0
ABEEEE 328 (1.4142857142857144, 8, 3, '55440', 39200) 0

```
