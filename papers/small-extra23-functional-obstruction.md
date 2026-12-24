# Small-complement extra-two/three slack-three profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+3, s=D−1, top numerator profile `{2,3,a,D−a,1^(D−5)}`: a=1 at D≥9; a=2 at odd D≥9; a=3 at D≥8 with gcd(3,D)=1. Nonnegative integer relation matrix with at most two nonzero rows per column, primitive integral residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient and positive dual. We exclude improvement over the earlier minimum-denominator sparse reference throughout these declared ranges. The tiny ranges and near-complement inverse exceptions are separate, no global support or dense-matrix claim. No private target data.

## Matching and strong/weak row bounds

For a1 use roles E2,F3,B=D−1,O1. Strict witnesses cannot overlap except B with E/F. Given failed matching, use signed inverse B class j=D−1: λ_B=−1/D, λ_E=2/D, λ_F=3/D, λ_O=1/D, all upper-safe. On any shared strict E/F row of weight M and B weight N, strictness implies N<m M (m=2 or3), so signed image nonnegative. Where negative elsewhere with B weight W, integrality gives W≥D+Σ g_k W_k where g numerator of λ_k. Thus `x≤W/D+(D−1)(W−D)/D<W`, making that row an alternative strict B witness, one not shared with E/F (ordinary overlap impossible). All other columns have pairwise disjoint strict witness sets, so matching follows. For a2 the two E2, F3, B=D−2, O1, only F/B can overlap; inverse B j=(D−1)/2 gives g_E=1,g_F=(D+3)/2,g_O=(D+1)/2. All upper-safe at D≥9, shared strict F gives N<3M/2, so nonnegative; elsewhere negative B W gives `x≤2W/D+(D−2)(W−D)/D<W`. Matching follows. For a3 two F3, E2, B=D−3 and O, all pairs sum≤D, so automatic matching. Inverse B g_F=1, g_E=2·3^(-1) mod D,g_O=3^(-1) mod D, all upper-safe because D≥8 and D not divisible3.

In each case B inverse is parent-safe `g_k a≥k`, so necessary affine row bound `B_B≥D+Σg_k W_k` by the signed inverse-class test: if its negative coefficient is placed on column B, any parent strict row with B weight has enough positive matched-column weight to prevent negativity; hence negativity must occur at B's own row. Ordinary rows strong as usual, extras weak strict affine `[D+Σ(D−k)W]/m` for m=2,3. Leaf exact `D/gcd(D,h)`.

For a1, a weak E or F row receiving B has slope 1/2 or1/3; its parent receiving E or F has slope≥2 or≥3 respectively (for E-parent F: (D−2)/3≥2; F-parent E: (D−3)/2≥3, D≥9; B parent equality, ordinary stronger). Thus every cycle containing weak B-child edge has compensating adjacent ratio, with all other slopes≥1. For a2, only F receiving B has slope2/3, and its parent receives F with slope≥2 (indeed ≥3 except any irrelevant weak F duplicate not present). For a3 all slopes≥1. Only one B exists, so at most one weak slope<1 per cycle, and for every cycle recipient i, deletion slope s_i times product of the other diagonal/weight ratios exceeds 1. This follows from strict affine intercepts and compensation if s_i itself is weak or if weak edge occurs among the other factors. Hence cutting at an attached recipient and retaining an attached child pays cycle cancellation. At any branch retain a weak B-child edge if necessary; all other discarded slopes≥1. Bare cycle with strong row cuts there to exact leaf D. Only bare all-weak cycles remain. Rank budget: use prime p|D not dividing 2 or3 if available; otherwise D≥8 guarantees a repeated prime unless D=6, excluded here. Then every weak leaf diagonal divisible by p and every component either contains unit h or is an all-equal-nonunit weak component; divide its congruences by p, valid mod p because p²|D, giving all-ones kernel. This gives total max(1,leaf count)≤2 from cyclic augmented quotient, as in prior generic result. All nonbare-weak cases reduce to one/two-path arithmetic comparisons (not feasible modified graph assertions). Bare weak factor ≥ product unit affine costs plus sign `(-1)^(length−1)` by monotonicity in positive weights, all weak-to-weak slopes≥1. Remainder must be one path after cutting at strong row or attachment.

## Exact normalized comparison

Normalize by D, write s0=1/D, H(O)=s0,H(E)=2s0,H(F)=3s0,H(B)=1−a s0. Ordinary cost `2−H(child)`, E or F cost `(2−H(child))/m`, leaf `1/gcd(D,h)`; B costs `1+g_child/D`. All factors affine in s0 for fixed residue case modulo3 and parity. Compress ordinary runs and scale motif product by `2^(4−K−R)`, K special count and R ordinary runs. Endpoints s0=0,1/20 suffice by log concavity. Exact minima are 157181661/1024000000 (a1),3210996789/40960000000 (a2),2237967459/40960000000 (a3) >.0546. Pure weak-cycle normalized factors use lower s0 endpoint for positive diagonal product (all decreasing in s0), subtract at most `(1/20)^length` for even cycles, ignore positive odd correction. The exact single-path remainder motif comparison times that factor has minimum at least 7/72>.097. Thus overall scaled ratio to explicit prior ref `R1=D(D−3)(D−2)^2(2D−7)^(D−5)` is at least `2237967459/40960000000 · (1+6/(2D−7))^(D−5)`. The degree-eight binomial lower at D151 exceeds 1 after multiplying by this constant; every individual binomial term is nondecreasing thereafter. Exact count-state DP through D200 gives no undershoot in scope: 192 a1 cases,96 a2,129 a3 after excluding D7; the D7 relaxation indeed undershoots and is not claimed. All comparisons exact Fraction; displayed ratios in receipts only are rounded. Pure cycle/path lower factors here are necessary comparisons and need not be achieved by a primitive matrix.

## Appendix: exact executable source and receipts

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

### `math-radio-three-slack-extra23-small/probe.py`

```python
import sys,itertools,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'EFB'),(2,'EEFB'),(3,'EFFB')):
 for t in (1,2):
  best=None
  for R,bs in motifs(label):
   for s in (F(0),F(1,20)):
    for gE,gF in itertools.product((1,2),(1,3)):
     if a==2 and gE!=1:continue
     if a==3 and gF!=1:continue
     H={'O':s,'E':2*s,'F':3*s,'B':1-a*s}
     def c(i,j):
      if j=='0':return F(1,{'E':gE,'F':gF}.get(i,1))
      if i=='O':return 2-H[j]
      if i=='E':return (2-H[j])/2
      if i=='F':return (2-H[j])/3
      if j=='O':return 1+s if a==1 else (3+s)/2 if a==2 else (5+s)/3 if t==1 else (4+s)/3
      if j=='E':return 1+2*s if a==1 else 1+s if a==2 else (4+2*s)/3 if t==1 else (5+2*s)/3
      return 1+3*s if a==1 else (3+3*s)/2 if a==2 else 1+s
     z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R)
     if best is None or z<best[0]:best=(z,R,bs,s,gE,gF)
  print(a,t,best,float(best[0]))

```

### `math-radio-three-slack-extra23-small/pure.py`

```python
import sys,itertools,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'EF'),(2,'EEF'),(3,'EFF')):
 for n in range(2,len(label)+1):
  for cyc in sorted(set(''.join(x) for x in itertools.permutations(label,n))):
   rem=list(label)
   for x in cyc:rem.remove(x)
   rem='B'+''.join(rem);best=None
   for R,bs in motifs(rem,1):
    for s in (F(0),F(1,20)):
     for t in (1,2):
      for gE,gF in itertools.product((1,2),(1,3)):
       if a==2 and gE!=1:continue
       if a==3 and gF!=1:continue
       H={'O':s,'E':2*s,'F':3*s,'B':1-a*s}
       def c(i,j):
        if j=='0':return F(1,{'E':gE,'F':gF}.get(i,1))
        if i=='O':return 2-H[j]
        if i=='E':return (2-H[j])/2
        if i=='F':return (2-H[j])/3
        if j=='O':return 1+s if a==1 else (3+s)/2 if a==2 else (5+s)/3 if t==1 else (4+s)/3
        if j=='E':return 1+2*s if a==1 else 1+s if a==2 else (4+2*s)/3 if t==1 else (5+2*s)/3
        return 1+3*s if a==1 else (3+3*s)/2 if a==2 else 1+s
       z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(3-len(label)-R)
       if best is None or z<best[0]:best=(z,R,bs,s,gE,gF)
   s=F(1,20);M={'E':2,'F':3};C=math.prod(F(2-M[j]*s,M[i]) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   print(a,cyc,rem,best[0],C,best[0]*C,float(best[0]*C))

```

### `math-radio-three-slack-extra23-small/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,3)),(2,(2,2,3)),(3,(2,3,3))):
 rows=[];bad=[]
 for D in range(9 if a in (1,2) else 7,201):
  if math.gcd(a,D)!=1:continue
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-2-len(label));vals=(1,2,3,B);cnt=tuple(h.count(i) for i in vals)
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

### `math-radio-three-slack-extra23-small/finite_log.txt`

```text
{'a': 1, 'cases': 192, 'min': (2.417031288985781, 9, '93636000', 38740086), 'bad': []}
{'a': 2, 'cases': 96, 'min': (1.3293672089421795, 9, '51499800', 38740086), 'bad': []}
{'a': 3, 'cases': 130, 'min': (0.9079365079365079, 7, '280280/9', 34300), 'bad': [(7, 0.9079365079365079, 1.4857142857142858)]}
[
  {
    "a": 1,
    "cases": 192,
    "min": [
      2.417031288985781,
      9,
      "93636000",
      38740086
    ],
    "bad": []
  },
  {
    "a": 2,
    "cases": 96,
    "min": [
      1.3293672089421795,
      9,
      "51499800",
      38740086
    ],
    "bad": []
  },
  {
    "a": 3,
    "cases": 130,
    "min": [
      0.9079365079365079,
      7,
      "280280/9",
      34300
    ],
    "bad": [
      [
        7,
        0.9079365079365079,
        1.4857142857142858
      ]
    ]
  }
]

```

### `probe_log.txt`

```text
1 1 (Fraction(157181661, 1024000000), 5, (('O', 'F', 'O', 'B', 'O'), ('O', 'E', 'O')), Fraction(1, 20), 1, 1) 0.1534977158203125
1 2 (Fraction(157181661, 1024000000), 5, (('O', 'F', 'O', 'B', 'O'), ('O', 'E', 'O')), Fraction(1, 20), 1, 1) 0.1534977158203125
2 1 (Fraction(3210996789, 40960000000), 5, (('O', 'B', 'E', 'O', 'E', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), 1, 1) 0.07839347629394532
2 2 (Fraction(3210996789, 40960000000), 5, (('O', 'B', 'E', 'O', 'E', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), 1, 1) 0.07839347629394532
3 1 (Fraction(2237967459, 40960000000), 5, (('O', 'E', 'O'), ('O', 'B', 'F', 'O', 'F', 'O')), Fraction(1, 20), 1, 1) 0.054637877416992185
3 2 (Fraction(2237967459, 40960000000), 5, (('O', 'E', 'O'), ('O', 'B', 'F', 'O', 'F', 'O')), Fraction(1, 20), 1, 1) 0.054637877416992185

```

### `pure_log.txt`

```text
1 EF B 1/2 7/12 7/24 0.2916666666666667
1 FE B 1/2 7/12 7/24 0.2916666666666667
2 EE BF 1/4 9/10 9/40 0.225
2 EF BE 1/4 7/12 7/48 0.14583333333333334
2 FE BE 1/4 7/12 7/48 0.14583333333333334
2 EEF B 3/8 13357/24000 13357/64000 0.208703125
2 EFE B 3/8 13357/24000 13357/64000 0.208703125
2 FEE B 3/8 13357/24000 13357/64000 0.208703125
3 EF BF 1/6 7/12 7/72 0.09722222222222222
3 FE BF 1/6 7/12 7/72 0.09722222222222222
3 FF BE 1/3 17/45 17/135 0.1259259259259259
3 EFF B 1/3 26011/72000 26011/216000 0.12042129629629629
3 FEF B 1/3 26011/72000 26011/216000 0.12042129629629629
3 FFE B 1/3 26011/72000 26011/216000 0.12042129629629629

```
