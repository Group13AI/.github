# Small-complement triple-two slack-three profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+3, s=D−1, top numerator profile `{2,2,2,a,D−a,1^(D−6)}` with a=1 at D≥6 or a=2 at odd D≥7. Primitive integral residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient, positive dual and nonnegative integer relation columns supported on at most two rows. Every weighted rooted/cyclic functional graph in this scope exceeds earlier minimum-denominator sparse reference. Combined with generic theorem this closes the triple-two top family; D5 is covered by earlier support-four theorem (and triple-two requires five listed roles if a>1). No dense or private target statement.

## Matched rows and cycle reduction

Let B=D−a, E=2 repeated three times for a1 and four for a2, O=1. For a1 only B may share strict witness with an E, since all remaining pairs have h sum≤D. Signed inverse B j=D−1 has λ_B=−1/D, λ_E=2/D, λ_O=1/D, all upper-safe. On any shared strict E row with E weight M and B weight N, strictness gives N<2M so its signed image positive. If negative at another row with B weight W, integrality gives W≥D+Σ g_k W_k, where g_E=2,g_O=1, and `x≤W/D+(D−1)(W−D)/D<W`. Thus an alternative B witness not overlapping any E strict row; all E/O strict sets pairwise disjoint, matching follows. For a2 no pair can share, matching immediate. Signed inverse B j=(D−1)/2 has g_E=1,g_O=(D+1)/2, upper-safe. In both cases B strong inverse row `B_B≥D+Σg_k W_k`, parent-safe because a*g_k≥k, O ordinary strong. E weak strict `[D+Σ(D−k)W]/2`, leaves exact D/gcd(D,h).

Only a1 E receiving B has slope1/2; E's parent receiving E has slope≥2 (E:(D−2)/2≥2 at D6; B:2; O:D−2). At most one weak B-child edge per cycle, and strict affine intercept gives product of cycle ratios>1 with every deletion slope times other diagonal/weight ratios>1. Hence even when cutting weak edge at attached recipient, diagonal decrease by its affine slope times deleted edge weight pays the negative cycle determinant term. All other slopes≥1; at branch retain weak edge if necessary. Strong bare-cycle cut to leaf D pays cancellation. Rank budget ≤2 (sum over components max(1,leaf count)) follows choosing odd prime p|D where possible, all h units. If D pure power2≥8 choose p2; E leaf D/2 even and all-weak components have all-ones mod2 kernel after dividing congruences by2, every other component contains unit h. Augmented cyclic quotient therefore permits at most two deficiency units. One/two paths after cuts, except possible pure E cycles length 2…3 (a1) or2…4 (a2). Their signed unit-affine lower factor `(D−1)^L+(-1)^(L−1)` follows monotonicity in weights as every weak-to-weak slope≥1. Remaining component must contain strong B/O and at most one leaf, hence cuts to one path. No comparison asserts feasibility of modified graph.

## Exact universal and finite bounds

Normalized s0=1/D, H(E)=2s0,H(O)=s0,H(B)=1−a s0. E unary `(2−H(child))/2`, O unary `2−H(child)`, B→E `1+2s0` (a1) or `1+s0` (a2), B→O `1+s0` or `(3+s0)/2`; leaf `1/gcd(D,h)`. All affine positive. Evaluate compressed one/two-path O-run motifs at endpoints s0=0,1/20, all leaf divisor cases; log concavity gives global normalized scaled minimum `2^(4−K−R) M`, where K special count and R ordinary-run count. Exact minima 179429238261/1638400000000 (a1),3665483010189/65536000000000 (a2), both>.05593. Pure cycles normalized factors bounded below `(19/20)^L−(1/20)^L` for even L or `(19/20)^L` odd, times exact scaled single-path remainder minimum; all >.107. Thus ratio to explicit prior R1 at least `(3665483010189/65536000000000)[1+6/(2D−7)]^(D−5)` after restoring ordinary run factors as before. Degree-eight monotone binomial lower at D101 exceeds one. Exact count-state DP through D150 covers145 a1 and72 a2 cases, no undershoot. Closest a1 lower2205 vs1440 at D6; closest a2 lower38776320 vs38740086 at D9, ratio1.0009353102623468; narrow but exact strict comparison. This proves all declared scopes.

## Appendix: complete exact verifier and output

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

### `math-radio-three-slack-triple2-small/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'BEEE'),(2,'BEEEE')):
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

### `math-radio-three-slack-triple2-small/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,2,2)),(2,(2,2,2,2))):
 rows=[];bad=[]
 for D in range(6 if a==1 else 7,151):
  if math.gcd(a,D)!=1:continue
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-2-len(label));vals=(1,2,B);cnt=tuple(h.count(i) for i in vals)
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

### `math-radio-three-slack-triple2-small/probe_log.txt`

```text
1 paths (Fraction(179429238261, 1638400000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), 1) 0.10951491593078613
1 pure 2 1/4 9/10 9/40 0.225
1 pure 3 1/4 6859/8000 6859/32000 0.21434375
2 paths (Fraction(3665483010189, 65536000000000), 6, (('O', 'B', 'E', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), 1) 0.05593083206465149
2 pure 2 1/8 9/10 9/80 0.1125
2 pure 3 1/8 6859/8000 6859/64000 0.107171875
2 pure 4 3/16 1629/2000 4887/32000 0.15271875

```

### `math-radio-three-slack-triple2-small/finite_log.txt`

```text
{'a': 1, 'cases': 145, 'min': (1.53125, 6, '2205', 1440), 'bad': []}
{'a': 2, 'cases': 72, 'min': (1.0009353102623468, 9, '38776320', 38740086), 'bad': []}
[
  {
    "a": 1,
    "cases": 145,
    "min": [
      1.53125,
      6,
      "2205",
      1440
    ],
    "bad": []
  },
  {
    "a": 2,
    "cases": 72,
    "min": [
      1.0009353102623468,
      9,
      "38776320",
      38740086
    ],
    "bad": []
  }
]

```
