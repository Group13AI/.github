# Small-complement four-two slack-four profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+4,s=D−2, top numerator profile `{2,2,2,2,a,D−a,1^(D−8)}` interpreted with implicit ordinary1 for a1. Smaller complementary unit a1 at D≥7 or a2 at odd D≥9 (minimum fitting support). Primitive balanced integral residual, augmented cyclic quotient, positive dual, integer nonnegative relation atom columns with at most two nonzero rows. No strict improvement over prior minimum-denominator sparse reference. Together with generic theorem closes four-two partition (D6 support4 separate earlier exact certificate). No private target data.

For a1 roles B=D−1, four E2,O. Signed inverse B class j=D−1, λ_B=−1/D,g_E=2,g_O=1 all upper-safe, strict E/B overlap row makes signed y nonnegative (strict E gives B weight N<2M). Negative elsewhere B weight W≥D+Σg_kW_k gives x≤W/D+(D−1)(W−D)/D<W, alternative strict B not overlapping E/O. All E/O sets disjoint, hence matching. a2 five E2,B=D−2, no overlaps. Signed inverse B j=(D−1)/2 assigns g_E=1,g_O=(D+1)/2, upper-safe. In both cases parent-safe a g≥k, hence B strong `D+Σg_kW_k`, ordinary strong, E weak strict `[D+Σ(D−k)W]/2`. Leaf D/gcd(D,h). Only a1 E receiving B child slope1/2; its next parent receives E slope≥2 (E:(D−2)/2≥2 at D≥7, B2, O D−2), so all cycle products and deletion compensations exceed1. At most one such weak edge per cycle. Choose p|D with v_p(D)>max v_p(h) by D>lcm(2), every leaf zero modp and each component nonzero right kernel after dividing numerator vector by minimal p exponent. Rank budget max(1,leaf count) sum≤2. Cut attached cycles paid by deleted slope and compensating ratios, bare strong at strong row leafD, branches retaining weak edge if required. Pure all-E cycle length2…4 or2…5 monotone lower unit factor `(D−1)^l+(-1)^(l−1)`. Remaining strong B component has≤1 leaf and cuts to single path. No feasible modified graph asserted.

Normalized s0=1/D, H(B)=1−a s0,H(E)=2s0,H(O)=s0. Ordinary2−H(child), weak (2−H(child))/2, strong B→E=1+2s0 or1+s0, B→O=1+s0 or(3+s0)/2. Leaf1/gcd(D,h). Exact endpoint log-concavity compression `2^(4−K−R) M` gives path minima132957065551401/2621440000000000 and2716122910550049/104857600000000000 respectively (> .0507 and .0259029); all pure comparisons>.0509. Ratio to explicit prior R1 is at least the latter constant times `[1+8/(2D−9)]^(D−6)`; at D51 degree-eight monotone binomial lower exceeds1.05. Exact finite count-state DP up to D100 (94 a1,46 a2) including no-ordinary path cases, pure weak cycles and all path orders gives min ratios1.62 at D8 (63504>39200) and1.251706873 at D11 (1981980000>1583421840), no misses. Thus both small complements universally excluded.

## Appendix: complete exact source and receipts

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

### `math-radio-four-slack-four2-small/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'BEEEE'),(2,'BEEEEE')):
 def c(i,j,s,g):
  H={'B':1-a*s,'E':2*s,'O':s}
  if j=='0':return F(1,g if i=='E' else 1)
  if i=='E':return (2-H[j])/2
  if i=='O':return 2-H[j]
  return (1+s if a==1 else (3+s)/2) if j=='O' else (1+2*s if a==1 else 1+s)
 best=None
 for R,bs in motifs(label):
  for s in (F(0),F(1,20)):
   for g in ((1,2) if a==1 else (1,)):
    z=math.prod(c(i,j,s,g) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R)
    if best is None or z<best[0]:best=(z,R,bs,s,g)
 print(a,'paths',best,float(best[0]),flush=True)
 for k in range(2,len(label)):
  s=F(1,20);cyc=(1-s)**k-(s**k if k%2==0 else 0)
  m=min(math.prod(c(i,j,s,g) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R) for R,bs in motifs(label[:-k],1) for s in (F(0),F(1,20)) for g in ((1,2) if a==1 else (1,)))
  print(a,'pure',k,m,cyc,m*cyc,float(m*cyc),flush=True)

```

### `math-radio-four-slack-four2-small/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,2,2,2)),(2,(2,2,2,2,2))):
 rows=[];bad=[]
 for D in range(7 if a==1 else 9,101):
  if math.gcd(a,D)!=1:continue
  d=D-4;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-3-len(label));vals=(1,2,B);cnt=tuple(h.count(i) for i in vals)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in (2,3):return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
  # recursion depth ~D; count state small, Fraction exact.
  @functools.lru_cache(None)
  def dp(rem,last,n,blocks):
   if not any(rem):return c(last,None)
   best=None
   for i,v in enumerate(vals):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
    if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
    best=z if best is None else min(z,best)
   return best
  z=dp(cnt,None,0,2);pure=[]
  for k in range(2,len(label)+1):
   for cyc in set(itertools.permutations(label,k)):
    rem=list(cnt)
    for i in cyc:rem[vals.index(i)]-=1
    C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)
    pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure);r=(float(v/ref),D,str(v),ref);rows.append(r)
  if v<=ref:bad.append((D,float(z/ref),float(min(pure)/ref)))
 res.append({'a':a,'cases':len(rows),'min':min(rows),'bad':bad});print(res[-1],flush=True)
print(json.dumps(res,indent=2))

```

### `math-radio-four-slack-four2-small/probe_log.txt`

```text
1 paths (Fraction(132957065551401, 2621440000000000), 7, (('O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), 1) 0.050719095440445325
1 pure 2 242144721/2048000000 9/10 2179302489/20480000000 0.10641125434570313
1 pure 3 1/8 6859/8000 6859/64000 0.107171875
1 pure 4 1/8 1629/2000 1629/16000 0.1018125
2 paths (Fraction(2716122910550049, 104857600000000000), 7, (('O', 'E', 'O'), ('O', 'B', 'E', 'O', 'E', 'O', 'E', 'O', 'E', 'O')), Fraction(1, 20), 1) 0.02590296659994172
2 pure 2 4946670729/81920000000 9/10 44520036561/819200000000 0.054345747755126954
2 pure 3 1/16 6859/8000 6859/128000 0.0535859375
2 pure 4 1/16 1629/2000 1629/32000 0.05090625
2 pure 5 3/32 2476099/3200000 7428297/102400000 0.072541962890625

```

### `math-radio-four-slack-four2-small/finite_log.txt`

```text
{'a': 1, 'cases': 94, 'min': (1.62, 8, '63504', 39200), 'bad': []}
{'a': 2, 'cases': 46, 'min': (1.2517068730086482, 11, '1981980000', 1583421840), 'bad': []}
[
  {
    "a": 1,
    "cases": 94,
    "min": [
      1.62,
      8,
      "63504",
      39200
    ],
    "bad": []
  },
  {
    "a": 2,
    "cases": 46,
    "min": [
      1.2517068730086482,
      11,
      "1981980000",
      1583421840
    ],
    "bad": []
  }
]

```
