# Eleven slack-six additional parametric families: broad exact weighted obstruction

**Reproduction note:** Run embedded verifiers with assertions enabled (not `python -O`). The independent replay scope is the one described in the manuscript; no universal support or peer-review claim.

**Group 13 mathematical research grid.** Scope D=d+6,s=D−4, top H=2D, special high B=D−a and one of eleven noncomplementary profile lists from carry classification; a∈{2,…,6}, gcd(a,D)=1. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. All D≥100 and all finite valid D9…100 except fourteen explicitly listed residuals are excluded from strict improvement. D8 support4 handled previously; the fourteen tiny residuals separate. No private target or wider support claim.

## Shared inverse, compensation and rank

For D≥100, weak extra roles h≤12 have pairwise sum≤D, hence strict witness sets disjoint. B may overlap weak h>a. Signed inverse B class λ_B=−1/D, g_k=k a^−1 modD, upper-safe since g_k≤[(a−1)D+k]/a≤D−k for D≥(a+1)k, and parent-safe a g_k≥k. Also max((D−k)/g_k)≤D−a, since g=1 iff k=a, otherwise g≥2. Signed class shared positivity and negative alternate row gives exclusive strict B witness: row B weight W≥D+Σg W_k ⇒ x≤aW/D+(D−a)(W−D)/D<W, not another weak/O strict row. Thus match. B/O strong, weak h strict lower `[D+Σ(D−k)W]/h`, leaf D/gcd(D,h). Only one subunit cycle entry possible (weak h receives B, slope a/h). Next parent receives h with slope≥h/a: B by g_h≥h/a, O or weak by D≥h(1+k/a). For these actual lists all products bounded well within100 (even coarse h≤12, a≥2, k≤12 gives84). Strict positive intercepts then pay negative cycle cut, branching to paths, and unit lower factor for bare pure weak cycles; as previously proved. Rank budget≤2: lcm of weak extras≤24<D, choose p|D with larger exponent than any numerator; each leaf zero, each component right kernel after divide min exponent. Finite scripts test actual inverse/matching and even-cycle slopes including ordinary run extensions (true slope D−1), and general rank budget `2+min_p #{h_i : p^v_p(D)|h_i}` with exact path DP and pure-cycle remainder.

## Universal corner test

Write s0=1/D,H(B)=1−a s0,H(O)=s0,H(h)=h s0. Normalized B unary 1+(u_k+k s0)/a, u_k=−k(D mod a)^−1 mod a; O 2−H(k), weak (2−H(k))/h. Leaf relaxed1/h for weak roles (explicit correct index i, not target sentinel). All positive affine, endpoint s0=0,1/100 exact. Compressed ordinary-run cost scale `2^(4−K−R) M`. Pure weak cycles decreasing unary product at s0=1/100 minus s0^length for even sign, times independent single-path remainder.
Exact minimum across eleven path families 2664428285787914349/128000000000000000000≈0.0208158460, pure 323433/8000000≈0.0404291250. If K2,R1 gives positive exponent in Q/D, replacement by2 loses at most 199/200; otherwise safe. Ratio to earlier explicit R1 at least `2664428285787914349/128000000000000000000*(199/200)*[1+12/(2D−13)]^(D−8)`. At D100 degree-eight binomial lower >5.675770, monotone thereafter. All D≥100 excluded.

## Finite checks and exact residual scope

Primary finite path DP and independent complementary multiset partition one-path DP agree all 546 profiles through D100, per-family minima and counts (below). No under-bound cases; smallest ratio 1.890625. Fourteen residual configurations failed inverse or nonoverlap prerequisites; not determinant counterexamples.
- D9, a2, extras (4, 5): inverse
- D11, a2, extras (4, 5): inverse
- D13, a2, extras (4, 5): inverse
- D9, a2, extras (8,): inverse
- D11, a2, extras (8,): inverse
- D10, a3, extras (6, 4): inverse
- D13, a3, extras (6, 4): inverse
- D10, a3, extras (9,): inverse
- D11, a3, extras (9,): inverse
- D9, a4, extras (8, 3): matching-overlap
- D11, a4, extras (8, 3): inverse
- D9, a4, extras (8, 2, 2): matching-overlap
- D11, a5, extras (10, 2): matching-overlap
- D13, a6, extras (12,): inverse

These are the sole remaining parametric cases (plus D8 already covered by prior support4 result).

## Appendix: exact sources and receipts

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

### `math-radio-six-slack-parametric/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,lab,ext in [(2, 'BEF', {'E': 4, 'F': 5}), (2, 'BEFF', {'E': 4, 'F': 3}), (2, 'BEF', {'E': 6, 'F': 3}), (2, 'BF', {'F': 8}), (3, 'BEF', {'E': 6, 'F': 4}), (3, 'BEEEF', {'E': 2, 'F': 6}), (3, 'BF', {'F': 9}), (4, 'BEF', {'E': 8, 'F': 3}), (4, 'BEEF', {'E': 2, 'F': 8}), (5, 'BEF', {'E': 2, 'F': 10}), (6, 'BF', {'F': 12})]:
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
   for s in (F(0),F(1,100)):
    z=math.prod(c(i,j,s,t) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R)
    if best is None or z<best[0]:best=(z,t,R,bs,s)
  for n in range(2,len(lab)):
   for cyc in set(itertools.permutations(lab[1:],n)):
    rem=list(lab)
    for k in cyc:rem.remove(k)
    rem=''.join(rem);s=F(1,100);C=math.prod(c(i,j,s,t) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
    z=min(math.prod(c(i,j,s,t) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R) for R,bs in motifs(rem,1) for s in (F(0),F(1,100)))*C
    if pure is None or z<pure[0]:pure=(z,t,cyc,rem)
 print(a,ext,best,float(best[0]),'pure',pure,float(pure[0]) if pure else None,flush=True)

```

### `math-radio-six-slack-parametric/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];res=[]
for a,ext in ((2,(4,5)),(2,(4,3,3)),(2,(6,3)),(2,(8,)),(3,(6,4)),(3,(6,2,2,2)),(3,(9,)),(4,(8,3)),(4,(8,2,2)),(5,(10,2)),(6,(12,))):
 rows=[]
 for D in range(9,101):
  B=D-a;d=D-6;O=D-5-len(ext)
  if math.gcd(a,D)!=1 or 2*a>=D or max(ext)>=D or O<0:continue
  h=[B,*ext]+[1]*O;vals=sorted(set(h));cnt=tuple(h.count(i) for i in vals)
  if B in ext or any(i+j>D for i,j in itertools.combinations(ext,2)) or max(ext)+1>D:res.append((D,a,ext,'matching-overlap'));continue
  g={k:k*pow(a,-1,D)%D for k in vals if k!=B}
  if any(v>D-k or a*v<k or F(D-k,v)>B for k,v in g.items()):res.append((D,a,ext,'inverse'));continue
  def sl(i,k):return F(D-k,i) if i in ext else F(D-k) if i==1 else F(g[k])
  sp=[B,*ext];bad=False
  for n in range(1,len(sp)+1):
   if bad:break
   for q in set(itertools.permutations(sp,n)):
    if bad:break
    for bits in itertools.product((0,1),repeat=n):
     seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)));r=sum(bits)
     if len(seq)<2 or r>O:continue
     z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]));
     if len(seq)%2==0 and z<1 or len(seq)%2==1 and 0<r<O and z*(D-1)<1:bad=True;break
  if bad:res.append((D,a,ext,'cycle'));continue
  ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  def c(i,k):return F(D,math.gcd(i,D)) if k is None else sl(i,k)+F(D,i if i in ext else 1)
  primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
  def pe(p):
   q=p
   while D%(q*p)==0:q*=p
   return q
  blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
  @functools.lru_cache(None)
  def dp(rem,last,n,blocks):
   if not any(rem):return c(last,None)
   z=[]
   for i,v in enumerate(vals):
    if rem[i]:
     q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1))
     if last is not None and n<blocks:z.append(c(last,None)*dp(q,v,n+1,blocks))
   return min(z)
  z=dp(cnt,None,0,blocks);pure=[]
  for n in range(2,len(ext)+1):
   for cyc in set(itertools.permutations(ext,n)):
    rem=list(cnt)
    for k in cyc:rem[vals.index(k)]-=1
    C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append(C*dp(tuple(rem),None,0,blocks-1))
  v=min(z,*pure) if pure else z
  if v<=ref:res.append((D,a,ext,'bound'))
  rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
 out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows),'bad':[r for r in rows if r[0]<=1]});print(out[-1],flush=True)
print('residual',res);print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-parametric/finite_replay.py`

```python
import math,itertools,functools,json,ast
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-parametric');s=(p/'finite_log.txt').read_text();A=json.loads(s[s.index('[\n'):]);res=ast.literal_eval(next(q[9:] for q in s.splitlines() if q.startswith('residual ')));skip={(D,a,tuple(e)) for D,a,e,k in res};out=[]
for r in A:
 a=r['a'];ext=tuple(r['ext']);rows=[]
 for D in range(9,101):
  B=D-a;d=D-6;O=D-5-len(ext)
  if math.gcd(a,D)!=1 or 2*a>=D or max(ext)>=D or O<0 or (D,a,ext) in skip:continue
  h=[B,*ext]+[1]*O;V=sorted(set(h));cnt=tuple(h.count(v) for v in V);n=len(V)
  g={k:k*pow(a,-1,D)%D for k in V if k!=B};assert all(v<=D-k and a*v>=k and F(D-k,v)<=B for k,v in g.items());assert B not in ext and all(x+y<=D for x,y in itertools.combinations(ext,2))
  def sl(i,k):return F(D-k,i) if i in ext else F(D-k) if i==1 else F(g[k])
  C={(i,k):sl(V[i],V[k])+F(D,V[i] if V[i] in ext else 1) for i in range(n) for k in range(n) if not(i==k and cnt[i]==1)};L=[F(D,math.gcd(D,v)) for v in V]
  def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
  @functools.lru_cache(None)
  def chain(q,last):
   if sum(q)==1:return F(1)
   z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
  @functools.lru_cache(None)
  def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
  primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
  def pe(p):
   q=p
   while D%(q*p)==0:q*=p
   return q
  blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
  @functools.lru_cache(None)
  def split(q,blocks):
   if blocks==1 or not any(q):return one(q)
   return min(one(z)*split(tuple(x-y for x,y in zip(q,z)),blocks-1) for z in itertools.product(*(range(v+1) for v in q)))
  z=split(cnt,blocks);pure=[]
  for m in range(2,len(ext)+1):
   for cyc in set(itertools.permutations(ext,m)):
    I=[V.index(v) for v in cyc];q=tuple(cnt[i]-I.count(i) for i in range(n));pure.append((math.prod(C[i,k] for i,k in zip(I,I[1:]+I[:1]))+(-1)**(m-1))*split(q,blocks-1))
  v=min(z,*pure) if pure else z;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);assert v>ref;rows.append((v/F(ref),D,v,ref))
 q=min(rows);assert len(rows)==r['profiles'] and q[1]==r['min'][1] and q[2]==F(r['min'][2]);out.append(dict(a=a,ext=ext,count=len(rows),minimum_D=q[1],minimum=str(q[2]),reference=q[3],ratio=str(q[0])))
 print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-parametric/probe_log.txt`

```text
2 {'E': 4, 'F': 5} (Fraction(1, 20), 1, 2, (('F', 'O', 'B', 'E'), ('O',)), Fraction(0, 1)) 0.05 pure (Fraction(573, 4000), 1, ('F', 'E'), 'B') 0.14325
2 {'E': 4, 'F': 3} (Fraction(88387230144799, 3200000000000000), 1, 5, (('O', 'F', 'O', 'B', 'E', 'O', 'F', 'O'), ('O',)), Fraction(1, 100)) 0.027621009420249688 pure (Fraction(97, 1800), 1, ('F', 'F'), 'BE') 0.05388888888888889
2 {'E': 6, 'F': 3} (Fraction(1, 18), 1, 2, (('F', 'O', 'B', 'E'), ('O',)), Fraction(0, 1)) 0.05555555555555555 pure (Fraction(191, 1200), 1, ('F', 'E'), 'B') 0.15916666666666668
2 {'F': 8} (Fraction(1, 8), 1, 2, (('O',), ('O', 'B', 'F')), Fraction(0, 1)) 0.125 pure None None
3 {'E': 6, 'F': 4} (Fraction(1, 24), 1, 2, (('F', 'O', 'B', 'E'), ('O',)), Fraction(0, 1)) 0.041666666666666664 pure (Fraction(19, 180), 2, ('F', 'E'), 'B') 0.10555555555555556
3 {'E': 2, 'F': 6} (Fraction(2664428285787914349, 128000000000000000000), 1, 6, (('O',), ('O', 'E', 'O', 'E', 'O', 'B', 'F', 'O', 'E', 'O')), Fraction(1, 100)) 0.02081584598271808 pure (Fraction(323433, 8000000), 1, ('E', 'E', 'E'), 'BF') 0.040429125
3 {'F': 9} (Fraction(1, 9), 1, 2, (('O',), ('O', 'B', 'F')), Fraction(0, 1)) 0.1111111111111111 pure None None
4 {'E': 8, 'F': 3} (Fraction(1, 24), 1, 2, (('F', 'O', 'B', 'E'), ('O',)), Fraction(0, 1)) 0.041666666666666664 pure (Fraction(63, 640), 3, ('F', 'E'), 'B') 0.0984375
4 {'E': 2, 'F': 8} (Fraction(1, 32), 1, 3, (('E', 'O', 'E', 'O'), ('O', 'B', 'F')), Fraction(0, 1)) 0.03125 pure (Fraction(49, 800), 1, ('E', 'E'), 'BF') 0.06125
5 {'E': 2, 'F': 10} (Fraction(1, 20), 1, 3, (('O', 'E', 'O', 'B', 'F'), ('O',)), Fraction(0, 1)) 0.05 pure (Fraction(141, 1250), 4, ('F', 'E'), 'B') 0.1128
6 {'F': 12} (Fraction(1, 12), 1, 2, (('O',), ('O', 'B', 'F')), Fraction(0, 1)) 0.08333333333333333 pure None None

```

### `math-radio-six-slack-parametric/finite_log.txt`

```text
{'a': 2, 'ext': (4, 5), 'profiles': 43, 'min': (10.375643159995299, 15, '193391932240125/4', 4659757695450, 10.375643159995299, 23.583226570718725), 'bad': []}
{'a': 2, 'ext': (4, 3, 3), 'profiles': 46, 'min': (1.890625, 9, '16335/4', 2160, 1.890625, 3.529166666666667), 'bad': []}
{'a': 2, 'ext': (6, 3), 'profiles': 46, 'min': (3.85, 9, '8316', 2160, 3.85, 5.775), 'bad': []}
{'a': 2, 'ext': (8,), 'profiles': 44, 'min': (23.812402464399504, 13, '44560546875', 1871316720, 23.812402464399504, None), 'bad': []}
{'a': 3, 'ext': (6, 4), 'profiles': 59, 'min': (4.888888888888889, 11, '6403320', 1309770, 4.888888888888889, 8.555555555555555), 'bad': []}
{'a': 3, 'ext': (6, 2, 2, 2), 'profiles': 61, 'min': (1.95, 10, '95550', 49000, 1.95, 3.342857142857143), 'bad': []}
{'a': 3, 'ext': (9,), 'profiles': 59, 'min': (18.558288, 14, '1917734609196', 103335750000, 18.558288, None), 'bad': []}
{'a': 4, 'ext': (8, 3), 'profiles': 44, 'min': (7.646427013568286, 13, '57235546875/4', 1871316720, 7.646427013568286, 17.241943265889272), 'bad': []}
{'a': 4, 'ext': (8, 2, 2), 'profiles': 45, 'min': (3.3950617283950617, 11, '4446750', 1309770, 3.3950617283950617, 6.111111111111111), 'bad': []}
{'a': 5, 'ext': (10, 2), 'profiles': 71, 'min': (6.5635290329505205, 12, '1695144528/5', 51653448, 6.5635290329505205, 11.763207877235997), 'bad': []}
{'a': 6, 'ext': (12,), 'profiles': 28, 'min': (19.416371943101534, 17, '342774596466423990', 17653895252465472, 19.416371943101534, None), 'bad': []}
residual [(9, 2, (4, 5), 'inverse'), (11, 2, (4, 5), 'inverse'), (13, 2, (4, 5), 'inverse'), (9, 2, (8,), 'inverse'), (11, 2, (8,), 'inverse'), (10, 3, (6, 4), 'inverse'), (13, 3, (6, 4), 'inverse'), (10, 3, (9,), 'inverse'), (11, 3, (9,), 'inverse'), (9, 4, (8, 3), 'matching-overlap'), (11, 4, (8, 3), 'inverse'), (9, 4, (8, 2, 2), 'matching-overlap'), (11, 5, (10, 2), 'matching-overlap'), (13, 6, (12,), 'inverse')]
[
  {
    "a": 2,
    "ext": [
      4,
      5
    ],
    "profiles": 43,
    "min": [
      10.375643159995299,
      15,
      "193391932240125/4",
      4659757695450,
      10.375643159995299,
      23.583226570718725
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      4,
      3,
      3
    ],
    "profiles": 46,
    "min": [
      1.890625,
      9,
      "16335/4",
      2160,
      1.890625,
      3.529166666666667
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      6,
      3
    ],
    "profiles": 46,
    "min": [
      3.85,
      9,
      "8316",
      2160,
      3.85,
      5.775
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      8
    ],
    "profiles": 44,
    "min": [
      23.812402464399504,
      13,
      "44560546875",
      1871316720,
      23.812402464399504,
      null
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      6,
      4
    ],
    "profiles": 59,
    "min": [
      4.888888888888889,
      11,
      "6403320",
      1309770,
      4.888888888888889,
      8.555555555555555
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      6,
      2,
      2,
      2
    ],
    "profiles": 61,
    "min": [
      1.95,
      10,
      "95550",
      49000,
      1.95,
      3.342857142857143
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      9
    ],
    "profiles": 59,
    "min": [
      18.558288,
      14,
      "1917734609196",
      103335750000,
      18.558288,
      null
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      8,
      3
    ],
    "profiles": 44,
    "min": [
      7.646427013568286,
      13,
      "57235546875/4",
      1871316720,
      7.646427013568286,
      17.241943265889272
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      8,
      2,
      2
    ],
    "profiles": 45,
    "min": [
      3.3950617283950617,
      11,
      "4446750",
      1309770,
      3.3950617283950617,
      6.111111111111111
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      10,
      2
    ],
    "profiles": 71,
    "min": [
      6.5635290329505205,
      12,
      "1695144528/5",
      51653448,
      6.5635290329505205,
      11.763207877235997
    ],
    "bad": []
  },
  {
    "a": 6,
    "ext": [
      12
    ],
    "profiles": 28,
    "min": [
      19.416371943101534,
      17,
      "342774596466423990",
      17653895252465472,
      19.416371943101534,
      null
    ],
    "bad": []
  }
]

```

### `math-radio-six-slack-parametric/finite_replay_log.txt`

```text
{'a': 2, 'ext': (4, 5), 'count': 43, 'minimum_D': 15, 'minimum': '193391932240125/4', 'reference': 4659757695450, 'ratio': '2974116605/286644072'}
{'a': 2, 'ext': (4, 3, 3), 'count': 46, 'minimum_D': 9, 'minimum': '16335/4', 'reference': 2160, 'ratio': '121/64'}
{'a': 2, 'ext': (6, 3), 'count': 46, 'minimum_D': 9, 'minimum': '8316', 'reference': 2160, 'ratio': '77/20'}
{'a': 2, 'ext': (8,), 'count': 44, 'minimum_D': 13, 'minimum': '44560546875', 'reference': 1871316720, 'ratio': '5859375/246064'}
{'a': 3, 'ext': (6, 4), 'count': 59, 'minimum_D': 11, 'minimum': '6403320', 'reference': 1309770, 'ratio': '44/9'}
{'a': 3, 'ext': (6, 2, 2, 2), 'count': 61, 'minimum_D': 10, 'minimum': '95550', 'reference': 49000, 'ratio': '39/20'}
{'a': 3, 'ext': (9,), 'count': 59, 'minimum_D': 14, 'minimum': '1917734609196', 'reference': 103335750000, 'ratio': '1159893/62500'}
{'a': 4, 'ext': (8, 3), 'count': 44, 'minimum_D': 13, 'minimum': '57235546875/4', 'reference': 1871316720, 'ratio': '22578125/2952768'}
{'a': 4, 'ext': (8, 2, 2), 'count': 45, 'minimum_D': 11, 'minimum': '4446750', 'reference': 1309770, 'ratio': '275/81'}
{'a': 5, 'ext': (10, 2), 'count': 71, 'minimum_D': 12, 'minimum': '1695144528/5', 'reference': 51653448, 'ratio': '305762/46585'}
{'a': 6, 'ext': (12,), 'count': 28, 'minimum_D': 17, 'minimum': '342774596466423990', 'reference': 17653895252465472, 'ratio': '419071612355/21583414944'}
[
  {
    "a": 2,
    "ext": [
      4,
      5
    ],
    "count": 43,
    "minimum_D": 15,
    "minimum": "193391932240125/4",
    "reference": 4659757695450,
    "ratio": "2974116605/286644072"
  },
  {
    "a": 2,
    "ext": [
      4,
      3,
      3
    ],
    "count": 46,
    "minimum_D": 9,
    "minimum": "16335/4",
    "reference": 2160,
    "ratio": "121/64"
  },
  {
    "a": 2,
    "ext": [
      6,
      3
    ],
    "count": 46,
    "minimum_D": 9,
    "minimum": "8316",
    "reference": 2160,
    "ratio": "77/20"
  },
  {
    "a": 2,
    "ext": [
      8
    ],
    "count": 44,
    "minimum_D": 13,
    "minimum": "44560546875",
    "reference": 1871316720,
    "ratio": "5859375/246064"
  },
  {
    "a": 3,
    "ext": [
      6,
      4
    ],
    "count": 59,
    "minimum_D": 11,
    "minimum": "6403320",
    "reference": 1309770,
    "ratio": "44/9"
  },
  {
    "a": 3,
    "ext": [
      6,
      2,
      2,
      2
    ],
    "count": 61,
    "minimum_D": 10,
    "minimum": "95550",
    "reference": 49000,
    "ratio": "39/20"
  },
  {
    "a": 3,
    "ext": [
      9
    ],
    "count": 59,
    "minimum_D": 14,
    "minimum": "1917734609196",
    "reference": 103335750000,
    "ratio": "1159893/62500"
  },
  {
    "a": 4,
    "ext": [
      8,
      3
    ],
    "count": 44,
    "minimum_D": 13,
    "minimum": "57235546875/4",
    "reference": 1871316720,
    "ratio": "22578125/2952768"
  },
  {
    "a": 4,
    "ext": [
      8,
      2,
      2
    ],
    "count": 45,
    "minimum_D": 11,
    "minimum": "4446750",
    "reference": 1309770,
    "ratio": "275/81"
  },
  {
    "a": 5,
    "ext": [
      10,
      2
    ],
    "count": 71,
    "minimum_D": 12,
    "minimum": "1695144528/5",
    "reference": 51653448,
    "ratio": "305762/46585"
  },
  {
    "a": 6,
    "ext": [
      12
    ],
    "count": 28,
    "minimum_D": 17,
    "minimum": "342774596466423990",
    "reference": 17653895252465472,
    "ratio": "419071612355/21583414944"
  }
]

```
