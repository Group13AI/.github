# All seven generic slack-five top partitions: exact universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+5,s=D−3, top complementary units a,b plus one of seven extra lists {6},{2,5},{3,4},{2,2,4},{2,3,3},{2,2,2,3},{2,2,2,2,2}. Both complements exceed every extra and their direct inverse-class residues satisfy `(-k H^(-1) modD)≤D−k` on all extras. Primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation columns supported on at most two rows. Every weighted rooted/cyclic graph in these generic regions exceeds preceding sparse reference. Small/near and noncomplementary/isolated profiles remain separate. No wider support/private target statement.

## Strong rows, weak rows, rank budget

All h pairs sum≤D; strict matching automatic. Complement H inverse class λ_H=−1/D, g_k=−kH^(-1) modD upper-safe by scope and parent-safe because D−H exceeds every extra and g_k≥1, complementary residue1 exact. Ordinary and both complements strong `D+Σg_k W_k`, weak extras m strict `[D+Σ(D−k)W]/m`, slopes≥1. Leaf D/gcd(D,h). Functional graph after matching, weighted cycles cut at attached recipient retaining a child or bare strong row, paid by original affine deletion slope≥1 and complementary ratios >1. Branches split yielding paths. Pure weak-only cycles factor monotone in incoming weights, lower at unit weights `∏ c(i,k)+(-1)^(length−1)`; remaining strong component cuts to one path.

Unified p-adic rank budget choose p|D with v_p(D)>max v_p(h), possible when D does not divide lcm extras. All leaf diagonals then zero modp; each component divided by minimum numerator exponent gives nonzero modp right kernel. Cyclic augmented quotient => sum max(1,leaf count)≤2. In generic ranges only exception D12, extras3+4 (lcm12), a5,b7. For p2, h4 unique and all other roles odd; at most one component/leaf deficiency unit unaccounted (if h4 leaf or singleton), so total≤3. This case allows up to three paths; pure weak 3/4 cycle consumes one unit so remainder ≤2 paths. Exact separate DP and direct permutation/separator replay agree three-path min5644641600 vs1727369280, pure min10875342816, both strictly larger. Thus exceptional rank case safely closed without applying incorrect two-path constraint.

## Exact generic normalized corners

Normalize s0=1/D, x=a/D,y=(−a^(-1) modD)/D. H(O)=s0,H(A)=x,H(B)=1−x,H(extra m)=m s0. O→k=2−H(k), weak m→k=(2−H(k))/m; leaves1/gcd(D,h). Strong A/B→O=1+y,2−y; A↔B=1+s0; A/B→extra m=1+m y−t_m,2−m y+t_m with t_m=floor(m y). Split y branches at j/m, all factors positive affine, log concavity corners in x,y then endpoints s0=0,1/20. Compress O runs and scale `2^(4−K−R) M`, K special count, R ordinary runs. Exact integer common-denominator corner comparison uses maximum possible leaf divisor m simultaneously (valid monotone relaxation). Minima:

|Extras|motifs|signatures|exact minimum|
|---|---:|---:|---:|
|6|654|233|2046681/25600000|
|2+5|6,816|1,804|1873435473/40960000000|
|3+4|6,816|1,804|1563543891/40960000000|
|2+2+4|41,940|6,763|1784848738491/65536000000000|
|2+3+3|41,940|6,763|1587691957761/65536000000000|
|2+2+2+3|198,960|13,752|1812414735674361/104857600000000000|
|five2|160,986|3,012|2068944897045350961/167772160000000000000|

Pure weak cycles normalized lower at s0=1/20 using decreasing weak unary factors and subtraction `(1/20)^length` for even sign, dropping positive odd term; exact one-path remainder corner minima times cycle lower respectively33/400,11/160,3249/64000,26011/576000,12689/384000,2476099/102400000, all >.024. Overall path min .01233187256. Restore ordinary run factors with s=D−3. Ratio to reference parameter1 `R1=D(D−5)(D−4)^2(2D−11)^(D−7)` at least `(2068944897045350961/167772160000000000000)[1+10/(2D−11)]^(D−7)`. At D41 degree-eight monotone binomial lower exceeds1.067, hence all larger excluded. Finite exact transition signatures, weak scaling, O-run restoration (including R0 for zero O) and all pure weak cycles through D41:104,106,138,148,171,171,203 profiles respectively, 1,041 total; zero misses. These do not include separate D12 rank case above. Closest generic ratios12.5539222,6.8424917,4.6300213,3.4785551,2.1887755,2.0198613,1.6688756. Exact rational comparisons; displayed ratios only rounded. Thus every declared generic region excluded.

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

### `math-radio-five-slack-generic/probe.py`

```python
import sys,itertools,json
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF',{'F':6}),('ABEF',{'E':2,'F':5}),('ABEF',{'E':3,'F':4}),('ABEEF',{'E':2,'F':4}),('ABEFF',{'E':2,'F':3}),('ABEEEF',{'E':2,'F':3}),('ABEEEEE',{'E':2})]:
 # Largest divisor relaxation simultaneously is sufficient; factor monotone in divisor.
 g=ext.copy();z=run(sp,ext,g,4-len(sp));z['extra']=ext;out.append(z);print(z,flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-generic/pure.py`

```python
import sys,math,itertools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF',{'F':6}),('ABEF',{'E':2,'F':5}),('ABEF',{'E':3,'F':4}),('ABEEF',{'E':2,'F':4}),('ABEFF',{'E':2,'F':3}),('ABEEEF',{'E':2,'F':3}),('ABEEEEE',{'E':2})]:
 weak=sp[2:];rows=[]
 for n in range(2,len(weak)+1):
  for cyc in sorted(set(itertools.permutations(weak,n))):
   rem=list(sp)
   for ch in cyc:rem.remove(ch)
   rem=''.join(rem);s=F(1,20);C=math.prod((2-ext[j]*s)/ext[i] for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   m=run(rem,ext,ext.copy(),4-len(sp),1);v=F(m['minimum'])*C;rows.append((str(v),cyc,m['minimum'],str(C)))
 out.append({'sp':sp,'ext':ext,'minimum':str(min(F(x[0]) for x in rows)) if rows else None,'rows':rows});print(sp,ext,out[-1]['minimum'],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-generic/finite.py`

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
for label,extras in (('ABF',{'F':6}),('ABEF',{'E':2,'F':5}),('ABEF',{'E':3,'F':4}),('ABEEF',{'E':2,'F':4}),('ABEFF',{'E':2,'F':3}),('ABEEEF',{'E':2,'F':3}),('ABEEEEE',{'E':2})):
 rows=[];bad=[]
 for D in range(max(7,2*(max(extras.values())+1)),42):
  d=D-5;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  for a in range(max(extras.values())+1,D//2+1):
   if D==12 and extras=={"E":3,"F":4}:continue
   if math.gcd(a,D)>1:continue
   b=D-a
   if any((-k*pow(h,-1,D))%D>D-k for h in (a,b) for k in extras.values()):continue
   O=D-3-len(label);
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
 out.append({'label':label,'extras':extras,'profiles':len(rows),'minimum':min(rows),'undershoots':bad});print(label,len(rows),min(rows),len(bad),flush=True)
open('math-radio-five-slack-generic/finite_results.json','w').write(json.dumps(out,indent=2))

```

### `math-radio-five-slack-generic/D12.py`

```python
import itertools,math,functools,json
from fractions import Fraction as F
D=12;d=7;h=[5,7,3,4]+[1]*5;vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals);ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def c(i,k):return F(D,math.gcd(i,D)) if k is None else F(2*D-k,i) if i in (3,4) else F(D+(-k*pow(i,-1,D))%D)
@functools.lru_cache(None)
def dp(rem,last,n,blocks):
 if not any(rem):return c(last,None)
 z=[]
 for i,v in enumerate(vals):
  if rem[i]:
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,1 if not last else n,blocks)*(c(last,v) if last else 1))
   if last and n<blocks:z.append(c(last,None)*dp(q,v,n+1,blocks))
 return min(z)
z=dp(cnt,0,0,3);q=list(cnt);q[vals.index(3)]-=1;q[vals.index(4)]-=1;p=(c(3,4)*c(4,3)-1)*dp(tuple(q),0,0,2)
# Direct role permutation and up-to-three separators independently.
v=min(math.prod(c(k,None if i==len(seq)-1 or i+1 in cut else seq[i+1]) for i,k in enumerate(seq)) for seq in set(itertools.permutations(h)) for n in (0,1,2) for cut in itertools.combinations(range(1,len(seq)),n));assert v==z
assert z>ref and p>ref
print(json.dumps({'D':D,'path3':str(z),'pure2':str(p),'ref':ref,'ratios':[float(z/ref),float(p/ref)]},indent=2))

```

### `math-radio-five-slack-generic/probe_log.txt`

```text
{'sp': 'ABF', 'g': {'F': 6}, 'power': 1, 'blocks': 2, 'motifs': 654, 'signatures': 233, 'corners': 11184, 'minimum': '2046681/25600000', 'float': 0.0799484765625, 'witness': "(Fraction(2046681, 25600000), 4, (('O', 'B', 'A', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'F': 6}}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 5}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 86592, 'minimum': '1873435473/40960000000', 'float': 0.045738170727539065, 'witness': "(Fraction(1873435473, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 5}}
{'sp': 'ABEF', 'g': {'E': 3, 'F': 4}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 86592, 'minimum': '1563543891/40960000000', 'float': 0.038172458276367185, 'witness': "(Fraction(1563543891, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 3, 'F': 4}}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 4}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '1784848738491/65536000000000', 'float': 0.027234630409103393, 'witness': "(Fraction(1784848738491, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 4}}
{'sp': 'ABEFF', 'g': {'E': 2, 'F': 3}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '1587691957761/65536000000000', 'float': 0.024226256679702757, 'witness': "(Fraction(1587691957761, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O'), ('O', 'E', 'O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 3}}
{'sp': 'ABEEEF', 'g': {'E': 2, 'F': 3}, 'power': -2, 'blocks': 2, 'motifs': 198960, 'signatures': 13752, 'corners': 440064, 'minimum': '1812414735674361/104857600000000000', 'float': 0.017284533840888607, 'witness': "(Fraction(1812414735674361, 104857600000000000), 7, (('O', 'E', 'O', 'F', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 3}}
{'sp': 'ABEEEEE', 'g': {'E': 2}, 'power': -3, 'blocks': 2, 'motifs': 160986, 'signatures': 3012, 'corners': 48192, 'minimum': '2068944897045350961/167772160000000000000', 'float': 0.012331872564824528, 'witness': "(Fraction(2068944897045350961, 167772160000000000000), 8, (('O', 'E', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2}}
[
  {
    "sp": "ABF",
    "g": {
      "F": 6
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 11184,
    "minimum": "2046681/25600000",
    "float": 0.0799484765625,
    "witness": "(Fraction(2046681, 25600000), 4, (('O', 'B', 'A', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "F": 6
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 5
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 86592,
    "minimum": "1873435473/40960000000",
    "float": 0.045738170727539065,
    "witness": "(Fraction(1873435473, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 5
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 3,
      "F": 4
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 86592,
    "minimum": "1563543891/40960000000",
    "float": 0.038172458276367185,
    "witness": "(Fraction(1563543891, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 3,
      "F": 4
    }
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 4
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "1784848738491/65536000000000",
    "float": 0.027234630409103393,
    "witness": "(Fraction(1784848738491, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 4
    }
  },
  {
    "sp": "ABEFF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "1587691957761/65536000000000",
    "float": 0.024226256679702757,
    "witness": "(Fraction(1587691957761, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O'), ('O', 'E', 'O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -2,
    "blocks": 2,
    "motifs": 198960,
    "signatures": 13752,
    "corners": 440064,
    "minimum": "1812414735674361/104857600000000000",
    "float": 0.017284533840888607,
    "witness": "(Fraction(1812414735674361, 104857600000000000), 7, (('O', 'E', 'O', 'F', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEEE",
    "g": {
      "E": 2
    },
    "power": -3,
    "blocks": 2,
    "motifs": 160986,
    "signatures": 3012,
    "corners": 48192,
    "minimum": "2068944897045350961/167772160000000000000",
    "float": 0.012331872564824528,
    "witness": "(Fraction(2068944897045350961, 167772160000000000000), 8, (('O', 'E', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2
    }
  }
]

```

### `math-radio-five-slack-generic/pure_log.txt`

```text
ABF {'F': 6} None
ABEF {'E': 2, 'F': 5} 33/400
ABEF {'E': 3, 'F': 4} 11/160
ABEEF {'E': 2, 'F': 4} 3249/64000
ABEFF {'E': 2, 'F': 3} 26011/576000
ABEEEF {'E': 2, 'F': 3} 12689/384000
ABEEEEE {'E': 2} 2476099/102400000
[
  {
    "sp": "ABF",
    "ext": {
      "F": 6
    },
    "minimum": null,
    "rows": []
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 2,
      "F": 5
    },
    "minimum": "33/400",
    "rows": [
      [
        "33/400",
        [
          "E",
          "F"
        ],
        "1/4",
        "33/100"
      ],
      [
        "33/400",
        [
          "F",
          "E"
        ],
        "1/4",
        "33/100"
      ]
    ]
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 3,
      "F": 4
    },
    "minimum": "11/160",
    "rows": [
      [
        "11/160",
        [
          "E",
          "F"
        ],
        "1/4",
        "11/40"
      ],
      [
        "11/160",
        [
          "F",
          "E"
        ],
        "1/4",
        "11/40"
      ]
    ]
  },
  {
    "sp": "ABEEF",
    "ext": {
      "E": 2,
      "F": 4
    },
    "minimum": "3249/64000",
    "rows": [
      [
        "9/160",
        [
          "E",
          "E"
        ],
        "1/16",
        "9/10"
      ],
      [
        "17/320",
        [
          "E",
          "F"
        ],
        "1/8",
        "17/40"
      ],
      [
        "17/320",
        [
          "F",
          "E"
        ],
        "1/8",
        "17/40"
      ],
      [
        "3249/64000",
        [
          "E",
          "E",
          "F"
        ],
        "1/8",
        "3249/8000"
      ],
      [
        "3249/64000",
        [
          "E",
          "F",
          "E"
        ],
        "1/8",
        "3249/8000"
      ],
      [
        "3249/64000",
        [
          "F",
          "E",
          "E"
        ],
        "1/8",
        "3249/8000"
      ]
    ]
  },
  {
    "sp": "ABEFF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "minimum": "26011/576000",
    "rows": [
      [
        "7/144",
        [
          "E",
          "F"
        ],
        "1/12",
        "7/12"
      ],
      [
        "7/144",
        [
          "F",
          "E"
        ],
        "1/12",
        "7/12"
      ],
      [
        "17/360",
        [
          "F",
          "F"
        ],
        "1/8",
        "17/45"
      ],
      [
        "26011/576000",
        [
          "E",
          "F",
          "F"
        ],
        "1/8",
        "26011/72000"
      ],
      [
        "26011/576000",
        [
          "F",
          "E",
          "F"
        ],
        "1/8",
        "26011/72000"
      ],
      [
        "26011/576000",
        [
          "F",
          "F",
          "E"
        ],
        "1/8",
        "26011/72000"
      ]
    ]
  },
  {
    "sp": "ABEEEF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "minimum": "12689/384000",
    "rows": [
      [
        "29707333929/819200000000",
        [
          "E",
          "E"
        ],
        "3300814881/81920000000",
        "9/10"
      ],
      [
        "11865091329/327680000000",
        [
          "E",
          "F"
        ],
        "5085039141/81920000000",
        "7/12"
      ],
      [
        "11865091329/327680000000",
        [
          "F",
          "E"
        ],
        "5085039141/81920000000",
        "7/12"
      ],
      [
        "6859/192000",
        [
          "E",
          "E",
          "E"
        ],
        "1/24",
        "6859/8000"
      ],
      [
        "13357/384000",
        [
          "E",
          "E",
          "F"
        ],
        "1/16",
        "13357/24000"
      ],
      [
        "13357/384000",
        [
          "E",
          "F",
          "E"
        ],
        "1/16",
        "13357/24000"
      ],
      [
        "13357/384000",
        [
          "F",
          "E",
          "E"
        ],
        "1/16",
        "13357/24000"
      ],
      [
        "12689/384000",
        [
          "E",
          "E",
          "E",
          "F"
        ],
        "1/16",
        "12689/24000"
      ],
      [
        "12689/384000",
        [
          "E",
          "E",
          "F",
          "E"
        ],
        "1/16",
        "12689/24000"
      ],
      [
        "12689/384000",
        [
          "E",
          "F",
          "E",
          "E"
        ],
        "1/16",
        "12689/24000"
      ],
      [
        "12689/384000",
        [
          "F",
          "E",
          "E",
          "E"
        ],
        "1/16",
        "12689/24000"
      ]
    ]
  },
  {
    "sp": "ABEEEEE",
    "ext": {
      "E": 2
    },
    "minimum": "2476099/102400000",
    "rows": [
      [
        "33912126031329/1310720000000000",
        [
          "E",
          "E"
        ],
        "3768014003481/131072000000000",
        "9/10"
      ],
      [
        "34878283468119/1310720000000000",
        [
          "E",
          "E",
          "E"
        ],
        "5085039141/163840000000",
        "6859/8000"
      ],
      [
        "1629/64000",
        [
          "E",
          "E",
          "E",
          "E"
        ],
        "1/32",
        "1629/2000"
      ],
      [
        "2476099/102400000",
        [
          "E",
          "E",
          "E",
          "E",
          "E"
        ],
        "1/32",
        "2476099/3200000"
      ]
    ]
  }
]

```

### `math-radio-five-slack-generic/finite_results.json`

```json
[
  {
    "label": "ABF",
    "extras": {
      "F": 6
    },
    "profiles": 104,
    "minimum": [
      12.553922215496037,
      19,
      9,
      "108875582673535143630080",
      8672634799277605877070
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "extras": {
      "E": 2,
      "F": 5
    },
    "profiles": 106,
    "minimum": [
      6.8424917213276935,
      17,
      8,
      "9772586267348884320",
      1428220400601762924
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "extras": {
      "E": 3,
      "F": 4
    },
    "profiles": 138,
    "minimum": [
      4.630021253535199,
      13,
      6,
      "444271953125",
      95954625000
    ],
    "undershoots": []
  },
  {
    "label": "ABEEF",
    "extras": {
      "E": 2,
      "F": 4
    },
    "profiles": 148,
    "minimum": [
      3.4785550983081848,
      13,
      6,
      "333783450000",
      95954625000
    ],
    "undershoots": []
  },
  {
    "label": "ABEFF",
    "extras": {
      "E": 2,
      "F": 3
    },
    "profiles": 171,
    "minimum": [
      2.188775510204082,
      9,
      4,
      "96525",
      44100
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEF",
    "extras": {
      "E": 2,
      "F": 3
    },
    "profiles": 171,
    "minimum": [
      2.0198612878660103,
      11,
      5,
      "95638400",
      47348994
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEEE",
    "extras": {
      "E": 2
    },
    "profiles": 203,
    "minimum": [
      1.6688755884773663,
      13,
      3,
      "160136331264",
      95954625000
    ],
    "undershoots": []
  }
]
```

### `math-radio-five-slack-generic/finite_log.txt`

```text
ABF 104 (12.553922215496037, 19, 9, '108875582673535143630080', 8672634799277605877070) 0
ABEF 106 (6.8424917213276935, 17, 8, '9772586267348884320', 1428220400601762924) 0
ABEF 138 (4.630021253535199, 13, 6, '444271953125', 95954625000) 0
ABEEF 148 (3.4785550983081848, 13, 6, '333783450000', 95954625000) 0
ABEFF 171 (2.188775510204082, 9, 4, '96525', 44100) 0
ABEEEF 171 (2.0198612878660103, 11, 5, '95638400', 47348994) 0
ABEEEEE 203 (1.6688755884773663, 13, 3, '160136331264', 95954625000) 0

```

### `math-radio-five-slack-generic/D12_log.json`

```json
{
  "D": 12,
  "path3": "5644641600",
  "pure2": "10875342816",
  "ref": 1727369280,
  "ratios": [
    3.2677677352233565,
    6.295899169863667
  ]
}

```
