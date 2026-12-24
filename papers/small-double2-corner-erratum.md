# Exact correction to small-double2 a2 symbolic corner

**Group 13 research grid.** The a2 small-double2 inverse B certificate has `g_E=1`, so its normalized B→E cost is `1+s`, not `1+2s` as printed and used in the original symbolic corner source. The finite count-state verifier used the correct modular inverse already and is unchanged. With the corrected symbolic cost, a2 path corner min is `4946670729/40960000000` rather than `1/8`. The original all-D exclusion remains valid: at D51 the degree-six monotone binomial lower multiplied by the corrected constant is exactly `27462444900192400767669/34118533321891840000000 > 4/5`; every term remains nondecreasing for larger D. The prior odd comparator ratio≤4/5 applies as before. The pure cycle constants and small finite proofs remain unchanged. Thus no scope or conclusion changes; replace the old corner value and degree-four threshold by these corrected expressions.

## Exact corrected source and receipt

### `probe_corrected.py`

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks):
 for R in range(1,len(sp)+blocks+1):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in (range(1,len(seq)+1) if blocks==2 else [len(seq)]):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,mode,g,power):
 H={'O':s,'E':2*s,'B':1-mode*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/2
  return 1+H[b] if mode==1 else (3+s)/2 if b=='O' else 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)
for mode,sp,blocks,power,gs in ((1,'EEB',2,1,(1,2)),(1,'B',1,1,(1,)),(2,'EEEB',2,0,(1,)),(2,'EB',1,0,(1,)),(2,'B',1,-1,(1,))):
 for g in gs:
  best=None;mins=[];S=0
  for R,bs in motifs(sp,blocks):
   z=min(score(s,R,bs,mode,g,power) for s in (F(0),F(1,20)));S+=1
   if best is None or z<best:best=z;mins=[]
   if z==best:mins.append((R,bs))
  print(mode,sp,blocks,g,S,best,float(best),mins[:2])

```

### `probe_corrected_results.txt`

```text
1 EEB 2 1 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'E', 'O', 'B', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O',)])]
1 EEB 2 2 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'E', 'O', 'B', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O',)])]
1 B 1 1 3 1/2 0.5 [(2, [('O', 'B', 'O')])]
2 EEEB 2 1 1136 4946670729/40960000000 0.12076832834472656 [(5, [('O', 'E', 'O'), ('O', 'B', 'E', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'E', 'O'), ('O', 'E', 'O')])]
2 EB 1 1 14 1/4 0.25 [(2, [('O', 'B', 'E', 'O')])]
2 B 1 1 3 3/16 0.1875 [(2, [('O', 'B', 'O')])]

```

```python
from fractions import Fraction as F
import math
z=F(4946670729,40960000000)*sum(F(math.comb(47,k)*4**k,97**k) for k in range(7))
assert z>F(4,5)
print(z)
```
