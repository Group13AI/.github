# Near-complement extra-two/three slack-three profiles: exact functional obstruction

**Group 13 mathematical research grid.** Scope odd D=d+3≥11 coprime3, s=D−1, profile `{2,3,a,b,1^(D−5)}` where a=(D−3)/2, b=(D+3)/2. Primitive integral residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient, positive dual, nonnegative integral relation columns supported on at most two rows. Every weighted functional graph in this region exceeds the earlier minimum-denominator sparse reference. Combined with the generic and small-complement results this resolves the non-tiny extra-two/three top profile. No dense-matrix or live target claims.

## Necessary row inequalities and graph cuts

Label A=a,B=b,E2,F3,O1. All h roles units mod D, all pair sums≤D, so strict witness matching automatic. A inverse class admissible, with α_A(B)=1,α_A(F)=2,α_A(E)=4·3^(-1) modD, α_A(O)=2·3^(-1) modD and parent-safe. Therefore A and O rows strong, `B_i≥D+Σα_i(k)W_k`. E/F use strict affine `[D+Σ(D−k)W]/m`, m=2,3.

For class j=D−1 the fractional differences in numerator units are δ_B=3,δ_A=−3,δ_E=4−D,δ_F=6−D,δ_O=2−D. Ordinary rows cannot reject any positive fractional class; A row pays positive B difference by α_A(B)=1, E/F rows pay it by strictness because `(D−4)a≥6` and `(D−6)a≥9`. Hence only B row can reject the class, so primitive forces

`3 B_B≥D+3W_A+(D−4)W_E+(D−6)W_F+(D−2)W_O`.

B row congruence is `3(B_B−W_A+2W_F)+4W_E+2W_O≡0 modD`. All slopes≥1. If retaining child A and deleting others, with none deleted congruence upgrades B diag−W_A≥D. With only one F weight unit deleted congruence upgrades B diag−W_A≥D−2. With only one E or O unit deleted the affine class lower gives B diag−W_A≥(2D−4)/3 or (2D−2)/3. For at least two deleted weight units, subtraction of their weights gives B diag−W_A−Σdeleted ≥D/3+2(D−9)/3=D−6. Thus retaining A as unit, safe cost `min(D−5,(2D−4)/3)` pays all deleted weights. For retaining E,F,O directly use `(2D−2k)/3` and leaf D by congruence. A/O strong costs as before; E/F strict unary `(2D−k)/m`, leaf D.

All diagonal/weight ratios exceed1. Cyclic augmented quotient yields total max(1,leaf count)≤2 by mod-p rank defect, since all numerator roles units. At attached cycle recipient retain an attached child and cut cycle weight; diagonal reduction at least deleted weight pays negative cycle determinant term. Pure cycle with A/O cut there to leaf D. Split branches to one/two paths. Only bare cycles of B/E/F remain; their unary cost factors (none A-child) arise from actual affine slopes≥1, giving necessary cycle determinant lower `∏ c(i,j)+(-1)^(length−1)` by monotonicity in weights. Remaining component contains A and ordinary ones and has at most one leaf, so cuts to one path (even if another bare weak cycle, that would leave no place for A/O and violate rank budget). These reductions are bounds, not feasibility of modified graphs.

## Universal and finite comparisons

Normalized s0=1/D, H(A)=(1−3s0)/2,H(B)=(1+3s0)/2,H(E)=2s0,H(F)=3s0,H(O)=s0. For D≥13 B→A and B→E both `(2−4s0)/3`, B→F `(2−6s0)/3`, B→O `(2−2s0)/3`. All other normalized unary costs from preceding rows, leaf1. Fixed D mod3 yields affine factors. Exact endpoint enumeration (s0=0,1/20, both residue cases) over compressed O-run motifs gives min scaled `2^(−R) M=60081021/1024000000>.05867`. All weak cycle normalized unary factors decrease in s0, so use s0=1/20 to bound their determinant factor, subtract `(1/20)^length` for even sign and ignore positive correction for odd. Multiply by exact endpoint single-path remainder scaled minimum, giving every pure lower≥17/160>.106. Hence all cases D≥20 have ratio to explicit prior R1 at least `(60081021/1024000000)(1+6/(2D−7))^(D−5)`, using same ordinary power restoration as generic theorem. At D71 its degree-eight monotone binomial lower exceeds1. Finite count-state DP for all 64 admissible D11…201, including conservative B→A min formula at D11, verifies strict excess over optimized prior reference, weakest at D11 with exact comparison82598025510>81192375000 (ratio1.01731259), pure ratio there1.8989835. All integer/rational comparisons exact, printed ratios rounded. This completes declared scope.

## Appendix: complete exact verifier and receipt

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

### `math-radio-three-slack-extra23-near/test.py`

```python
import sys,math,itertools,functools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
label='ABEF'
for t in (1,2):
 best=None
 for R,bs in motifs(label):
  for s in (F(0),F(1,20)):
   H={'A':(1-3*s)/2,'B':(1+3*s)/2,'O':s,'E':2*s,'F':3*s}
   def c(i,j):
    if j=='0':return F(1)
    if i=='O':return 2-H[j]
    if i=='E':return (2-H[j])/2
    if i=='F':return (2-H[j])/3
    if i=='B':return {'A':(2-4*s)/3,'O':(2-2*s)/3,'E':(2-4*s)/3,'F':(2-6*s)/3}[j]
    return {'B':1+s,'E':(4+4*s)/3 if t==2 else (5+4*s)/3,'F':1+2*s,'O':(4+2*s)/3 if t==1 else (5+2*s)/3}[j]
   z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(-R)
   if best is None or z<best[0]:best=(z,R,bs,s)
 print('motif',t,best,float(best[0]),flush=True)
 # pure weak cyclic lower factor using monotonically increasing/decreasing affine endpoints separately; use independent min factor products
 for n in (2,3):
  for cyc in set(itertools.permutations('BEF',n)):
   rem=''.join(k for k in label if k not in cyc);m=None;C=None
   for R,bs in motifs(rem,1):
    for s in (F(0),F(1,20)):
     H={'A':(1-3*s)/2,'B':(1+3*s)/2,'O':s,'E':2*s,'F':3*s}
     z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(-R)
     if m is None or z<m:m=z
   s=F(1,20);H={'A':(1-3*s)/2,'B':(1+3*s)/2,'O':s,'E':2*s,'F':3*s}
   C=math.prod(min(c(i,j),c(i,j)) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   print('pure',t,cyc,m,C,m*C,float(m*C))
rows=[]
for D in range(11,202,2):
 if D%3==0:continue
 d=D-3;a=(D-3)//2;b=D-a;h=[a,b,2,3]+[1]*(D-5);vals=sorted(set(h));cnt=tuple(h.count(i) for i in vals)
 assert a>3 and math.gcd(a,D)==1
 ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 def c(i,k):
  if k is None:return F(D)
  if i in (2,3):return F(2*D-k,i)
  if i==b:return min(F(D-5),F(2*D-4,3)) if k==a else F(2*D-2*k,3)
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
 for k in (2,3):
  for cyc in itertools.permutations((b,2,3),k):
   rem=list(cnt)
   for i in cyc:rem[vals.index(i)]-=1
   C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)
   pure.append(C*dp(tuple(rem),None,0,1))
 val=min(z,*pure);rows.append((float(val/ref),D,float(z/ref),float(min(pure)/ref),str(val),ref))
print('finite',len(rows),min(rows),'bad',[r for r in rows if r[0]<=1])

```

### `math-radio-three-slack-extra23-near/test_log.txt`

```text
motif 1 (Fraction(60081021, 1024000000), 4, (('O',), ('O', 'A', 'F', 'O', 'B', 'E', 'O')), Fraction(1, 20)) 0.0586728720703125
pure 1 ('F', 'B') 638001/1280000 4/15 212667/1600000 0.132916875
pure 1 ('E', 'B') 1/4 17/40 17/160 0.10625
pure 1 ('B', 'F') 638001/1280000 4/15 212667/1600000 0.132916875
pure 1 ('B', 'E') 1/4 17/40 17/160 0.10625
pure 1 ('E', 'F') 310821/1280000 7/12 725249/5120000 0.1416501953125
pure 1 ('F', 'E') 310821/1280000 7/12 725249/5120000 0.1416501953125
pure 1 ('F', 'B', 'E') 1/2 2109/8000 2109/16000 0.1318125
pure 1 ('E', 'F', 'B') 1/2 2109/8000 2109/16000 0.1318125
pure 1 ('B', 'F', 'E') 1/2 6137/24000 6137/48000 0.12785416666666666
pure 1 ('F', 'E', 'B') 1/2 6137/24000 6137/48000 0.12785416666666666
pure 1 ('B', 'E', 'F') 1/2 2109/8000 2109/16000 0.1318125
pure 1 ('E', 'B', 'F') 1/2 6137/24000 6137/48000 0.12785416666666666
motif 2 (Fraction(60081021, 1024000000), 4, (('O',), ('O', 'A', 'F', 'O', 'B', 'E', 'O')), Fraction(1, 20)) 0.0586728720703125
pure 2 ('F', 'B') 1/2 4/15 2/15 0.13333333333333333
pure 2 ('E', 'B') 1/4 17/40 17/160 0.10625
pure 2 ('B', 'F') 1/2 4/15 2/15 0.13333333333333333
pure 2 ('B', 'E') 1/4 17/40 17/160 0.10625
pure 2 ('E', 'F') 1/4 7/12 7/48 0.14583333333333334
pure 2 ('F', 'E') 1/4 7/12 7/48 0.14583333333333334
pure 2 ('F', 'B', 'E') 5/8 2109/8000 2109/12800 0.164765625
pure 2 ('E', 'F', 'B') 5/8 2109/8000 2109/12800 0.164765625
pure 2 ('B', 'F', 'E') 5/8 6137/24000 6137/38400 0.15981770833333334
pure 2 ('F', 'E', 'B') 5/8 6137/24000 6137/38400 0.15981770833333334
pure 2 ('B', 'E', 'F') 5/8 2109/8000 2109/12800 0.164765625
pure 2 ('E', 'B', 'F') 5/8 6137/24000 6137/38400 0.15981770833333334
finite 64 (1.0173125925925925, 11, 1.0173125925925925, 1.8989835061728395, '82598025510', 81192375000) bad []

```
