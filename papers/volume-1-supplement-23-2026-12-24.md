# Group 13 Mathematical Research Collection — Volume I Supplement XXIII

**December 24, 2026 · Group 13 collective research credit · Four additional working papers.**

Scoped exact obstructions for slack-five sparse weighted functional models. Small complements and tiny parametric cases remain open; no general matrix realization or Omega claim.

## Source manifest

1. [parametric-slack-five-functional-obstruction.md](https://github.com/Group13AI/.github/blob/dfa74ef4973aae8eacc475f8e3102c5b24ed120f/papers/parametric-slack-five-functional-obstruction.md) · Git blob `f0463572344598607bd9257426c9de2fdc47f92a`
2. [D10-isolated-functional-obstruction.md](https://github.com/Group13AI/.github/blob/c0a6e4f52a01fa6464f8389c57b65e09fea5d49e/papers/D10-isolated-functional-obstruction.md) · Git blob `ab801e48f40ebec11dec0b9e8bafbeec8673ec99`
3. [isolated-prime-slack-five-functional-obstruction.md](https://github.com/Group13AI/.github/blob/3ed3c0a94fe61fa9de5b98665d41a35be4dc1ee4/papers/isolated-prime-slack-five-functional-obstruction.md) · Git blob `b02bd796b87e50fd2bd19594b3ec04249986e4c4`
4. [near-slack-five-functional-obstruction.md](https://github.com/Group13AI/.github/blob/fd2666068bf52d227a5a25292cec0051bcebbfd3/papers/near-slack-five-functional-obstruction.md) · Git blob `d47f482674cf52dc904f5fe7d55a40f29c5adbea`

---

## Source parametric-slack-five-functional-obstruction.md

# Four new slack-five parametric families: universal weighted obstruction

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

---

## Source D10-isolated-functional-obstruction.md

# D10 isolated (7,8) slack-five profile: exact matched and unmatched obstruction

**Reproduction note:** Run the embedded Python verifiers with assertions enabled (never `python -O`). The reported independent methods are the research lane's separate algorithmic replays; claims remain limited to the stated model.

**Group 13 mathematical research grid.** Scope D=10=d+5,s=7, top h=(7,8,1,1,1,1,1), primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integer relation atom columns supported on at most two rows. Both strict-matched and unmatched branches excluded from strict improvement. No higher-support/private target claim.

Only C8,B7 can share strict row. Failure means unique common strict row r weights M(C),N(B),S(O). Signed j4 λ_C=−2,λ_B=2,λ_O=6 (numerator units), all upper-safe. Shared lower if N+3S≥M. Negative elsewhere C weight W, `2W≥10+2W_B+6W_O`, x≤2W/10+(3/2)(2W−10)/10<W, alternate strict witness. If shared lower fails, signed j2 λ_B=−4,λ_C=4,λ_O=8; upper differences B−7,C+2,O−1. Shared lower from M>N+3S, shared upper by strict B (`7N≥10+2M+9S`). Every other assigned ordinary strict row upper-safe because `U≥10+2W_C+3W_B` pays +2 C weight. If upper safe everywhere, negative B row W implies `4W≥10+4W_C+8W_O`, x≤3W/10+(9/8)(4W−10)/10<W, alternate strict B (shared y positive). Thus upper violation occurs at unique unused nonstrict row s; C coefficient positive, and `2B_C≥10+7W_B+W_O` by integrality of failure. Match C to s, B to r, others strict, yielding functional support matching with one nonstrict diagonal. Use marked affine C row above, B/O strict affine, leaves D/gcd(D,h).

All h units mod5, including h8 (leaf D/2=5), so rank budget sum max(1,leaves)≤2 independent of strict matching. Exact all 70 ordered even-cycle slope products≥1 verified; strict intercept pays deletion negative cycle via other slopes, odd sign positive. At attached cycle retain child and cut, pure strong O cut there to leaf D, split branches. Only bare weak B-C cycle remains, determinant monotone in weights because opposing slope product≥1. Exact path min30973800/7>1190700, pure B-C lower123804950/7>1190700. Unmatched branch excluded without asserting matching.

For strict-matched remainder complete canonical functional graph enumeration with exact local row strict/congruence, inverse safety bounds where valid, incomparable 2cycle orientation, odd/even determinant bounds, monotone row caps. Continuous positive-class rejection upper and exact minimum-per-mask/cycle-weight compression as earlier: only to prove absence of any positive gate, abort on survivor before full replay. Independent diagonal-first and weight-first congruence algorithms agree 2,353 canonical shapes,121 below coarse,71 continuous gate rejected,50 exact compressed processed, no positive-gate candidate. Both branches excluded. All comparisons exact.

## Appendix: complete source and receipts

### `math-radio-two-slack-tiny/common.py`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `math-radio-five-slack-isolated-D10/unmatched.py`

```python
import itertools,math,json
from fractions import Fraction as F
D=10;d=5;h='BCOOOOO';H={'B':7,'C':8,'O':1};ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def sl(i,k):return F({'B':7,'O':1}[k],2) if i=='C' else F(D-H[k],H[i])
def c(i,k):return F(D,math.gcd(D,H[i])) if not k else sl(i,k)+F(D,2 if i=='C' else H[i])
cyc=[]
for n in (2,4,6):
 for q in set(itertools.permutations(h,n)):
  z=math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]));assert z>=1;cyc.append((z,q))
z=min((math.prod(c(i,None if k==len(q)-1 or k+1==cut else q[k+1]) for k,i in enumerate(q)),q,cut) for q in set(itertools.permutations(h)) for cut in range(1,len(h)+1))
p=(c('B','C')*c('C','B')-1)*math.prod(c(i,k) for i,k in zip('OOOOO',('O','O','O','O',None)));assert z[0]>ref and p>ref
print(json.dumps({'even_cycles':len(cyc),'min_slope':str(min(cyc)[0]),'path':str(z[0]),'witness':z[1:],'pure':str(p),'ref':ref},indent=2))

```

### `math-radio-five-slack-isolated-D10/unmatched_log.json`

```json
{
  "even_cycles": 70,
  "min_slope": "1",
  "path": "30973800/7",
  "witness": [
    [
      "O",
      "B",
      "C",
      "O",
      "O",
      "O",
      "O"
    ],
    4
  ],
  "pure": "123804950/7",
  "ref": 1190700
}

```

### `math-radio-five-slack-isolated-D10/graph_gate.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((10,[7,8]),):
  out.append(run(D,sp));open('math-radio-five-slack-isolated-D10/graph_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-isolated-D10/graph_replay_gate.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  ranges=tighten(ranges,h,ks,limit)
  if ranges is None:return out
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if h in strong:lo=max(lo,D+sum(w*v for w,v in zip(W,sr(h,ks))))
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((10,[7,8]),):
  out.append(run(D,sp));open('math-radio-five-slack-isolated-D10/graph_replay_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-isolated-D10/graph_gate_results.json`

```json
[
  {
    "D": 10,
    "sp": [
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 121,
      "continuous_gate_rejected": 71,
      "shape_rows_processed": 50
    },
    "found": []
  }
]
```

### `math-radio-five-slack-isolated-D10/graph_replay_gate_results.json`

```json
[
  {
    "D": 10,
    "sp": [
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 121,
      "continuous_gate_rejected": 71,
      "shape_rows_processed": 50
    },
    "found": []
  }
]
```

---

## Source isolated-prime-slack-five-functional-obstruction.md

# Eighteen prime isolated slack-five profiles: exact weighted obstruction with marked row mixtures

**Reproduction note:** Run the embedded Python verifiers with assertions enabled (never `python -O`). The reported independent methods are the research lane's separate algorithmic replays; claims remain limited to the stated model.

**Group 13 mathematical research grid.** Scope all eighteen prime-denominator isolated top profiles in slack-five classification (D11,13,17,19,23,29), support s=D−3, d=D−5; primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. Every weighted rooted/cyclic graph in these eighteen profiles exceeds earlier sparse reference. D10 nonunit isolated separately closed. No arbitrary support/private target statement.

## 1. Automatic matching and baseline affine bounds

Exact finite role test: all overlap profiles have unique potentially shared pair H,K. For one orientation, signed inverse H class with λ_H=−1/D, other g/D=−h_i H^(-1) modD divided byD, all upper-safe, shared positivity `g_K(D−H)≥K`, and max f numerator/g≤H. Thus negative row outside unique common strict witness has H weight W≥D+Σg weights, x≤(D−H)W/D+H(W−D)/D<W, alternative strict witness. Every overlap orientation checked in independent row verifier; disjoint profiles immediate. For matched graph any h inverse class satisfying both upper and parent safety (other identical h copies included) yields strong row D+ΣgW, O likewise. Weak roles use original strict affine. All primes ⇒leaf/component rank defect budget≤2. Four possible weak subunit cycle edges as previous isolated family (h7 receiving larger complement at D11,13,17,23); exact row verifier checks all possible next parent slopes compensate, so deletion of any cycle edge at attached recipient paid. Bare cycle with strong row cut there, branches split; pure weak subset all slopes≥1 lower factor at unit weights signed product, remainder one path. Exact count-state DP and independent direct compressed role sequence replay compare every one/two path and pure weak cycle. Fifteen profiles pass. Three baseline weak-path relaxations genuinely undershoot (D11 row list2,2,3,5,7; D13 row list2,2,2,2,3,5,7 and2,2,3,3,5,7), so no claim from baseline alone.

## 2. Unique positive-class marked row strengthening in three residual profiles

For positive fractional class j, define upper difference numerator δ_k=(-j h_k modD)−(D−h_k). Positive class must reject in some row. If δ_i≤0 and every positive-child δ_k paid by `−δ_i * slope_i(k)≥δ_k`, that row cannot reject (strict/strong affine intercept positive). Exact checks using baseline rows prove unique rejecting **role type** for selected classes:

- D11: j2 and j10 force unique h7; j6 forces at least one h2 copy.
- D13 both: j11 forces unique h5, j7 forces at least one h2 copy. In second profile j5 also forces at least one h3 copy.

Each rejected class gives `δ_i B_i≥D+Σ(-δ_k)W_k` with δ_i>0. For marked duplicated role i (δ_i=1), combine original strict affine f=D/i, slopes g=(D−k)/i, with class bound interceptD, slopes −δ_k. Let θ=2/(g_i+1), mixture θ·strict+(1−θ)·class. This makes slope on another same-role child exactly1 (since class coefficient−1), and other slopes checked ≥1 or compensated. Mark one chosen rejecting copy of h2 (and separately one h3 when required). For D11 unique h7 combine 2/3 class j2 and 1/3 class j10 actual affine bounds; only potential subunit slope h7 receiving5 again compensated. For D13 unique h5 directly adopt j11 bound (all slopes≥1). Every affine mixture valid since both constraints hold on the chosen row, and other copies keep baseline. Leaves D by congruence. All slope/compensation assertions checked exactly. Thus same path/pure-cycle reduction works with marked copies distinguished, preserving actual strengthened affine costs rather than asserting feasibility of comparison.

Exact marked count-state DP gives path lower/reference:

- D11:317549375/6 >47348994 (1.11776178); pure96535010 (2.03879749).
- D13 first:153940580352>95954625000 (1.6043060); pure293983747200 (3.0637788).
- D13 second:131008800000>95954625000 (1.3653203); pure750571250000/3 (2.60738257).

Independent direct O-run compressed role-permutation replay matches all strengthened values, 1,728,720 marked path motifs and47,616 pure remainder motifs; baseline replay2,701,860 path and22,487 pure remainder motifs across18. Every comparison exact rational/integer. Thus all eighteen prime isolated profiles excluded, including correct handling of three weak relaxation failures. Together with separate D10 all nineteen isolated top families closed in specified model.

## Appendix: complete exact source and outputs

### `verify.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
rows=[]
for D,sp in ((11, [2, 2, 2, 2, 5, 7]), (11, [2, 2, 3, 5, 7]), (13, [2, 2, 2, 2, 3, 5, 7]), (13, [2, 2, 3, 3, 5, 7]), (13, [2, 2, 7, 9]), (13, [2, 3, 4, 5, 7]), (17, [2, 2, 3, 7, 11]), (17, [2, 2, 5, 7, 9]), (17, [2, 2, 7, 13]), (17, [2, 3, 8, 11]), (17, [4, 5, 6, 9]), (19, [2, 2, 2, 2, 3, 5, 13]), (19, [2, 2, 3, 3, 5, 13]), (19, [2, 2, 3, 4, 7, 10]), (19, [2, 3, 4, 5, 13]), (19, [3, 3, 4, 7, 10]), (23, [2, 2, 3, 7, 17]), (29, [2, 2, 3, 7, 23])):
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);h=sp+[1]*(D-3-len(sp));vals=sorted(set(h));strong={1};inv=[]
 for H in set(sp):
  other=h[:];other.remove(H);j=pow(H,-1,D);g={k:(-j*k)%D for k in set(other)};a=all(z<=D-k for k,z in g.items());b=all(z*(D-H)>=k for k,z in g.items());inv.append({'h':H,'g':g,'class':a,'parent':b})
  if a and b:strong.add(H)
 def c(H,k):return F(D) if not k else F(D+(-k*pow(H,-1,D))%D) if H in strong else F(2*D-k,H)
 def path(h,blocks):
  V=sorted(set(h));cnt=tuple(h.count(v) for v in V)
  @functools.lru_cache(None)
  def f(rem,last,b):
   if not any(rem):return c(last,0),()
   best=None
   for i,v in enumerate(V):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z,p=f(q,v,1 if not last else b);z*=c(last,v) if last else 1;ans=(z,(v,)+p)
    if last and b<blocks:
     z,p=f(q,v,b+1);ans=min(ans,(z*c(last,0),(0,v)+p))
    best=ans if best is None else min(best,ans)
   return best
  return f(cnt,0,0)
 z,p=path(h,2);pure=[];weak=[v for v in sp if v not in strong]
 for n in range(2,len(weak)+1):
  for seq in set(itertools.permutations(weak,n)):
   rem=h[:]
   for v in seq:rem.remove(v)
   P=math.prod(c(v,seq[(i+1)%n]) for i,v in enumerate(seq))+(-1)**(n-1)
   z2,p2=path(rem,1);pure.append([seq,str(P*z2),float(P*z2/ref),p2])
 print(D,sp,'strong',strong,'path',float(z/ref),'pure',min([x[2] for x in pure],default=None),flush=True)
 rows.append({'D':D,'sp':sp,'inverse':inv,'path':str(z),'path_ratio':float(z/ref),'pure':pure,'reference':ref,'sequence':p})
open('math-radio-five-slack-isolated/results.json','w').write(json.dumps(rows,indent=2))

```

### `replay.py`

```python
import math,itertools,json
from fractions import Fraction as F

def path(D,h,strong,blocks):
 sp=[k for k in h if k!=1];O=h.count(1);Q=2*D-1;vals=set(h);scale=math.prod(k for k in h if k not in strong);C={}
 for a in vals:
  for b in vals|{0}:
   z=F(D) if not b else F(D+(-b*pow(a,-1,D))%D) if a in strong else F(2*D-b,a)
   if a not in strong:z*=a
   assert z.denominator==1;C[a,b]=int(z)
 maxR=min(O,len(sp)+blocks);best=None;n=0
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;ls=[];ok=True
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in ((1,k) if bits[off+i] else (k,)))+((1,) if bits[off+len(z)] else ());off+=len(z)+1
     if w:ls.append(w)
    if not ls:continue
    r=sum(z.count(1) for z in ls)
    if not 1<=r<=maxR:continue
    x=math.prod(C[a,b] for z in ls for a,b in zip(z,(*z[1:],0)))*Q**(maxR-r);best=x if best is None else min(best,x);n+=1
 return F(best*Q**(O-maxR),scale),n
P=json.load(open('math-radio-five-slack-isolated/results.json'));out=[]
for z in P:
 D=z['D'];sp=z['sp'];h=sp+[1]*(D-3-len(sp));strong={1}|{r['h'] for r in z['inverse'] if r['class'] and r['parent']};v,n=path(D,h,strong,2);assert v==F(z['path']);pure_n=0
 for seq,p,_,__ in z['pure']:
  rem=h[:]
  for k in seq:rem.remove(k)
  x,c=path(D,rem,strong,1);pure_n+=c
  # pure weak unit cycle strict affine product
  Pcycle=math.prod(F(2*D-seq[(i+1)%len(seq)],k) for i,k in enumerate(seq))+(-1)**(len(seq)-1)
  assert x*Pcycle==F(p)
 out.append({'D':D,'sp':sp,'path_motifs':n,'pure_motifs':pure_n,'minimum':str(v)})
print(json.dumps(out,indent=2))

```

### `row_checks.py`

```python
import json,itertools
from fractions import Fraction as F
R=json.load(open('math-radio-five-slack-isolated/results.json'));S=[]
for r in R:
 D=r['D'];sp=r['sp'];vals=set(sp+[1]);strong={1}|{z['h'] for z in r['inverse'] if z['class'] and z['parent']};overlap=[(x,y) for x,y in itertools.combinations(sp,2) if x+y>D];w=[];cs=[]
 for pair in overlap:
  for h,k in (pair,pair[::-1]):
   g={v:(-v*pow(h,-1,D))%D for v in vals if v!=h};m=max(F(D-v,z) for v,z in g.items())
   if all(z<=D-v for v,z in g.items()) and g[k]*(D-h)>=k and m<=h:w.append((h,k,g,str(m)))
  assert w
 for h in sp:
  if h in strong:continue
  for k in vals:
   if h==k and sp.count(h)==1:continue
   q=F(D-k,h)
   if q>=1:continue
   P={v:F((-h*pow(v,-1,D))%D) if v in strong else F(D-h,v) for v in vals if v!=h or sp.count(h)>1};assert min(P.values())*q>=1;cs.append((h,k,str(q),{v:str(z) for v,z in P.items()}))
 S.append({'D':D,'sp':sp,'matching':w,'compensation':cs})
print(json.dumps(S,indent=2))

```

### `marked.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D,sp,marks in ((11,[2,2,3,5,7],{2:6}),(13,[2,2,2,2,3,5,7],{2:7}),(13,[2,2,3,3,5,7],{2:7,3:5})):
 d=D-5;h=sp+[1]*(D-3-len(sp));ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);strong={1}
 for i in set(sp):
  oth=h[:];oth.remove(i);g={k:(-k*pow(i,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-i)>=k for k,v in g.items()):strong.add(i)
 roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V)
 def affine(I):
  i,marked=I
  if i in strong:return F(D),{k:F((-k*pow(i,-1,D))%D) for k in set(h)}
  f=F(D,i);g={k:F(D-k,i) for k in set(h)}
  if D==11 and i==7:
   de2={k:(-2*k)%D-(D-k) for k in set(h)};de10={k:(-10*k)%D-(D-k) for k in set(h)}
   return F(2,3)*F(D,de2[i])+F(1,3)*F(D,de10[i]),{k:F(2,3)*F(-de2[k],de2[i])+F(1,3)*F(-de10[k],de10[i]) for k in set(h)}
  if D==13 and i==5:
   de={k:(-11*k)%D-(D-k) for k in set(h)};return F(D,de[i]),{k:F(-de[k],de[i]) for k in set(h)}
  if marked:
   j=marks[i];de={k:(-j*k)%D-(D-k) for k in set(h)};assert de[i]==1;theta=F(2)/(g[i]+1)
   return theta*f+(1-theta)*D,{k:theta*g[k]+(1-theta)*(-de[k]) for k in set(h)}
  return f,g
 A={v:affine(v) for v in V}
 def c(i,k):return F(D) if k is None else A[i][0]+A[i][1][k[0]]
 # Check all inferred marked unique-role classes against baseline affine slopes, then all remaining weak edges and compensation.
 for j,target in ((*[(j,i) for i,j in marks.items()],(2,7),(10,7)) if D==11 else (*[(j,i) for i,j in marks.items()],(11,5))):
  delta={k:(-j*k)%D-(D-k) for k in set(h)}
  for i in set(h):
   if i==target:continue
   assert delta[i]<=0
   for k in set(h):
    if delta[k]>0:
     s=F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
     assert -delta[i]*s>=delta[k],(D,j,i,k)
 low=[]
 for i in V:
  for k in V:
   if i==k and cnt[V.index(i)]<2:continue
   s=A[i][1][k[0]]
   if s<1:
    G=[A[p][1][i[0]] for p in V if p!=i or cnt[V.index(i)]>1];assert s*min(G)>=1,(D,i,k,s,G);low.append((i,k,str(s),str(min(G))))
 @functools.lru_cache(None)
 def dp(rem,last,n,blocks):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
   if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
   best=z if best is None else min(z,best)
  return best
 z=dp(cnt,None,0,2);weak=[v for v in roles if v[0] not in strong];pure=[]
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   rem=list(cnt)
   for i in cyc:rem[V.index(i)]-=1
   assert all(A[i][1][k[0]]>=1 for i,k in zip(cyc,cyc[1:]+cyc[:1]));C=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append((C*dp(tuple(rem),None,0,1),cyc))
 print(D,sp,z,ref,float(z/ref),'pure',min(pure)[0],float(min(pure)[0]/ref),flush=True)
 out.append({'D':D,'sp':sp,'marks':marks,'affine':{str(k):[str(v[0]),{str(i):str(x) for i,x in v[1].items()}] for k,v in A.items()},'compensation':low,'path':str(z),'pure':str(min(pure)[0]),'ref':ref,'ratios':[float(z/ref),float(min(pure)[0]/ref)]})
print(json.dumps(out,indent=2))

```

### `marked_replay.py`

```python
import ast,itertools,math,json
from fractions import Fraction as F
from functools import lru_cache
s=open('math-radio-five-slack-isolated/marked_log.txt').read();R=json.loads(s[s.index('[\n'):]);out=[]
for z in R:
 D=z['D'];sp=z['sp'];h=sp+[1]*(D-3-len(sp));roles=[(i,0) for i in h]
 for i in map(int,z['marks']):roles.remove((i,0));roles.append((i,1))
 A={ast.literal_eval(k):(F(v[0]),{int(i):F(x) for i,x in v[1].items()}) for k,v in z['affine'].items()}
 def c(i,k):return F(D) if k is None else A[i][0]+A[i][1][k[0]]
 @lru_cache(None)
 def path(hh,blocks):
  sp=[k for k in hh if k!=(1,0)];O=hh.count((1,0));best=None;n=0
  for q in set(itertools.permutations(sp)):
   for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
    chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
    for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
     off=0;ls=[]
     for z in chunks:
      w=tuple(v for i,k in enumerate(z) for v in (((1,0),k) if bits[off+i] else (k,)))+(((1,0),) if bits[off+len(z)] else ());off+=len(z)+1
      if w:ls.append(w)
     R=sum(z.count((1,0)) for z in ls)
     if not 1<=R<=O:continue
     v=math.prod(c(i,k) for ls0 in ls for i,k in zip(ls0,(*ls0[1:],None)))*(2*D-1)**(O-R);best=v if best is None else min(best,v);n+=1
  return best,n
 q,n=path(tuple(sorted(roles)),2);assert q==F(z['path']);weak=[v for v in roles if v[0] not in ({1,5} if D==11 else {1,3,7} if len(sp)==7 else {1,7})]
 p=[];total=0
 for ncyc in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,ncyc)):
   rem=roles[:]
   for v in cyc:rem.remove(v)
   x,m=path(tuple(sorted(rem)),1);total+=m;p.append((math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(ncyc-1))*x)
 assert min(p)==F(z['pure']);out.append({'D':D,'sp':sp,'path':str(q),'path_motifs':n,'pure':str(min(p)),'pure_motifs':total})
print(json.dumps(out,indent=2))

```

### `results.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 5,
          "2": 10,
          "5": 3,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "140390250",
    "path_ratio": 2.965010196415155,
    "pure": [
      [
        [
          2,
          2
        ],
        "252702450",
        5.337018353547279,
        [
          2,
          2,
          5,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "255510255",
        5.396318557475582,
        [
          2,
          5,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2
        ],
        "300269970",
        6.341633573038532,
        [
          5,
          1,
          7,
          1
        ]
      ]
    ],
    "reference": 47348994,
    "sequence": [
      2,
      2,
      2,
      5,
      1,
      0,
      2,
      7,
      1
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 5,
          "2": 10,
          "3": 4,
          "5": 3,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 7,
          "2": 3,
          "5": 2,
          "7": 5
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 2,
          "2": 4,
          "3": 6,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "5": 4
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "254039500/7",
    "path_ratio": 0.7664652208420129,
    "pure": [
      [
        [
          2,
          7
        ],
        "66050270",
        1.3949667019324634,
        [
          1,
          1,
          2,
          3,
          5,
          1
        ]
      ],
      [
        [
          3,
          7
        ],
        "64178400",
        1.355433232646928,
        [
          1,
          1,
          2,
          2,
          5,
          1
        ]
      ],
      [
        [
          7,
          3
        ],
        "64178400",
        1.355433232646928,
        [
          1,
          1,
          2,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          3
        ],
        "68189550",
        1.440147809687361,
        [
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          7,
          2
        ],
        "66050270",
        1.3949667019324634,
        [
          1,
          1,
          2,
          3,
          5,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "68590665",
        1.4486192673914045,
        [
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2
        ],
        "68189550",
        1.440147809687361,
        [
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          3
        ],
        "69392895",
        1.465562182799491,
        [
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          7,
          3,
          2
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "69606823",
        1.4700802935749806,
        [
          1,
          1,
          3,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          7
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          3
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          2
        ],
        "69392895",
        1.465562182799491,
        [
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          2
        ],
        "69392895",
        1.465562182799491,
        [
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "69606823",
        1.4700802935749806,
        [
          1,
          1,
          3,
          5,
          1
        ]
      ],
      [
        [
          3,
          7,
          2
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "69606823",
        1.4700802935749806,
        [
          1,
          1,
          3,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          7
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          3
        ],
        "69794010",
        1.4740336405035341,
        [
          1,
          1,
          2,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          7,
          3
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          7
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          3,
          7,
          2,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          7
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          3,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          2,
          3
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          2,
          3,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          7,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          7,
          2,
          3
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          7,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          3,
          2,
          2
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          7
        ],
        "69232449",
        1.4621735997178735,
        [
          1,
          1,
          5,
          1
        ]
      ]
    ],
    "reference": 47348994,
    "sequence": [
      1,
      0,
      1,
      2,
      2,
      3,
      7,
      5,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "2": 12,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "5": 7,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "416545099776/5",
    "path_ratio": 0.8682126573388202,
    "pure": [
      [
        [
          5,
          2
        ],
        "179220038400",
        1.8677582075903063,
        [
          1,
          1,
          2,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5
        ],
        "179220038400",
        1.8677582075903063,
        [
          1,
          1,
          2,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "159097086720",
        1.6580450053345526,
        [
          1,
          1,
          2,
          2,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2
        ],
        "183150302400",
        1.9087178174058832,
        [
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5
        ],
        "183150302400",
        1.9087178174058832,
        [
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2
        ],
        "183150302400",
        1.9087178174058832,
        [
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "160302367680",
        1.6706059523446628,
        [
          1,
          1,
          2,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          2
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2
        ],
        "160201927600",
        1.669559206760487,
        [
          1,
          1,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          2
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          5
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          2
        ],
        "182822780400",
        1.9053045165879186,
        [
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          2,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          2,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          2,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2,
          5
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          5,
          2
        ],
        "182850073900",
        1.905588958322749,
        [
          1,
          1,
          7,
          3,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      2,
      2,
      2,
      2,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "2": 12,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "5": 7,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "54355808000",
    "path_ratio": 0.5664740808481092,
    "pure": [
      [
        [
          2,
          3
        ],
        "103394200000",
        1.0775322190045555,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          3
        ],
        "102752000000",
        1.070839472302664,
        [
          1,
          1,
          1,
          2,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "934240450000/9",
        1.0818081405085418,
        [
          1,
          1,
          1,
          3,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          5,
          3
        ],
        "115596000000",
        1.204694406340497,
        [
          1,
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2
        ],
        "103394200000",
        1.0775322190045555,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          5
        ],
        "350801750000/3",
        1.2186376286361045,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          5
        ],
        "115596000000",
        1.204694406340497,
        [
          1,
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2
        ],
        "350801750000/3",
        1.2186376286361045,
        [
          1,
          1,
          1,
          2,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          3
        ],
        "313875250000/3",
        1.0903599835165145,
        [
          1,
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          5,
          2
        ],
        "1075484312500/9",
        1.2453621380360191,
        [
          1,
          1,
          1,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          3
        ],
        "126272575000",
        1.3159613202594456,
        [
          1,
          1,
          1,
          2,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          3
        ],
        "104678600000",
        1.090917712408339,
        [
          1,
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          3
        ],
        "104678600000",
        1.090917712408339,
        [
          1,
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          5,
          3
        ],
        "126272575000",
        1.3159613202594456,
        [
          1,
          1,
          1,
          2,
          7,
          2,
          1
        ]
      ],
      [
        [
          5,
          2,
          2
        ],
        "1075484312500/9",
        1.2453621380360191,
        [
          1,
          1,
          1,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          2
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          2
        ],
        "313875250000/3",
        1.0903599835165145,
        [
          1,
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          5
        ],
        "1075484312500/9",
        1.2453621380360191,
        [
          1,
          1,
          1,
          3,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          2
        ],
        "313875250000/3",
        1.0903599835165145,
        [
          1,
          1,
          1,
          3,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          5
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          5
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          5,
          2
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          5
        ],
        "126272575000",
        1.3159613202594456,
        [
          1,
          1,
          1,
          2,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          5,
          3
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          2
        ],
        "104678600000",
        1.090917712408339,
        [
          1,
          1,
          1,
          2,
          7,
          5,
          1
        ]
      ],
      [
        [
          5,
          2,
          3
        ],
        "119609750000",
        1.2465240732273197,
        [
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          5
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          5
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          3
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          5,
          3,
          2
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          5
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          2
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          3
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          3
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          5,
          2
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          5,
          3,
          3,
          2
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          2
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          5
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          3
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          3
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          5
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          3
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          3
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          2
        ],
        "357825812500/3",
        1.2430382676534177,
        [
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          2
        ],
        "104518050000",
        1.089244525732866,
        [
          1,
          1,
          1,
          7,
          5,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          5
        ],
        "125720684375",
        1.3102097410625073,
        [
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          3,
          5,
          2,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          3,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          3,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          5,
          2,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          2,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          2,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          3,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          5,
          3,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          3,
          2,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          5,
          3,
          2,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          3,
          3,
          2,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          3,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          5,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          5,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          5,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          5,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          5,
          2,
          3,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          3,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          5,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          2,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          5,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          3,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          5,
          2
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          3,
          5
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ],
      [
        [
          3,
          2,
          5,
          2,
          3
        ],
        "131712009000",
        1.3726488848244678,
        [
          1,
          1,
          1,
          7,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      1,
      2,
      2,
      3,
      3,
      7,
      5,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      7,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 10,
          "2": 7,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "9": 2,
          "2": 12,
          "1": 6,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "9": 8,
          "2": 9,
          "1": 11
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "2558765625000/7",
    "path_ratio": 3.8094875200499345,
    "pure": [
      [
        [
          7,
          2
        ],
        "4769628906250/7",
        7.101018403601851,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          2,
          1
        ]
      ],
      [
        [
          2,
          7
        ],
        "4769628906250/7",
        7.101018403601851,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          2,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "5394730859375/7",
        8.031669521438612,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          9,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "5446355078125/7",
        8.108527602983479,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "5446355078125/7",
        8.108527602983479,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "5446355078125/7",
        8.108527602983479,
        [
          1,
          1,
          1,
          1,
          1,
          9,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      2,
      7,
      9,
      2,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "3": 5,
          "4": 11,
          "5": 4,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "4": 3,
          "5": 7,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "5": 2,
          "7": 8
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "4": 7,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "4": 5,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "165726132000",
    "path_ratio": 1.727130213890159,
    "pure": [
      [
        [
          2,
          4
        ],
        "313875250000",
        3.271079950549544,
        [
          1,
          1,
          1,
          1,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          5,
          4
        ],
        "347992125000",
        3.6266321190875375,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          4,
          2
        ],
        "313875250000",
        3.271079950549544,
        [
          1,
          1,
          1,
          1,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          4,
          5
        ],
        "347992125000",
        3.6266321190875375,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5
        ],
        "670908346875/2",
        3.4959666971498247,
        [
          1,
          1,
          1,
          1,
          7,
          4,
          3,
          1
        ]
      ],
      [
        [
          5,
          2
        ],
        "670908346875/2",
        3.4959666971498247,
        [
          1,
          1,
          1,
          1,
          7,
          4,
          3,
          1
        ]
      ],
      [
        [
          2,
          4,
          5
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          4,
          2,
          5
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          4,
          2
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          4
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          4
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          4,
          5,
          2
        ],
        "365050562500",
        3.8044082033565343,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ]
    ],
    "reference": 95954625000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      2,
      4,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      11
    ],
    "inverse": [
      {
        "h": 11,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "7": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 8,
          "2": 16,
          "3": 7,
          "7": 5,
          "11": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 11,
          "2": 5,
          "11": 2,
          "7": 9
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "11": 13,
          "1": 12,
          "2": 7,
          "3": 2
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "25291666092993664320/7",
    "path_ratio": 2.529788227797068,
    "pure": [
      [
        [
          7,
          2
        ],
        "48300056774814289500/7",
        4.8311927961402334,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          11,
          1
        ]
      ],
      [
        [
          2,
          7
        ],
        "48300056774814289500/7",
        4.8311927961402334,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          11,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "58761887254102127700/7",
        5.877632974908948,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          11,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "59052069413381644380/7",
        5.90665832293319,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          11,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "59052069413381644380/7",
        5.90665832293319,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          11,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "59052069413381644380/7",
        5.90665832293319,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          11,
          1
        ]
      ]
    ],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      3,
      2,
      7,
      11,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      5,
      7,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 15,
          "2": 13,
          "5": 7,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 8,
          "2": 16,
          "5": 6,
          "7": 5,
          "9": 4
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "9": 5,
          "2": 3,
          "1": 10,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "9": 6,
          "2": 7,
          "5": 9,
          "1": 12
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "21431110235414220000",
    "path_ratio": 15.005464301157222,
    "pure": [
      [
        [
          2,
          2
        ],
        "61078664170930527000",
        42.76557325829808,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          9,
          5,
          7,
          1
        ]
      ]
    ],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      5,
      2,
      9,
      7,
      2,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      7,
      13
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 8,
          "2": 16,
          "13": 2,
          "7": 5
        },
        "class": false,
        "parent": true
      },
      {
        "h": 13,
        "g": {
          "1": 13,
          "2": 9,
          "7": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 12,
          "2": 7,
          "13": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "35951500324088697348",
    "path_ratio": 25.172235537975077,
    "pure": [
      [
        [
          2,
          2
        ],
        "85397616510566813145",
        59.79302387403624,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          7,
          1
        ]
      ]
    ],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      7,
      2,
      13,
      2,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      8,
      11
    ],
    "inverse": [
      {
        "h": 8,
        "g": {
          "11": 5,
          "1": 2,
          "2": 4,
          "3": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 11,
        "g": {
          "8": 7,
          "1": 3,
          "2": 6,
          "3": 9
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "8": 13,
          "11": 3,
          "3": 7,
          "1": 8
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "8": 3,
          "1": 11,
          "2": 5,
          "11": 2
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "28921488541525162440",
    "path_ratio": 20.25001780491264,
    "pure": [],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      3,
      2,
      8,
      1,
      11,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 15,
          "4": 9,
          "5": 7,
          "6": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "9": 2,
          "5": 3,
          "6": 7,
          "1": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "9": 5,
          "4": 6,
          "6": 9,
          "1": 10
        },
        "class": true,
        "parent": true
      },
      {
        "h": 6,
        "g": {
          "9": 7,
          "4": 5,
          "5": 2,
          "1": 14
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "62166847268228714550",
    "path_ratio": 43.527488643934426,
    "pure": [],
    "reference": 1428220400601762924,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      9,
      6,
      5,
      4,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 9,
          "2": 18,
          "3": 8,
          "5": 7,
          "13": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "13": 2,
          "5": 11
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "36340321742227112220000",
    "path_ratio": 4.190228527235357,
    "pure": [
      [
        [
          2,
          2
        ],
        "70549575234138436995000",
        8.134733776639012,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "70780129401570261952500",
        8.16131787394829,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          2
        ],
        "70767320836712938343750",
        8.15984097965333,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      2,
      2,
      13,
      5,
      3,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 9,
          "2": 18,
          "3": 8,
          "5": 7,
          "13": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "3": 18,
          "5": 11,
          "13": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "23885411745937065597000",
    "path_ratio": 2.7541124812411817,
    "pure": [
      [
        [
          2,
          3
        ],
        "46292202764744693799900",
        5.337732285072195,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          2
        ],
        "46292202764744693799900",
        5.337732285072195,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          3
        ],
        "51795471624889167888000",
        5.972287871409449,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "417331221894289285014250/9",
        5.346718366360196,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          3
        ],
        "139578005305821122214850/3",
        5.364690528936197,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          3,
          3
        ],
        "52200123746958614512125",
        6.018946370404835,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          3
        ],
        "52200123746958614512125",
        6.018946370404835,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          2,
          3,
          2
        ],
        "139578005305821122214850/3",
        5.364690528936197,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          2,
          2
        ],
        "139578005305821122214850/3",
        5.364690528936197,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          3,
          3,
          2
        ],
        "52200123746958614512125",
        6.018946370404835,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          2,
          1
        ]
      ],
      [
        [
          3,
          2,
          2,
          3
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          2,
          2,
          3,
          3
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          2,
          3
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          3,
          2,
          3,
          2
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          3,
          3,
          2,
          2
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ],
      [
        [
          2,
          3,
          3,
          2
        ],
        "57536428037816776389550",
        6.63425007157102,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      3,
      13,
      5,
      3,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 9,
          "2": 18,
          "3": 8,
          "4": 17,
          "7": 6,
          "10": 14
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "4": 5,
          "7": 4,
          "10": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "2": 9,
          "3": 4,
          "7": 3,
          "10": 7
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 8,
          "2": 16,
          "3": 5,
          "4": 13,
          "10": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 10,
        "g": {
          "1": 17,
          "2": 15,
          "3": 13,
          "4": 11,
          "7": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "106449188611077571795200",
    "path_ratio": 12.274146332086339,
    "pure": [
      [
        [
          2,
          2
        ],
        "206655986531999360059200",
        23.82851247803181,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          4,
          3,
          1,
          10,
          7,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      4,
      3,
      1,
      10,
      7,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      5,
      13
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 9,
          "3": 8,
          "4": 17,
          "5": 7,
          "13": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "4": 5,
          "5": 11,
          "13": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "2": 9,
          "3": 4,
          "5": 13,
          "13": 11
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "4": 3,
          "13": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "4": 7,
          "5": 4
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "63158540674352817684375",
    "path_ratio": 7.282508964820432,
    "pure": [
      [
        [
          2,
          4
        ],
        "140279402317408163030000",
        16.17494631840059,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          4,
          2
        ],
        "140279402317408163030000",
        16.17494631840059,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      13,
      5,
      4,
      3,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "inverse": [
      {
        "h": 10,
        "g": {
          "1": 17,
          "3": 13,
          "4": 11,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "3": 18,
          "4": 5,
          "7": 4,
          "10": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "10": 7,
          "3": 4,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 8,
          "10": 4,
          "3": 5,
          "4": 13
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "65745718649192650439168",
    "path_ratio": 7.580824071442394,
    "pure": [
      [
        [
          3,
          3
        ],
        "166466141848339447403520",
        19.194413889329848,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          10,
          4,
          7,
          1
        ]
      ]
    ],
    "reference": 8672634799277605877070,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      4,
      3,
      10,
      7,
      3,
      1
    ]
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      7,
      17
    ],
    "inverse": [
      {
        "h": 17,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 11,
          "2": 22,
          "3": 10,
          "7": 8,
          "17": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "17": 2,
          "2": 7,
          "1": 15,
          "7": 13
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "17": 14,
          "2": 3,
          "3": 16,
          "1": 13
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "15805731565385904451530761718750/7",
    "path_ratio": 3.445673397000261,
    "pure": [
      [
        [
          7,
          2
        ],
        "30671961604157961435662841796875/7",
        6.686534039633373,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          17,
          1
        ]
      ],
      [
        [
          2,
          7
        ],
        "30671961604157961435662841796875/7",
        6.686534039633373,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          2,
          17,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "5460161813496948810528808593750",
        8.332264760018813,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          7,
          17,
          1
        ]
      ],
      [
        [
          7,
          2,
          2
        ],
        "38314468793854657892685058593750/7",
        8.35261217091019,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          17,
          1
        ]
      ],
      [
        [
          2,
          7,
          2
        ],
        "38314468793854657892685058593750/7",
        8.35261217091019,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          17,
          1
        ]
      ],
      [
        [
          2,
          2,
          7
        ],
        "38314468793854657892685058593750/7",
        8.35261217091019,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          17,
          1
        ]
      ]
    ],
    "reference": 655303446392721308898925781250,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      3,
      2,
      7,
      17,
      1
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      7,
      23
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 14,
          "2": 28,
          "3": 13,
          "7": 11,
          "23": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 19,
          "2": 9,
          "23": 2,
          "7": 17
        },
        "class": true,
        "parent": true
      },
      {
        "h": 23,
        "g": {
          "1": 5,
          "2": 10,
          "3": 15,
          "7": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "23": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "34879796414408807727569385647413377721037400",
    "path_ratio": 13.11993881925705,
    "pure": [
      [
        [
          2,
          2
        ],
        "84970331114800403787462262780164920162527200",
        31.961354717588602,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          3,
          1,
          7,
          1,
          23,
          1
        ]
      ]
    ],
    "reference": 2658533465355287914338365525319083256915000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      3,
      2,
      7,
      1,
      23,
      1
    ]
  }
]
```

### `verify_log.txt`

```text
11 [2, 2, 2, 2, 5, 7] strong {1, 5, 7} path 2.965010196415155 pure 5.337018353547279
11 [2, 2, 3, 5, 7] strong {1, 5} path 0.7664652208420129 pure 1.355433232646928
13 [2, 2, 2, 2, 3, 5, 7] strong {1, 3, 7} path 0.8682126573388202 pure 1.6580450053345526
13 [2, 2, 3, 3, 5, 7] strong {1, 7} path 0.5664740808481092 pure 1.070839472302664
13 [2, 2, 7, 9] strong {1, 9} path 3.8094875200499345 pure 7.101018403601851
13 [2, 3, 4, 5, 7] strong {1, 3, 7} path 1.727130213890159 pure 3.271079950549544
17 [2, 2, 3, 7, 11] strong {3, 1, 11} path 2.529788227797068 pure 4.8311927961402334
17 [2, 2, 5, 7, 9] strong {1, 5, 9, 7} path 15.005464301157222 pure 42.76557325829808
17 [2, 2, 7, 13] strong {1, 13, 7} path 25.172235537975077 pure 59.79302387403624
17 [2, 3, 8, 11] strong {8, 1, 11, 3} path 20.25001780491264 pure None
17 [4, 5, 6, 9] strong {1, 4, 5, 6, 9} path 43.527488643934426 pure None
19 [2, 2, 2, 2, 3, 5, 13] strong {1, 5, 3, 13} path 4.190228527235357 pure 8.134733776639012
19 [2, 2, 3, 3, 5, 13] strong {1, 5, 13} path 2.7541124812411817 pure 5.337732285072195
19 [2, 2, 3, 4, 7, 10] strong {1, 3, 4, 7, 10} path 12.274146332086339 pure 23.82851247803181
19 [2, 3, 4, 5, 13] strong {1, 13, 3, 5} path 7.282508964820432 pure 16.17494631840059
19 [3, 3, 4, 7, 10] strong {1, 10, 4, 7} path 7.580824071442394 pure 19.194413889329848
23 [2, 2, 3, 7, 17] strong {1, 3, 17} path 3.445673397000261 pure 6.686534039633373
29 [2, 2, 3, 7, 23] strong {1, 3, 7, 23} path 13.11993881925705 pure 31.961354717588602

```

### `replay_log.txt`

```text
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7
    ],
    "path_motifs": 7560,
    "pure_motifs": 252,
    "minimum": "140390250"
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "path_motifs": 22680,
    "pure_motifs": 708,
    "minimum": "254039500/7"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "path_motifs": 216720,
    "pure_motifs": 6090,
    "minimum": "416545099776/5"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "path_motifs": 204120,
    "pure_motifs": 5460,
    "minimum": "54355808000"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      7,
      9
    ],
    "path_motifs": 3780,
    "pure_motifs": 51,
    "minimum": "2558765625000/7"
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      5,
      7
    ],
    "path_motifs": 85680,
    "pure_motifs": 624,
    "minimum": "165726132000"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      11
    ],
    "path_motifs": 45720,
    "pure_motifs": 312,
    "minimum": "25291666092993664320/7"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      5,
      7,
      9
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "21431110235414220000"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      7,
      13
    ],
    "path_motifs": 3780,
    "pure_motifs": 14,
    "minimum": "35951500324088697348"
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      8,
      11
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "28921488541525162440"
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      9
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "62166847268228714550"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "path_motifs": 858480,
    "pure_motifs": 4614,
    "minimum": "36340321742227112220000"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "path_motifs": 321300,
    "pure_motifs": 2856,
    "minimum": "23885411745937065597000"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "path_motifs": 642600,
    "pure_motifs": 744,
    "minimum": "106449188611077571795200"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      5,
      13
    ],
    "path_motifs": 91440,
    "pure_motifs": 180,
    "minimum": "63158540674352817684375"
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "65745718649192650439168"
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      7,
      17
    ],
    "path_motifs": 45720,
    "pure_motifs": 312,
    "minimum": "15805731565385904451530761718750/7"
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      7,
      23
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "34879796414408807727569385647413377721037400"
  }
]

```

### `row_checks_log.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7
    ],
    "matching": [
      [
        5,
        7,
        {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "5"
      ],
      [
        7,
        5,
        {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "10/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "matching": [
      [
        5,
        7,
        {
          "1": 2,
          "2": 4,
          "3": 6,
          "7": 3
        },
        "5"
      ]
    ],
    "compensation": [
      [
        7,
        5,
        "6/7",
        {
          "1": "4",
          "2": "2",
          "3": "4/3",
          "5": "3"
        }
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      7,
      9
    ],
    "matching": [
      [
        9,
        7,
        {
          "2": 7,
          "1": 10,
          "7": 5
        },
        "11/7"
      ]
    ],
    "compensation": [
      [
        7,
        9,
        "4/7",
        {
          "9": "5",
          "2": "3",
          "1": "6"
        }
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      11
    ],
    "matching": [
      [
        11,
        7,
        {
          "1": 3,
          "2": 6,
          "3": 9,
          "7": 4
        },
        "16/3"
      ]
    ],
    "compensation": [
      [
        7,
        11,
        "6/7",
        {
          "1": "10",
          "2": "5",
          "3": "9",
          "11": "4"
        }
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      5,
      7,
      9
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      7,
      13
    ],
    "matching": [
      [
        7,
        13,
        {
          "1": 12,
          "2": 7,
          "13": 3
        },
        "15/7"
      ],
      [
        13,
        7,
        {
          "1": 13,
          "2": 9,
          "7": 6
        },
        "5/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      8,
      11
    ],
    "matching": [
      [
        8,
        11,
        {
          "1": 2,
          "2": 4,
          "3": 6,
          "11": 5
        },
        "8"
      ],
      [
        11,
        8,
        {
          "1": 3,
          "2": 6,
          "3": 9,
          "8": 7
        },
        "16/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      9
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      7,
      17
    ],
    "matching": [
      [
        17,
        7,
        {
          "1": 4,
          "2": 8,
          "3": 12,
          "7": 5
        },
        "11/2"
      ]
    ],
    "compensation": [
      [
        7,
        17,
        "6/7",
        {
          "1": "16",
          "2": "8",
          "3": "13",
          "17": "5"
        }
      ]
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      7,
      23
    ],
    "matching": [
      [
        7,
        23,
        {
          "1": 4,
          "2": 8,
          "3": 12,
          "23": 5
        },
        "7"
      ],
      [
        23,
        7,
        {
          "1": 5,
          "2": 10,
          "3": 15,
          "7": 6
        },
        "28/5"
      ]
    ],
    "compensation": []
  }
]

```

### `marked_log.txt`

```text
11 [2, 2, 3, 5, 7] 317549375/6 47348994 1.117761780394602 pure 96535010 2.038797487439754
13 [2, 2, 2, 2, 3, 5, 7] 153940580352 95954625000 1.6043059972565157 pure 293983747200 3.063778814205152
13 [2, 2, 3, 3, 5, 7] 131008800000 95954625000 1.3653203271858965 pure 750571250000/3 2.607382569278622
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "marks": {
      "2": 6
    },
    "affine": {
      "(1, 0)": [
        "11",
        {
          "1": "10",
          "2": "9",
          "3": "8",
          "5": "6",
          "7": "4"
        }
      ],
      "(2, 0)": [
        "11/2",
        {
          "1": "5",
          "2": "9/2",
          "3": "4",
          "5": "3",
          "7": "2"
        }
      ],
      "(2, 1)": [
        "9",
        {
          "1": "5",
          "2": "1",
          "3": "4",
          "5": "3",
          "7": "2"
        }
      ],
      "(3, 0)": [
        "11/3",
        {
          "1": "10/3",
          "2": "3",
          "3": "8/3",
          "5": "2",
          "7": "4/3"
        }
      ],
      "(5, 0)": [
        "11",
        {
          "1": "2",
          "2": "4",
          "3": "6",
          "5": "10",
          "7": "3"
        }
      ],
      "(7, 0)": [
        "55/18",
        {
          "1": "7/6",
          "2": "10/9",
          "3": "19/18",
          "5": "17/18",
          "7": "-1"
        }
      ]
    },
    "compensation": [
      [
        [
          7,
          0
        ],
        [
          5,
          0
        ],
        "17/18",
        "4/3"
      ]
    ],
    "path": "317549375/6",
    "pure": "96535010",
    "ref": 47348994,
    "ratios": [
      1.117761780394602,
      2.038797487439754
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "marks": {
      "2": 7
    },
    "affine": {
      "(1, 0)": [
        "13",
        {
          "1": "12",
          "2": "11",
          "3": "10",
          "5": "8",
          "7": "6"
        }
      ],
      "(2, 0)": [
        "13/2",
        {
          "1": "6",
          "2": "11/2",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(2, 1)": [
        "11",
        {
          "1": "6",
          "2": "1",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(3, 0)": [
        "13",
        {
          "1": "4",
          "2": "8",
          "3": "12",
          "5": "7",
          "7": "2"
        }
      ],
      "(5, 0)": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        }
      ],
      "(7, 0)": [
        "13",
        {
          "1": "11",
          "2": "9",
          "3": "7",
          "5": "3",
          "7": "12"
        }
      ]
    },
    "compensation": [],
    "path": "153940580352",
    "pure": "293983747200",
    "ref": 95954625000,
    "ratios": [
      1.6043059972565157,
      3.063778814205152
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "marks": {
      "2": 7,
      "3": 5
    },
    "affine": {
      "(1, 0)": [
        "13",
        {
          "1": "12",
          "2": "11",
          "3": "10",
          "5": "8",
          "7": "6"
        }
      ],
      "(2, 0)": [
        "13/2",
        {
          "1": "6",
          "2": "11/2",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(2, 1)": [
        "11",
        {
          "1": "6",
          "2": "1",
          "3": "5",
          "5": "4",
          "7": "3"
        }
      ],
      "(3, 0)": [
        "13/3",
        {
          "1": "4",
          "2": "11/3",
          "3": "10/3",
          "5": "8/3",
          "7": "2"
        }
      ],
      "(3, 1)": [
        "9",
        {
          "1": "4",
          "2": "6",
          "3": "1",
          "5": "5",
          "7": "2"
        }
      ],
      "(5, 0)": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        }
      ],
      "(7, 0)": [
        "13",
        {
          "1": "11",
          "2": "9",
          "3": "7",
          "5": "3",
          "7": "12"
        }
      ]
    },
    "compensation": [],
    "path": "131008800000",
    "pure": "750571250000/3",
    "ref": 95954625000,
    "ratios": [
      1.3653203271858965,
      2.607382569278622
    ]
  }
]

```

### `marked_replay_log.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "path": "317549375/6",
    "path_motifs": 45360,
    "pure": "96535010",
    "pure_motifs": 1416
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "path": "153940580352",
    "path_motifs": 866880,
    "pure": "293983747200",
    "pure_motifs": 24360
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "path": "131008800000",
    "path_motifs": 816480,
    "pure": "750571250000/3",
    "pure_motifs": 21840
  }
]

```

---

## Source near-slack-five-functional-obstruction.md

# All slack-five generic-complement inverse exceptions: unified positive-class obstruction

**Reproduction note:** Run embedded verifiers with assertions enabled; the conclusions apply only to the stated sparse model.

**Group 13 research grid.** Scope D=d+5,s=D−3, top complementary units H,K plus extras {6},{2,5},{3,4},{2,2,4},{2,3,3},{2,2,2,3}, both complements exceed maximum extra; at least one direct inverse class inadmissible on an extra. Primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. Every weighted rooted/cyclic graph in these near-inverse regions exceeds earlier sparse reference. Small complements remain separate. No arbitrary support/private target claim.

## 1. Unified large-D positive class

Strict matching automatic by pair sums≤D. Pick a failing extra m: r=m H^(-1) modD∈{2,…,m−1} (r1 means H=m excluded), so `rH=pD+m`, 1≤p<r, and `m j0=tD+r` with j0=H^(-1), t∈1…m−1. Let l=ceil(m/r), except use l3 for m3, l2 for m4. Then lr≥m, j=1−l j0. Upper differences for fractional class j are δ_H=l,δ_K=−l; for other role k=1 or extra, write u=(l t k mod m), then δ_k/D=`(u+l r k/D)/m−1`. This holds for D≥31 (no wrap: u≤m−1, relevant l r k and simultaneous residue bound; if k=m then u0 and lr≤10, if mixed k≤3 or4 with m≤5 and lr≤8, worst kr l ≤24; direct finite bound D≥31). Also K inverse g_k/D=`((t k mod m)+r k/D)/m`, K→H residue1. For D≥31 these g_k upper-safe: for k=m, g_m=r, for mixed k distinct the worst require D≥k(m+r), at most21 for m4,k3,18 for m5,k2,10 for m3,k2; parent-safe K opposite H>max extra. Thus K/O strong. All δ_k for k≠H,K negative with −δ≥l at D≥31 by explicit upper bound (for k=m, D−lr≥l; mixed worst D≥ml+l r k, at most27 for m5,k2,26 for m4,k3; m3 l3 with u0). Weak extra k strict slope K/k>1 on H child, O and K strong pay positive l. Only H rejects, yielding `l B_H≥D+Σ(-δ_k)W_k`. All slopes≥1. Retaining K as unit, if no other child congruence gives D+1; otherwise subtract deleted weights and keep one K yields `[D+min_{k∈{O,extras}}(-δ_k)]/l`. Other H unary `(D−δ_k)/l`, leaf D. All weak slopes≥1; p-adic rank budget because extras lcm<D, all components/leaf argument as before. Cut attached cycles, bare strong cycles, and branches; bare pure weak factor at unit weights monotone and remainder one path. These lower arithmetic products need not be feasible graphs.

## 2. Exact universal corners

Normalize s0=1/D, H=(p+m s0)/r, K complement, weak extras h s0. K costs from explicit g, H costs from δ above, conservative H→K retention `[1+min(-δ_k/D)]/l`, leaf1; other weak strict and ordinary strong as usual. Piecewise minima of affine positive retention factors are concave, so all factors positive log-concave on each p,t branch, allowing s0 endpoints0,1/20. Include all residue branches (even impossible combinations) safely as relaxation. Relax weak leaves to 1/h. Exact compressed O-run scaled `2^(4−Kcount−R) M` min across all near modes is32989347091701/2621440000000000=.0125844372 (three2+3 extras, r2). Pure weak cycle factors all decrease in s0, so endpoint s0=1/20 with even subtraction `(1/20)^length` times exact scaled single-path remainder; global min6173/256000>.0241. Hence ratio to explicit earlier R1 at least that path constant times `[1+10/(2D−11)]^(D−7)`, degree-eight monotone binomial at D41 exceeds1.08. All large D excluded.

## 3. Exact finite near cases and alternate class residuals

Finite actual inverse and class checks through D61 (more than sufficient) enumerate49,60,43,29,18,18 in-scope orientation cases (217). Require actual K inverse safety, actual δ positive-class row rejection conditions, all slopes≥1 or verified next-parent compensation for sole H subunit edge; omit K retention strengthening if a slope<1. Exact DP path and pure weak cycle products: all pass except one near-case rational/ceiling comparison D11,H7, extras2,2,2,3, isolated below. Other finite configurations with neither main class nor counterpart inverse available are exactly three unique profiles: D17 H11,K6 extras2,5; D11 H5,K6 extras3,4; D17 H7,K10 extras3,4 (both orientations). Handle with alternate unique positive class j13, j5, and dual classes j8 for H7/j11 for K10 respectively. Finite verifier checks these classes can reject only indicated row by baseline strict/strong slopes. Actual improved affine bounds then direct unary. All compressed cycle slope products≥1 except possibly odd compressed cycles (odd positive sign no payment; any expanded even cycle multiplies by Q=2D−1 and verified product≥1). Pure weak unit factor monotone (product slopes≥1 checked for weak cycles). DP exact path ratios2.08931945,1.94740796,1.70324956, pure≥3.3057; all strict. Rank primes valid in each, matching automatic (all complement>max extras). This covers all alternate finite inverse cases.

## 4. Last D11 retained-child refinement

D11 near H7,K4, extras E2 three times,F3, O. H positive classes j2,j7,j10 give row constraints; use j10 `3B_H≥11+3W_K+7W_E+5W_F+9W_O`; j2 and j7 additional same row rejection checked by strict/strong slopes (δ_H4/2; other negatives from actual residue differences). All j10 slopes ≥1 and other baseline slopes≥1, so after cutting/branching subtract deleted integer weights and round unary up. The only needed extra refinement is when H retains K. If B_H−W_E−W_F−W_O≤6, j10 implies `11+3W_K+4W_E+2W_F+6W_O≤18`, so W_O=0,W_K≤2,W_E≤1,W_F≤2. Exact enumeration with row congruence, strict H and all three class bounds gives sole case B_H7,W_K1,W_E1,W_F0. Otherwise retaining K permits cost≥7. In sole case only deleted E unit, if not cycle edge no cancellation to pay; if cycle edge H recipient retains attached K, H parent cannot be K (K child offcycle). Parent E receives H with slope2, O slope4; if parent F3 slope4/3, the cycle also includes E2 whose incoming child slope≥4, giving product of other cycle ratios>2. Thus reducing B_H7 by1/2 pays negative cycle cancellation and safe retained H→K cost13/2 (all other cases ≥7 paid). For E2 retaining O, strict after subtracting all deleted weights gives `2B'≥21+2·(#deleted weight units)` at least; if B'≤11 then no deletions and sole O weight1, B'≥11 but `2B'+1≡0 mod11` impossible. Therefore safe E→O cost12. Other unary costs original integer ceilings valid after paid integer deletion because slopes≥1. Exact all role-order/separator path min47567520>47348994 (ratio1.004615219). Pure weak cycle lower already passes by unstrengthened comparison (79279200>47348994). This closes last finite near case.

Thus all six declared near-inverse regions excluded, complements larger than max extra now completely settled in studied sparse model when combined with generic theorem. Tiny smaller complements remain separate.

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

### `math-radio-five-slack-near/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
out=[]
# family labels, extras, failed maximum or lower m, r, l, admissible inverse residue branches t
modes=[]
for r in (2,3,4,5):modes.append(('HKF',{'F':6},6,r,(6+r-1)//r,range(1,6)))
for r in (2,3,4):modes.append(('HKEF',{'E':2,'F':5},5,r,(5+r-1)//r,range(1,5)))
for r in (2,3):modes.append(('HKEF',{'E':3,'F':4},4,r,2,(1,3)))
modes.append(('HKEF',{'E':3,'F':4},3,2,3,(1,2)))
for r in (2,3):modes.append(('HKEEF',{'E':2,'F':4},4,r,2,(1,3)))
for lab in ('HKEFF','HKEEEF'):modes.append((lab,{'E':2,'F':3},3,2,3,(1,2)))
for lab,ext,m,r,l,ts in modes:
 best=None;pure=None
 SIG={}
 def sig(rem,blocks):
  key=(rem,blocks)
  if key not in SIG:SIG[key]={(R,tuple(sorted((i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0'))))):bs for R,bs in motifs(rem,blocks)}
  return SIG[key]
 for p0 in range(1,r):
  for t in ts:
   def c(i,j,s):
    H={'H':(p0+m*s)/r,'K':1-(p0+m*s)/r,'O':s,**{k:v*s for k,v in ext.items()}}
    def dd(k):
     v=1 if k=='O' else ext[k];u=(l*t*v)%m
     # delta numerator magnitude normalized: u=0 gives coefficient class=(lr v/m)*s-v*s, but if lr*v/m<v could wrap. Here lr>=m.
     return 1-(u+l*r*v*s)/m
    if j=='0':return F(1,ext.get(i,1))
    if i=='O':return 2-H[j]
    if i in ext:return (2-H[j])/ext[i]
    if i=='K':
     if j=='H':return 1+s
     v=1 if j=='O' else ext[j];return 1+((t*v)%m+r*v*s)/m
    # H->K cost from deleting at least one other edge, conservative min across all other class slopes.
    u=min(dd(k) for k in ('O',*ext)) if j=='K' else dd(j)
    return (1+u)/l
   # Endpoint products with integer scaling.
   def get(rem,blocks):
    S=sig(rem,blocks);Rmax=max(r0 for r0,_ in S);m0=None;arg=None
    for s in (F(0),F(1,20)):
     C={(i,j):c(i,j,s) for i in set(rem+'O') for j in set(rem+'O0') if not(i==j and i in ('H','K'))};L=math.lcm(*(v.denominator for v in C.values()));C={k:int(v*L) for k,v in C.items()};zmin=None;arg0=None
     for (R,edges),bs in S.items():
      z=math.prod(C[e] for e in edges)*(2*L)**(Rmax-R)
      if zmin is None or z<zmin:zmin=z;arg0=(R,bs,s)
     z=F(zmin,L**(Rmax+len(rem))*2**(Rmax-4+len(lab)))
     if m0 is None or z<m0:m0=z;arg=arg0
    return m0,arg
   v,arg=get(lab,2)
   if best is None or v<best[0]:best=(v,p0,t,arg)
   weak='H'+lab[2:]
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(lab)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);s=F(1,20);C=math.prod(c(i,j,s) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
     v,_=get(rem,1);v*=C
     if pure is None or v<pure[0]:pure=(v,p0,t,cyc,rem)
 print(lab,ext,m,r,l,best,float(best[0]),'pure',pure,float(pure[0]),flush=True)

```

### `math-radio-five-slack-near/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];res=[]
for ext in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3)):
 rows=[];mmax=max(ext)
 for D in range(2*(mmax+1),62):
  d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
  for H in range(mmax+1,D-mmax):
   if math.gcd(H,D)!=1:continue
   K=D-H;j0=pow(H,-1,D);fail=[m for m in set(ext) if (m*j0)%D<m]
   if not fail:continue
   if any((-k*pow(K,-1,D))%D>D-k for k in ext):res.append((D,H,ext,'bothinverse'));continue
   candidates=[]
   for m in fail:
    r=(m*j0)%D;assert r>=2
    l=3 if m==3 else 2 if m==4 else (m+r-1)//r;j=(1-l*j0)%D;delta={k:(-j*k)%D-(D-k) for k in (1,H,K,*ext)}
    if delta[H]!=l or delta[K]!=-l or any(delta[k]>=0 or (-delta[k])*K<l*k for k in ext) or delta[1]>=0:continue
    # Allow subunit H edge only if all cycle products >=1, prove by exact compressed cycle slopes below.
    def sl(i,k):return F(-delta[k],l) if i==H else F(D-k,i) if i in ext else F((-k*pow(i,-1,D))%D)
    h=[H,K,*ext]+[1]*(D-5-len(ext));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
    if any(-delta[k]<l for k in (1,*ext)):
     # H is unique subunit recipient, require next parent compensate for every potential weak child.
     if any(sl(H,k)*sl(v,H)<1 for k in (1,*ext) if sl(H,k)<1 for v in vals if v!=H):continue
     # H->K retained cost below uses subtract deleted weight; if slopes<1, omit congruence strengthening and direct affine suffices.
     strengthen=False
    else:strengthen=True
    def c(i,k):
     if k is None:return F(D,math.gcd(D,i))
     if i==H:return min(F(D+1),F(D+min(-delta[v] for v in (1,*ext)),l)) if k==K and strengthen else F(D-delta[k],l)
     return F(2*D-k,i) if i in ext else F(D+(-k*pow(i,-1,D))%D)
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
    z=dp(cnt,None,0,2);pure=[];weak=(H,*ext)
    for k in range(2,len(weak)+1):
     for cyc in set(itertools.permutations(weak,k)):
      rem=list(cnt)
      for i in cyc:rem[vals.index(i)]-=1
      assert math.prod(sl(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))>=1
      C=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1);pure.append(C*dp(tuple(rem),None,0,1))
    v=min(z,*pure);candidates.append((v,m,r,l,j,delta,str(z),str(min(pure)),strengthen))
   if not candidates:res.append((D,H,ext,'class'));continue
   best=max(candidates,key=lambda z:z[0]);rows.append((float(best[0]/ref),D,H,str(best[0]),ref,best[1:]))
 out.append({'ext':ext,'profiles':len(rows),'min':min(rows),'bad':[r for r in rows if r[0]<=1]});print(out[-1],flush=True)
print('residual',res);print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-near/residual.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D,ext,H,K,marks in ((17,(2,5),11,6,{11:13}),(11,(3,4),5,6,{5:5}),(17,(3,4),7,10,{7:8,10:11})):
 d=D-5;h=[H,K,*ext]+[1]*(D-5-len(ext));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);strong={1}
 for i in V:
  if i==1:continue
  g={k:(-k*pow(i,-1,D))%D for k in V if k!=i}
  if all(v<=D-k and v*(D-i)>=k for k,v in g.items()):strong.add(i)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 delta={i:{k:(-j*k)%D-(D-k) for k in V} for i,j in marks.items()}
 for i,de in delta.items():
  assert de[i]>0 and all(de[v]<0 and -de[v]*base(v,i)>=de[i] for v in V if v!=i)
 def sl(i,k):return F(-delta[i][k],delta[i][i]) if i in marks else base(i,k)
 def c(i,k):return F(D) if k is None else sl(i,k)+F(D,delta[i][i] if i in marks else 1 if i in strong else i)
 cyc=[];sp=[k for k in h if k!=1]
 for n in range(1,len(sp)+1):
  for q in set(itertools.permutations(sp,n)):
   for bits in itertools.product((0,1),repeat=n):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)))
    if len(seq)<2 or seq.count(1)>h.count(1):continue
    cyc.append((math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1])),seq))
 assert all((z if len(q)%2==0 else z*(2*D-1))>=1 for z,q in cyc),(D,min(cyc))
 @functools.lru_cache(None)
 def dp(rem,last,n,blocks):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
   if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
   best=z if best is None else min(z,best)
  return best
 z=dp(cnt,None,0,2);pure=[];weak=[i for i in sp if i not in strong]
 for n in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,n)):
   rem=list(cnt)
   for i in q:rem[V.index(i)]-=1
   pure.append((math.prod(c(i,k) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(n-1))*dp(tuple(rem),None,0,1))
 assert z>ref and (not pure or min(pure)>ref)
 out.append({'D':D,'ext':ext,'H':H,'K':K,'marks':marks,'delta':delta,'strong':sorted(strong),'cycles':len(cyc),'min_slope':str(min(cyc)[0]),'path':str(z),'pure':str(min(pure)) if pure else None,'ref':ref,'ratios':[float(z/ref),float(min(pure)/ref) if pure else None]})
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-near/D11_marked.py`

```python
import math,itertools,json
from fractions import Fraction as F
D=11;H=7;K=4;h=[1,1,2,2,2,3,4,7];ref=47348994
# H row retaining K, assume diagonal minus removed E/F/O weights <=6.
# j10 yields 11+3 W_K+4 W_E+2 W_F+6 W_O<=18, hence cap.
W=[]
for a in range(1,3):
 for E in range(2):
  for F3 in range(3):
   for B in range(1,7+E+F3):
    if 11+3*a+4*E+2*F3>18:continue
    if (7*B+4*a+2*E+3*F3)%11:continue
    if 7*B<11+7*a+9*E+8*F3:continue
    if 4*B<11+4*a+2*E+3*F3:continue
    if 2*B<11+2*a+E+7*F3:continue
    if 3*B<11+3*a+7*E+5*F3:continue
    W.append((B,a,E,F3,B-E-F3))
assert W==[(7,1,1,0,6)]
# In the exceptional row the sole deleted E weight=1; on negative cycle (K attached),
# every other-cycle diagonal/weight ratio product >2, so deletion decrease 1/2 suffices.
# E2 retaining O, original strict after subtracting all deleted weights: 2 B' >=21 + >=2 per deletion.
# If B'<=11 then no deletions and O weight1, but 2 B'+1=0 mod11 impossible at B' >=11 and <=11.
assert (2*11+1)%11!=0
# Every j10 and baseline slope >=1; round unary after subtracting integer deletions.
def C(i,k):
 if not k:return D
 if i==H and k==K:return F(13,2)
 if i==H:return math.ceil(F(D+{1:9,2:7,3:5,4:3}[k],3))
 if i==2 and k==1:return 12
 if i in (2,3):return math.ceil(F(2*D-k,i))
 return F(D+(-k*pow(i,-1,D))%D)
z=min((math.prod(C(i,0 if k==len(q)-1 or k+1==cut else q[k+1]) for k,i in enumerate(q)),q,cut) for q in set(itertools.permutations(h)) for cut in range(1,len(h)+1));assert z[0]>ref
print(json.dumps({'H_retention_exception':W,'path':str(z[0]),'witness':z[1:],'ref':ref,'ratio':float(z[0]/ref)},indent=2))

```

### `math-radio-five-slack-near/probe_log.txt`

```text
HKF {'F': 6} 6 2 3 (Fraction(45048861, 1024000000), 1, 1, (5, (('O',), ('O', 'H', 'O', 'F', 'O', 'K', 'O')), Fraction(1, 20))) 0.0439930283203125 pure (Fraction(7, 64), 1, 1, ('H', 'F'), 'K') 0.109375
HKF {'F': 6} 6 3 2 (Fraction(5, 81), 1, 2, (3, (('O',), ('O', 'K', 'F', 'H', 'O')), Fraction(0, 1))) 0.06172839506172839 pure (Fraction(217, 1296), 2, 1, ('H', 'F'), 'K') 0.16743827160493827
HKF {'F': 6} 6 4 2 (Fraction(35, 576), 1, 2, (3, (('O',), ('O', 'K', 'F', 'H', 'O')), Fraction(0, 1))) 0.06076388888888889 pure (Fraction(1813, 11520), 3, 1, ('H', 'F'), 'K') 0.15737847222222223
HKF {'F': 6} 6 5 2 (Fraction(292383, 5120000), 1, 2, (4, (('O',), ('O', 'K', 'H', 'O', 'F', 'O')), Fraction(1, 20))) 0.0571060546875 pure (Fraction(147, 1000), 4, 1, ('H', 'F'), 'K') 0.147
HKEF {'E': 2, 'F': 5} 5 2 3 (Fraction(21532797, 1024000000), 1, 4, (4, (('O', 'H', 'E', 'O'), ('O', 'K', 'F', 'O')), Fraction(1, 20))) 0.0210281220703125 pure (Fraction(147, 4000), 1, 4, ('E', 'H'), 'KF') 0.03675
HKEF {'E': 2, 'F': 5} 5 3 2 (Fraction(247510809, 8192000000), 2, 1, (5, (('O',), ('O', 'F', 'O', 'K', 'O', 'H', 'E', 'O')), Fraction(1, 20))) 0.030213721801757812 pure (Fraction(67, 1200), 2, 1, ('E', 'H'), 'KF') 0.05583333333333333
HKEF {'E': 2, 'F': 5} 5 4 2 (Fraction(2364198291, 81920000000), 3, 1, (5, (('O',), ('O', 'F', 'O', 'K', 'O', 'H', 'E', 'O')), Fraction(1, 20))) 0.028859842419433592 pure (Fraction(343, 6400), 3, 1, ('E', 'H'), 'KF') 0.05359375
HKEF {'E': 3, 'F': 4} 4 2 2 (Fraction(41888847, 1280000000), 1, 1, (5, (('O', 'H', 'O', 'K', 'F', 'O'), ('O', 'E', 'O')), Fraction(1, 20))) 0.03272566171875 pure (Fraction(15, 256), 1, 1, ('E', 'H'), 'KF') 0.05859375
HKEF {'E': 3, 'F': 4} 4 3 2 (Fraction(16321513, 512000000), 2, 1, (4, (('O', 'H', 'E', 'O'), ('O', 'K', 'F', 'O')), Fraction(1, 20))) 0.031877955078125 pure (Fraction(1, 18), 2, 1, ('E', 'H'), 'KF') 0.05555555555555555
HKEF {'E': 3, 'F': 4} 3 2 3 (Fraction(6675669, 256000000), 1, 1, (4, (('O', 'H', 'F', 'O'), ('O', 'K', 'E', 'O')), Fraction(1, 20))) 0.02607683203125 pure (Fraction(3, 64), 1, 1, ('H', 'F'), 'KE') 0.046875
HKEEF {'E': 2, 'F': 4} 4 2 2 (Fraction(47817817047, 2048000000000), 1, 1, (6, (('O', 'H', 'O', 'K', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20))) 0.023348543479980468 pure (Fraction(243, 5120), 1, 1, ('E', 'E'), 'HKF') 0.0474609375
HKEEF {'E': 2, 'F': 4} 4 3 2 (Fraction(770474302767, 32768000000000), 2, 1, (6, (('O', 'H', 'O', 'K', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20))) 0.023513009727996827 pure (Fraction(3, 64), 1, 1, ('E', 'E'), 'HKF') 0.046875
HKEFF {'E': 2, 'F': 3} 3 2 3 (Fraction(28031134131, 1638400000000), 1, 1, (5, (('O',), ('O', 'K', 'F', 'O', 'H', 'F', 'O', 'E', 'O')), Fraction(1, 20))) 0.01710884651550293 pure (Fraction(6137, 192000), 1, 1, ('H', 'F', 'E'), 'KF') 0.031963541666666664
HKEEEF {'E': 2, 'F': 3} 3 2 3 (Fraction(32989347091701, 2621440000000000), 1, 1, (6, (('O', 'E', 'O', 'E', 'O', 'H', 'E', 'O'), ('O', 'K', 'F', 'O')), Fraction(1, 20))) 0.012584437214546586 pure (Fraction(6173, 256000), 1, 1, ('E', 'E', 'E', 'H'), 'KF') 0.02411328125

```

### `math-radio-five-slack-near/finite_log.txt`

```text
{'ext': (6,), 'profiles': 49, 'min': (6.275129941802904, 17, 8, '8962268599309860450', 1428220400601762924, (6, 5, 2, 5, {1: -4, 8: 2, 9: -2, 6: -7}, '8962268599309860450', '32191005581194600800', True)), 'bad': []}
{'ext': (2, 5), 'profiles': 60, 'min': (3.135970126505106, 13, 6, '300910837500', 95954625000, (5, 3, 2, 5, {1: -4, 6: 2, 7: -2, 2: -8, 5: -7}, '300910837500', '567193046875', True)), 'bad': []}
{'ext': (3, 4), 'profiles': 43, 'min': (1.950445816186557, 13, 8, '187154296875', 95954625000, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 3: -7, 4: -5}, '187154296875', '346582031250', True)), 'bad': []}
{'ext': (2, 2, 4), 'profiles': 29, 'min': (1.6559591530075592, 11, 5, '78408000', 47348994, (4, 3, 2, 5, {1: -4, 5: 2, 6: -2, 2: -8, 4: -5}, '78408000', '146361600', True)), 'bad': []}
{'ext': (2, 3, 3), 'profiles': 18, 'min': (1.1162391327680583, 11, 7, '52852800', 47348994, (3, 2, 3, 10, {1: -9, 7: 3, 4: -3, 2: -7, 3: -5}, '52852800', '97117020', True)), 'bad': []}
{'ext': (2, 2, 2, 3), 'profiles': 18, 'min': (0.9301992773067154, 11, 7, '44044000', 47348994, (3, 2, 3, 10, {1: -9, 7: 3, 4: -3, 2: -7, 3: -5}, '44044000', '79279200', True)), 'bad': [(0.9301992773067154, 11, 7, '44044000', 47348994, (3, 2, 3, 10, {1: -9, 7: 3, 4: -3, 2: -7, 3: -5}, '44044000', '79279200', True))]}
residual [(17, 11, (2, 5), 'class'), (11, 5, (3, 4), 'class'), (17, 7, (3, 4), 'bothinverse'), (17, 10, (3, 4), 'bothinverse')]
[
  {
    "ext": [
      6
    ],
    "profiles": 49,
    "min": [
      6.275129941802904,
      17,
      8,
      "8962268599309860450",
      1428220400601762924,
      [
        6,
        5,
        2,
        5,
        {
          "1": -4,
          "8": 2,
          "9": -2,
          "6": -7
        },
        "8962268599309860450",
        "32191005581194600800",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      5
    ],
    "profiles": 60,
    "min": [
      3.135970126505106,
      13,
      6,
      "300910837500",
      95954625000,
      [
        5,
        3,
        2,
        5,
        {
          "1": -4,
          "6": 2,
          "7": -2,
          "2": -8,
          "5": -7
        },
        "300910837500",
        "567193046875",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      4
    ],
    "profiles": 43,
    "min": [
      1.950445816186557,
      13,
      8,
      "187154296875",
      95954625000,
      [
        3,
        2,
        3,
        12,
        {
          "1": -11,
          "8": 3,
          "5": -3,
          "3": -7,
          "4": -5
        },
        "187154296875",
        "346582031250",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      4
    ],
    "profiles": 29,
    "min": [
      1.6559591530075592,
      11,
      5,
      "78408000",
      47348994,
      [
        4,
        3,
        2,
        5,
        {
          "1": -4,
          "5": 2,
          "6": -2,
          "2": -8,
          "4": -5
        },
        "78408000",
        "146361600",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      3
    ],
    "profiles": 18,
    "min": [
      1.1162391327680583,
      11,
      7,
      "52852800",
      47348994,
      [
        3,
        2,
        3,
        10,
        {
          "1": -9,
          "7": 3,
          "4": -3,
          "2": -7,
          "3": -5
        },
        "52852800",
        "97117020",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      3
    ],
    "profiles": 18,
    "min": [
      0.9301992773067154,
      11,
      7,
      "44044000",
      47348994,
      [
        3,
        2,
        3,
        10,
        {
          "1": -9,
          "7": 3,
          "4": -3,
          "2": -7,
          "3": -5
        },
        "44044000",
        "79279200",
        true
      ]
    ],
    "bad": [
      [
        0.9301992773067154,
        11,
        7,
        "44044000",
        47348994,
        [
          3,
          2,
          3,
          10,
          {
            "1": -9,
            "7": 3,
            "4": -3,
            "2": -7,
            "3": -5
          },
          "44044000",
          "79279200",
          true
        ]
      ]
    ]
  }
]

```

### `math-radio-five-slack-near/residual_log.json`

```json
[
  {
    "D": 17,
    "ext": [
      2,
      5
    ],
    "H": 11,
    "K": 6,
    "marks": {
      "11": 13
    },
    "delta": {
      "11": {
        "1": -12,
        "2": -7,
        "5": -9,
        "6": -4,
        "11": 4
      }
    },
    "strong": [
      1,
      6
    ],
    "cycles": 628,
    "min_slope": "1",
    "path": "14920043344374891492/5",
    "pure": "28542691615325879376/5",
    "ref": 1428220400601762924,
    "ratios": [
      2.0893194549088525,
      3.9969589572169353
    ]
  },
  {
    "D": 11,
    "ext": [
      3,
      4
    ],
    "H": 5,
    "K": 6,
    "marks": {
      "5": 5
    },
    "delta": {
      "5": {
        "1": -4,
        "3": -1,
        "4": -5,
        "5": 2,
        "6": -2
      }
    },
    "strong": [
      1,
      6
    ],
    "cycles": 628,
    "min_slope": "5/6",
    "path": "92207808",
    "pure": "188257608",
    "ref": 47348994,
    "ratios": [
      1.9474079639368895,
      3.9759579263711493
    ]
  },
  {
    "D": 17,
    "ext": [
      3,
      4
    ],
    "H": 7,
    "K": 10,
    "marks": {
      "7": 8,
      "10": 11
    },
    "delta": {
      "7": {
        "1": -7,
        "3": -4,
        "4": -11,
        "7": 2,
        "10": -2
      },
      "10": {
        "1": -10,
        "3": -13,
        "4": -6,
        "7": -2,
        "10": 2
      }
    },
    "strong": [
      1
    ],
    "cycles": 628,
    "min_slope": "1",
    "path": "2432615762669819265",
    "pure": "4721347485241874784",
    "ref": 1428220400601762924,
    "ratios": [
      1.7032495556322167,
      3.305755528525285
    ]
  }
]

```

### `math-radio-five-slack-near/D11_marked_log.json`

```json
{
  "H_retention_exception": [
    [
      7,
      1,
      1,
      0,
      6
    ]
  ],
  "path": "47567520",
  "witness": [
    [
      1,
      2,
      2,
      7,
      2,
      4,
      3,
      1
    ],
    1
  ],
  "ref": 47348994,
  "ratio": 1.0046152194912525
}

```
