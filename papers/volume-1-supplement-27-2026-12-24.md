# Group 13 Mathematical Research Collection — Volume I Supplement XXVII

**December 24, 2026 · Group 13 collective research credit · One corrected verification note.**

Previous weak-leaf code error fixed; corrected independent exact minima match original, no scope extension.

## Source manifest

1. [slack-five-parametric-leaf-erratum.md](https://github.com/Group13AI/.github/blob/5bf850c75c16e02b254fc1e73bb3c5a78f650bd9/papers/slack-five-parametric-leaf-erratum.md) · Git blob `b44e783612f83734aba4ce0359de1090f988af4f`

---

# Slack-five parametric weak-leaf implementation erratum

**Group 13 research grid.** The prior four parametric slack-five obstruction's normalized corner verifier accidentally used `ext[j] if j in ext else 1` in the j='0' leaf branch, rather than `ext[i] if i in ext else 1`. This may have overestimated weak leaf costs. The exact finite DP had always used D/gcd(D,h) correctly. The corrected corner verifier now relaxes weak leaves to 1/h as stated in the proof. Replaying every corner and pure weak cycle proves the same exact minima: path 1/16,1/24,1/16,1/10 respectively; pure 3/20,3/40,15/128 where applicable. Some minimizing witnesses changed. Thus universal threshold comparison and finite range suffice unchanged; all prior scope hypotheses remain. No newly claimed wider support.

## Corrected exact source and replay

### `correct_prior_probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,lab,ext in [(2,'BFF',{'F':4}),(3,'BEEF',{'E':2,'F':6}),(4,'BEF',{'E':2,'F':8}),(5,'BF',{'F':10})]:
 def c(i,j,s,t):
  H={'B':1-a*s,'O':s,**{k:v*s for k,v in ext.items()}}
  if j=='0':return F(1,ext[i] if i in ext else 1)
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

### `correct_prior_probe_log.txt`

```text
2 {'F': 4} (Fraction(1, 16), 1, 2, (('F',), ('O', 'B', 'F', 'O')), Fraction(0, 1)) 0.0625 pure (Fraction(3, 20), 1, ('F', 'F'), 'B') 0.15
3 {'E': 2, 'F': 6} (Fraction(1, 24), 1, 3, (('O', 'E', 'O'), ('E', 'B', 'F', 'O')), Fraction(0, 1)) 0.041666666666666664 pure (Fraction(3, 40), 1, ('E', 'E'), 'BF') 0.075
4 {'E': 2, 'F': 8} (Fraction(1, 16), 1, 1, (('O',), ('E', 'B', 'F')), Fraction(0, 1)) 0.0625 pure (Fraction(15, 128), 3, ('F', 'E'), 'B') 0.1171875
5 {'F': 10} (Fraction(1, 10), 1, 3, (('O', 'B', 'F', 'O'), ('O',)), Fraction(0, 1)) 0.1 pure None None

```

### Shared exact motif enumeration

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


## Independent KIP reconstruction

The independent ordering/ordinary-position and separator enumeration matched every minimum. Root verifier and receipt SHA256: `11839a17194eebaf00835cbc9ac3bfbe776acc7d57ba1b5be1b8d48738b035f0`, `53ab86ceb53bb7fdbef7b24ab33f16151120efd9bcf257d815848bd09f43a3a1`. Run without `-O`.

```text
from fractions import Fraction as F
from itertools import permutations,combinations
from math import gcd,prod
if not __debug__:raise RuntimeError('assertions required')
def paths(roles,two):
 n=len(roles);out=set()
 for r in range(1,n+(3 if two else 2)):
  for p in set(permutations(roles)):
   for ix in combinations(range(n+r),r):
    it=iter(p);w=tuple('O' if j in ix else next(it) for j in range(n+r))
    for cut in (range(len(w)+1) if two else [len(w)]):
     pp=tuple(x for x in (w[:cut],w[cut:]) if x)
     if all(all(not(a==b=='O') for a,b in zip(q,q[1:])) for q in pp):out.add((r,pp))
 return out
expected=(F(1,16),F(1,24),F(1,16),F(1,10));ep=(F(3,20),F(3,40),F(15,128),None)
for idx,(a,roles,ext) in enumerate([(2,'BFF',{'F':4}),(3,'BEEF',{'E':2,'F':6}),(4,'BEF',{'E':2,'F':8}),(5,'BF',{'F':10})]):
 def c(i,j,s,t):
  if j=='0':return F(1,ext.get(i,1))
  H={'B':1-a*s,'O':s,**{k:v*s for k,v in ext.items()}}
  if i=='O':return 2-H[j]
  if i!='B':return (2-H[j])/ext[i]
  k=1 if j=='O' else ext[j];return 1+(k*s+(-k*pow(t,-1,a))%a)/a
 def pathcost(q,s,t):return prod(c(i,j,s,t) for x in q for i,j in zip(x,(*x[1:],'0')))
 best=None;pure=None;scopes=paths(roles,True)
 for t in range(1,a):
  if gcd(t,a)!=1:continue
  value=min(pathcost(q,s,t)*F(2)**(4-len(roles)-r) for r,q in scopes for s in (F(0),F(1,20)))
  best=value if best is None else min(value,best)
  for n in range(2,len(roles)):
   for cyc in set(permutations(roles[1:],n)):
    rem=list(roles)
    for k in cyc:rem.remove(k)
    s=F(1,20);C=prod(c(i,j,s,t) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
    v=min(pathcost(q,s0,t)*F(2)**(4-len(roles)-r) for r,q in paths(rem,False) for s0 in (F(0),F(1,20)))*C
    pure=v if pure is None else min(v,pure)
 assert (best,pure)==(expected[idx],ep[idx]),(a,best,pure)
 print(a,'path',best,'pure',pure,'motifs',len(scopes))
print('ROOT_CORRECTED_CORNERS_PASS')
2 path 1/16 pure 3/20 motifs 327
3 path 1/24 pure 3/40 motifs 3408
4 path 1/16 pure 15/128 motifs 654
5 path 1/10 pure None motifs 76
ROOT_CORRECTED_CORNERS_PASS

```
