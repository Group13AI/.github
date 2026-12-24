# Four new slack-five parametric families: universal weighted obstruction

**Resolved verification notice (December 24, 2026):** The earlier weak-leaf corner-code error is corrected in the [verified erratum](https://github.com/Group13AI/.github/blob/5bf850c75c16e02b254fc1e73bb3c5a78f650bd9/papers/slack-five-parametric-leaf-erratum.md). Both corrected research-lane and independent KIP corner enumerations reproduce the original exact minima 1/16, 1/24, 1/16, 1/10 and applicable pure-cycle minima 3/20, 3/40, 15/128. Some minimizing witnesses differ; the finite comparisons and theorem's limited scope are unchanged. Use the erratum source in place of the affected embedded corner routine.

**Reproduction note:** Run the embedded Python verifiers with assertions enabled (never `python -O`). The reported independent methods are the research lane's separate algorithmic replays; claims remain limited to the stated model.

**Group 13 research grid.** Scope D=d+5,s=D−3, top numerator profiles `(4,4,D−2)` odd D≥9, `(2,2,6,D−3)` coprime3 D≥8, `(2,8,D−4)` odd D≥11, `(10,D−5)` coprime5 D≥12, ordinary ones filling support; primitive integral balanced residual, augmented cyclic quotient, positive dual, nonnegative integer relation atom columns supported on at most two rows. No strict improvement in these declared broad ranges over prior sparse reference. Tiny D7,D9,D11 exceptions outside ranges remain separate. No private target data.

## Shared inverse and compensated weak cycles

B=D−a where a=2,3,4,5 respectively. Weak roles other specials. Weak pairs sum≤D throughout declared scope; only B may share strict witness with weak h>a. Signed inverse B class λ_B=−1/D, g_k=k·a^(-1) modD upper-safe: first g4=2,gO=(D+1)/2; second g6=2,g2=2·3^(-1),gO=3^(-1); third g8=2,g2=2·4^(-1),gO=4^(-1); fourth g10=2,gO=5^(-1), residues always positive and≤D−k in scope. Also a g_k≥k, and max (D−k)/g_k≤D−a. Shared strict h row with h weight M and B weight N gives N<hM/a≤g_h M, signed y positive. Negative other B row W≥D+Σg weights gives x≤aW/D+(D−a)(W−D)/D<W, strict B alternate not overlapping another weak/nonordinary row. Other sets disjoint so matching. B inverse row strong `D+Σg_kW_k`, O strong, weak h affine `[D+Σ(D−k)W]/h`, leaves D/gcd(D,h).

At most one subunit cycle slope, weak h receives B; it equals a/h=1/2 for h4,6,8,10 respectively. Next parent compensates with slope≥2, except:

- first other h4 parent at D9/11 has slope(D−4)/4≥5/4, then next parent B or O receives4 with slope≥2;
- second parent E2 at D8 slope1, then next parent receives2 with slope≥3 (other E:(D−2)/2=3, B g2=6, O6); for D≥10 immediate;
- third parent E2 at D11 slope3/2, then next parent receives2 with slope≥2 (B g2=6,O9); for D≥13 immediate.

All other slopes≥1, including weak-to-weak. Thus compensation product≥1, strict intercepts imply any cycle deletion slope times other cycle diagonal/weight ratios>1. Cut attached recipient retaining child accounting negative cancellation, pure strong row cut to leafD, branch retain weak edge if needed. Rank p-adic budget≤2 since D>weak lcm (4,6,8,10 respectively) and B/O units, choose prime exponent greater than all h exponents; each component vector divided by its min p exponent gives nonzero kernel and leaf rows vanish. Only bare weak cycles remain (length2 or3), lower unit signed affine factor monotone; remaining strong B/O component ≤1 leaf cuts to one path. These are arithmetic lower comparisons only.

## Exact universal and finite lower comparisons

Normalize s0=1/D,H(B)=1−a s0,H(O)=s0,H(h)=h s0. Ordinary2−H(child), weak (2−H(child))/h, B→k=1+(u_k+k s0)/a with u_k=−k(D mod a)^(-1) mod a. Leaf relaxation1/h for weak roles safely lower. Positive affine factors in every residue case, so endpoints s0=0,1/20 suffice. Exact compressed O-run scaled `2^(4−K−R) M` minima1/16,1/24,1/16,1/10 respectively. Pure applicable minima3/20,3/40,15/128. Possible R1,K2 positive-exponent replacement loses≤39/40, hence ratio to prior explicit R1 at least `(39/960)[1+10/(2D−11)]^(D−7)`, degree-three monotone binomial at D21 exceeds1.105. Exact finite count-state DP through D41 evaluates17,23,16,24 profiles (80 total), path and all ordered pure weak cycle subsets with one-path remainder, no miss. Closest ratios3.3058929,1.6805556,4.1416228,9.4387509. All exact products, rounded ratios only. This proves all declared broad ranges.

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

### `math-radio-five-slack-parametric/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,lab,ext in [(2,'BFF',{'F':4}),(3,'BEEF',{'E':2,'F':6}),(4,'BEF',{'E':2,'F':8}),(5,'BF',{'F':10})]:
 def c(i,j,s,t):
  H={'B':1-a*s,'O':s,**{k:v*s for k,v in ext.items()}}
  if j=='0':return F(1,ext[j] if j in ext else 1)
  if i=='O':return 2-H[j]
  if i!='B':return (2-H[j])/ext[i]
  k=1 if j=='O' else ext[j];u=(-k*pow(t,-1,a))%a
  return 1+(u+k*s)/a
 best=None;pure=None
 for t in range(1,a):
  if math.gcd(t,a)>1:continue
  for R,bs in motifs(lab):
   for s in (F(0),F(1,20)):
    z=math.prod(c(i,j,s,t) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R)
    if best is None or z<best[0]:best=(z,t,R,bs,s)
  for n in range(2,len(lab)):
   for cyc in set(itertools.permutations(lab[1:],n)):
    rem=list(lab)
    for k in cyc:rem.remove(k)
    rem=''.join(rem);s=F(1,20);C=math.prod(c(i,j,s,t) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
    z=min(math.prod(c(i,j,s,t) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R) for R,bs in motifs(rem,1) for s in (F(0),F(1,20)))*C
    if pure is None or z<pure[0]:pure=(z,t,cyc,rem)
 print(a,ext,best,float(best[0]),'pure',pure,float(pure[0]) if pure else None,flush=True)

```

### `math-radio-five-slack-parametric/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for a,ext,start in ((2,(4,4),9),(3,(2,2,6),8),(4,(2,8),11),(5,(10,),12)):
 rows=[]
 for D in range(start,42):
  if math.gcd(a,D)!=1:continue
  B=D-a;d=D-5;h=[B,*ext]+[1]*(D-4-len(ext));vals=sorted(set(h));cnt=tuple(h.count(i) for i in vals)
  ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in ext:return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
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
  for n in range(2,len(ext)+1):
   for cyc in set(itertools.permutations(ext,n)):
    rem=list(cnt)
    for i in cyc:rem[vals.index(i)]-=1
    C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure) if pure else z
  rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
 bad=[r for r in rows if r[0]<=1];out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows),'bad':bad});print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-parametric/probe_log.txt`

```text
2 {'F': 4} (Fraction(1, 16), 1, 4, (('O', 'F', 'O'), ('O', 'B', 'F', 'O')), Fraction(0, 1)) 0.0625 pure (Fraction(3, 20), 1, ('F', 'F'), 'B') 0.15
3 {'E': 2, 'F': 6} (Fraction(1, 24), 1, 5, (('O',), ('O', 'E', 'O', 'E', 'O', 'B', 'F', 'O')), Fraction(0, 1)) 0.041666666666666664 pure (Fraction(3, 40), 1, ('E', 'E'), 'BF') 0.075
4 {'E': 2, 'F': 8} (Fraction(1, 16), 1, 3, (('O',), ('E', 'O', 'B', 'F', 'O')), Fraction(0, 1)) 0.0625 pure (Fraction(15, 128), 3, ('E', 'F'), 'B') 0.1171875
5 {'F': 10} (Fraction(1, 10), 1, 3, (('O', 'B', 'F', 'O'), ('O',)), Fraction(0, 1)) 0.1 pure None None

```

### `math-radio-five-slack-parametric/finite_log.txt`

```text
{'a': 2, 'ext': (4, 4), 'profiles': 17, 'min': (3.305892857142857, 9, '1166319/8', 44100, 3.305892857142857, 6.010714285714286), 'bad': []}
{'a': 3, 'ext': (2, 2, 6), 'profiles': 23, 'min': (1.6805555555555556, 8, '9680/3', 1920, 1.6805555555555556, 2.688888888888889), 'bad': []}
{'a': 4, 'ext': (2, 8), 'profiles': 16, 'min': (4.141622839969948, 11, '196101675', 47348994, 4.141622839969948, 7.454921111945906), 'bad': []}
{'a': 5, 'ext': (10,), 'profiles': 24, 'min': (9.438750860730833, 12, '81521041392/5', 1727369280, 9.438750860730833, None), 'bad': []}
[
  {
    "a": 2,
    "ext": [
      4,
      4
    ],
    "profiles": 17,
    "min": [
      3.305892857142857,
      9,
      "1166319/8",
      44100,
      3.305892857142857,
      6.010714285714286
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      6
    ],
    "profiles": 23,
    "min": [
      1.6805555555555556,
      8,
      "9680/3",
      1920,
      1.6805555555555556,
      2.688888888888889
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      8
    ],
    "profiles": 16,
    "min": [
      4.141622839969948,
      11,
      "196101675",
      47348994,
      4.141622839969948,
      7.454921111945906
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      10
    ],
    "profiles": 24,
    "min": [
      9.438750860730833,
      12,
      "81521041392/5",
      1727369280,
      9.438750860730833,
      null
    ],
    "bad": []
  }
]

```
