# Broad weighted obstruction for twelve slack-seven noncomplementary parameter families

**Group 13 mathematical research grid.** Scope D=d+7,s=D−5, top H=2D, high B=D−a and one of twelve additional noncomplementary carry-classified extra lists, gcd(a,D)=1. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. All D≥100 plus finite valid D10…100 except fifteen explicitly listed residual profiles excluded from strict improvement over preceding sparse reference. D9 support4 handled previously. No arbitrary support, private target, or global optimum claim.

## Shared inverse class and paid cuts

For D≥100 weak extra pair sums≤D; only B may overlap weak h>a. Signed inverse B λ_B=−1/D, g_k=k a^−1 modD upper-safe and parent-safe. If k multiple a, residue g=k/a; if not, g≤[(a−1)D+k]/a≤D−k because actual lists max `(a+1)k` over nonmultiples is20. Also a g≥k, max((D−k)/g)≤D−a because g=1 iff k=a, otherwise≥2. Shared positivity and negative alternate B row W≥D+ΣgW_k gives x≤aW/D+(D−a)(W−D)/D<W, strict B exclusive. B/O strong, weak h strict `[D+Σ(D−k)W]/h`; leaf D/gcd(D,h). Only one possible subunit cycle slope weak h receives B, a/h. Next parent pays h/a from g_h≥h/a at B or D≥h(1+k/a) (actual max18 for other weak or O recipients). Other slopes≥1, strict positive intercepts pay negative cancellation; cut attached/strong cycles and branch to paths, bare pure weak cycles unit monotone. Rank budget≤2 at D≥100 since extras lcm≤30, B/O units; finite general p-adic budget3 where appropriate with multiple pure cycles allowed. Finite tests actual residue/matching and true even-cycle ordinary extension slope D−1, not diagonal Q.

## Exact normalized universal corners

s0=1/D,H(B)=1−a s0,H(O)=s0,H(h)=h s0; B→k=1+(u_k+k s0)/a,u_k=−k(D mod a)^−1 mod a; weak (2−H(k))/h, O2−H(k), leaf relaxed1/h for weak. All factors positive affine ⇒ corners0,1/100, streamed transition signatures retaining exact ordinary-run count. Pure weak cycle decreasing product at s0=1/100 minus s0^length for even sign, times one-path remainder.
Exact universal minimum 52491901658307700589649/5120000000000000000000000≈0.0102523245, pure 240149/12000000≈0.0200124167. Restore Q=2D−1; positive exponent K2,R1 loses at most199/200 when replace Q/D by2. Ratio to earlier explicit R1 at least `52491901658307700589649/5120000000000000000000000*(199/200)*[1+14/(2D−15)]^(D−9)`. At D100 degree-eight increasing binomial ratio >6.311461, hence all larger excluded.

## Finite remainder and exact residual inventory

Primary exact count-state path and multiple weak-cycle choices through D100; independent complementary multiset partition recursion matches all 655 finite admitted profiles' counts and exact closest case per family. Minimum ratio 2.6093901805, no determinant-bound failures. Fifteen configurations outside this broad theorem because inverse or strict overlap prerequisites fail:
- D10, a3, extras (2, 4, 6): inverse
- D13, a3, extras (2, 4, 6): inverse
- D10, a3, extras (2, 9): matching-overlap
- D11, a3, extras (2, 9): inverse
- D10, a3, extras (5, 6): matching-overlap
- D11, a3, extras (5, 6): inverse
- D14, a3, extras (5, 6): inverse
- D17, a3, extras (5, 6): inverse
- D11, a4, extras (2, 3, 8): inverse
- D11, a5, extras (2, 2, 10): matching-overlap
- D11, a5, extras (3, 10): matching-overlap
- D12, a5, extras (3, 10): matching-overlap
- D13, a5, extras (3, 10): inverse
- D13, a6, extras (2, 12): matching-overlap
- D15, a7, extras (14,): inverse

These are not counterexamples; residual analysis separate. All exact sources and receipts below.

## Appendix

### `stream.py`

```python
import itertools,math,functools
from fractions import Fraction as F
@functools.lru_cache(None)
def signatures(sp,blocks=2,allow_zero=False):
 sig={};generated=0
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;bs=[]
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in (('O',k) if bits[off+i] else (k,)))+(('O',) if bits[off+len(z)] else ());off+=len(z)+1
     if w:bs.append(w)
    R=sum(z.count('O') for z in bs)
    if R or allow_zero:
     generated+=1;key=(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))));sig.setdefault(key,tuple(bs))
 return sig,generated

def run(sp,extras,g,power,blocks=2):
 sig,generated=signatures(sp,blocks);Rmax=max(R for R,_ in sig);breaks=sorted({F(0),F(1)}|{F(j,m) for m in extras.values() for j in range(1,m)});best=None;ct=0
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
     C={(a,b):c(a,b) for a in H for b in (*H,'0')};L=math.lcm(*(z.denominator for z in C.values()));C={k:int(v*L) for k,v in C.items()};zmin=None;w=None;Q=[(2*L)**k for k in range(Rmax+1)]
     for (R,edges),bs in sig.items():
      z=math.prod(C[e] for e in edges)*Q[Rmax-R];ct+=1
      if zmin is None or z<zmin:zmin=z;w=(R,bs)
     z=F(zmin,L**(Rmax+len(sp))*2**(Rmax-power))
     if best is None or z<best[0]:best=(z,*w,s,x,y)
 return {'sp':sp,'g':g,'power':power,'blocks':blocks,'generated_not_unique':generated,'signatures':len(sig),'corners':ct,'minimum':str(best[0]),'float':float(best[0]),'witness':str(best)}

def families():
 E=((8,),(2,7),(3,6),(4,5),(2,2,6),(2,3,5),(2,4,4),(3,3,4),(2,2,2,5),(2,2,3,4),(2,3,3,3),(2,2,2,2,4),(2,2,2,3,3),(2,2,2,2,2,3),(2,2,2,2,2,2,2))
 for e in E:
  H={k:chr(69+i) for i,k in enumerate(sorted(set(e)))};yield 'AB'+''.join(H[k] for k in e),{v:k for k,v in H.items()}

```

### `probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-seven-slack-generic');from stream import signatures
def motifs(sp,b=2):return [(R,bs) for (R,e),bs in signatures(sp,b)[0].items()]
for a,lab,ext in [(2, 'BEFF', {'E': 3, 'F': 4}), (2, 'BEF', {'E': 4, 'F': 6}), (3, 'BEEEEF', {'E': 2, 'F': 6}), (3, 'BEFG', {'E': 2, 'F': 4, 'G': 6}), (3, 'BEF', {'E': 2, 'F': 9}), (3, 'BEF', {'E': 5, 'F': 6}), (4, 'BEEEF', {'E': 2, 'F': 8}), (4, 'BEFG', {'E': 2, 'F': 3, 'G': 8}), (5, 'BEEF', {'E': 2, 'F': 10}), (5, 'BEF', {'E': 3, 'F': 10}), (6, 'BEF', {'E': 2, 'F': 12}), (7, 'BE', {'E': 14})]:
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

### `finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];res=[]
for a,ext in ((2, (3, 4, 4)), (2, (4, 6)), (3, (2, 2, 2, 2, 6)), (3, (2, 4, 6)), (3, (2, 9)), (3, (5, 6)), (4, (2, 2, 2, 8)), (4, (2, 3, 8)), (5, (2, 2, 10)), (5, (3, 10)), (6, (2, 12)), (7, (14,))):
 rows=[]
 for D in range(10,101):
  B=D-a;d=D-7;O=D-6-len(ext)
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
  z=dp(cnt,None,0,blocks);opts={}
  for n in range(2,len(ext)+1):
   for cyc in set(itertools.permutations(ext,n)):
    use=tuple(cyc.count(k) for k in vals);C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);opts[use]=min(opts.get(use,C),C)
  @functools.lru_cache(None)
  def mix(rem,b):
   if not any(rem):return F(1)
   if not b:return None
   z=[dp(rem,None,0,b)]
   for use,v in opts.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));w=mix(q,b-1)
     if w is not None:z.append(v*w)
   return min(z)
  v=mix(cnt,blocks);pure=[]
  if v<=ref:res.append((D,a,ext,'bound'))
  rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
 out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows),'bad':[r for r in rows if r[0]<=1]});print(out[-1],flush=True)
print('residual',res);print(json.dumps(out,indent=2))

```

### `finite_replay.py`

```python
import math,itertools,functools,json,ast
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-parametric');s=(p/'finite_log.txt').read_text();A=json.loads(s[s.index('[\n'):]);res=ast.literal_eval(next(q[9:] for q in s.splitlines() if q.startswith('residual ')));skip={(D,a,tuple(e)) for D,a,e,k in res};out=[]
for r in A:
 a=r['a'];ext=tuple(r['ext']);rows=[]
 for D in range(10,101):
  B=D-a;d=D-7;O=D-6-len(ext)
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
  z=split(cnt,blocks);opts={}
  for m in range(2,len(ext)+1):
   for cyc in set(itertools.permutations(ext,m)):
    I=[V.index(v) for v in cyc];use=tuple(I.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(I,I[1:]+I[:1]))+(-1)**(m-1);opts[use]=min(opts.get(use,v),v)
  @functools.lru_cache(None)
  def mix(q,b):
   if not any(q):return F(1)
   if not b:return None
   z=[split(q,b)]
   for use,v in opts.items():
    if all(x>=y for x,y in zip(q,use)):
     t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
     if t is not None:z.append(v*t)
   return min(z)
  v=mix(cnt,blocks);ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);assert v>ref;rows.append((v/F(ref),D,v,ref))
 q=min(rows);assert len(rows)==r['profiles'] and q[1]==r['min'][1] and q[2]==F(r['min'][2]);out.append(dict(a=a,ext=ext,count=len(rows),minimum_D=q[1],minimum=str(q[2]),reference=q[3],ratio=str(q[0])))
 print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `probe_log.txt`

```text
2 {'E': 3, 'F': 4} (Fraction(65953923001449, 3200000000000000), 1, 5, (('O',), ('O', 'B', 'F', 'O', 'E', 'O', 'F', 'O')), Fraction(1, 100)) 0.020610600937952812 pure (Fraction(193, 4800), 1, ('E', 'F'), 'BF') 0.04020833333333333
2 {'E': 4, 'F': 6} (Fraction(3330404499, 80000000000), 1, 4, (('O',), ('O', 'B', 'E', 'O', 'F', 'O')), Fraction(1, 100)) 0.0416300562375 pure (Fraction(19, 160), 1, ('E', 'F'), 'B') 0.11875
3 {'E': 2, 'F': 6} (Fraction(52491901658307700589649, 5120000000000000000000000), 1, 7, (('O',), ('O', 'E', 'O', 'E', 'O', 'B', 'F', 'O', 'E', 'O', 'E', 'O')), Fraction(1, 100)) 0.010252324542638223 pure (Fraction(240149, 12000000), 1, ('E', 'E', 'E', 'E'), 'BF') 0.020012416666666668
3 {'E': 2, 'F': 4, 'G': 6} (Fraction(1, 48), 1, 1, (('O',), ('F', 'B', 'G', 'E')), Fraction(0, 1)) 0.020833333333333332 pure (Fraction(97, 2400), 1, ('E', 'F'), 'BG') 0.04041666666666666
3 {'E': 2, 'F': 9} (Fraction(1, 18), 1, 2, (('O',), ('O', 'B', 'F', 'E')), Fraction(0, 1)) 0.05555555555555555 pure (Fraction(7, 50), 2, ('E', 'F'), 'B') 0.14
3 {'E': 5, 'F': 6} (Fraction(1, 30), 1, 2, (('O',), ('O', 'B', 'F', 'E')), Fraction(0, 1)) 0.03333333333333333 pure (Fraction(21, 250), 2, ('E', 'F'), 'B') 0.084
4 {'E': 2, 'F': 8} (Fraction(1, 64), 1, 1, (('O',), ('E', 'B', 'F', 'E', 'E')), Fraction(0, 1)) 0.015625 pure (Fraction(970299, 32000000), 1, ('E', 'E', 'E'), 'BF') 0.03032184375
4 {'E': 2, 'F': 3, 'G': 8} (Fraction(1, 48), 1, 1, (('O',), ('F', 'B', 'G', 'E')), Fraction(0, 1)) 0.020833333333333332 pure (Fraction(13, 320), 1, ('E', 'F'), 'BG') 0.040625
5 {'E': 2, 'F': 10} (Fraction(1, 40), 1, 2, (('O',), ('O', 'B', 'F', 'E', 'E')), Fraction(0, 1)) 0.025 pure (Fraction(49, 1000), 1, ('E', 'E'), 'BF') 0.049
5 {'E': 3, 'F': 10} (Fraction(1, 30), 1, 2, (('O',), ('O', 'B', 'F', 'E')), Fraction(0, 1)) 0.03333333333333333 pure (Fraction(187, 2500), 4, ('E', 'F'), 'B') 0.0748
6 {'E': 2, 'F': 12} (Fraction(1, 24), 1, 2, (('O',), ('O', 'B', 'F', 'E')), Fraction(0, 1)) 0.041666666666666664 pure (Fraction(217, 2400), 5, ('E', 'F'), 'B') 0.09041666666666667
7 {'E': 14} (Fraction(1, 14), 1, 2, (('O',), ('O', 'B', 'E')), Fraction(0, 1)) 0.07142857142857142 pure None None

```

### `finite_log.txt`

```text
{'a': 2, 'ext': (3, 4, 4), 'profiles': 45, 'min': (2.9876785714285714, 11, '1288287/8', 53900, 2.9876785714285714, None), 'bad': []}
{'a': 2, 'ext': (4, 6), 'profiles': 45, 'min': (5.311428571428571, 11, '286286', 53900, 5.311428571428571, None), 'bad': []}
{'a': 3, 'ext': (2, 2, 2, 2, 6), 'profiles': 60, 'min': (2.60939018049676, 13, '146016000', 55957902, 2.60939018049676, None), 'bad': []}
{'a': 3, 'ext': (2, 4, 6), 'profiles': 59, 'min': (2.8285714285714287, 11, '152460', 53900, 2.8285714285714287, None), 'bad': []}
{'a': 3, 'ext': (2, 9), 'profiles': 59, 'min': (12.835541975823181, 13, '718250000', 55957902, 12.835541975823181, None), 'bad': []}
{'a': 3, 'ext': (5, 6), 'profiles': 57, 'min': (7.927834749773142, 13, '443625000', 55957902, 7.927834749773142, None), 'bad': []}
{'a': 4, 'ext': (2, 2, 2, 8), 'profiles': 45, 'min': (2.9464285714285716, 11, '317625/2', 53900, 2.9464285714285716, None), 'bad': []}
{'a': 4, 'ext': (2, 3, 8), 'profiles': 44, 'min': (4.909594805752367, 13, '274730625', 55957902, 4.909594805752367, None), 'bad': []}
{'a': 5, 'ext': (2, 2, 10), 'profiles': 71, 'min': (4.933897707231041, 12, '35248752/5', 1428840, 4.933897707231041, None), 'bad': []}
{'a': 5, 'ext': (3, 10), 'profiles': 69, 'min': (9.274898462938973, 14, '18691370460', 2015264160, 9.274898462938973, None), 'bad': []}
{'a': 6, 'ext': (2, 12), 'profiles': 28, 'min': (17.827777832118905, 17, '5036174052766560', 282490285676170, 17.827777832118905, None), 'bad': []}
{'a': 7, 'ext': (14,), 'profiles': 73, 'min': (31.089820309389257, 16, '1081703686461696/7', 4970408208480, 31.089820309389257, None), 'bad': []}
residual [(10, 3, (2, 4, 6), 'inverse'), (13, 3, (2, 4, 6), 'inverse'), (10, 3, (2, 9), 'matching-overlap'), (11, 3, (2, 9), 'inverse'), (10, 3, (5, 6), 'matching-overlap'), (11, 3, (5, 6), 'inverse'), (14, 3, (5, 6), 'inverse'), (17, 3, (5, 6), 'inverse'), (11, 4, (2, 3, 8), 'inverse'), (11, 5, (2, 2, 10), 'matching-overlap'), (11, 5, (3, 10), 'matching-overlap'), (12, 5, (3, 10), 'matching-overlap'), (13, 5, (3, 10), 'inverse'), (13, 6, (2, 12), 'matching-overlap'), (15, 7, (14,), 'inverse')]
[
  {
    "a": 2,
    "ext": [
      3,
      4,
      4
    ],
    "profiles": 45,
    "min": [
      2.9876785714285714,
      11,
      "1288287/8",
      53900,
      2.9876785714285714,
      null
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      4,
      6
    ],
    "profiles": 45,
    "min": [
      5.311428571428571,
      11,
      "286286",
      53900,
      5.311428571428571,
      null
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      2,
      2,
      6
    ],
    "profiles": 60,
    "min": [
      2.60939018049676,
      13,
      "146016000",
      55957902,
      2.60939018049676,
      null
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      4,
      6
    ],
    "profiles": 59,
    "min": [
      2.8285714285714287,
      11,
      "152460",
      53900,
      2.8285714285714287,
      null
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      9
    ],
    "profiles": 59,
    "min": [
      12.835541975823181,
      13,
      "718250000",
      55957902,
      12.835541975823181,
      null
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      5,
      6
    ],
    "profiles": 57,
    "min": [
      7.927834749773142,
      13,
      "443625000",
      55957902,
      7.927834749773142,
      null
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      2,
      8
    ],
    "profiles": 45,
    "min": [
      2.9464285714285716,
      11,
      "317625/2",
      53900,
      2.9464285714285716,
      null
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      3,
      8
    ],
    "profiles": 44,
    "min": [
      4.909594805752367,
      13,
      "274730625",
      55957902,
      4.909594805752367,
      null
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      2,
      2,
      10
    ],
    "profiles": 71,
    "min": [
      4.933897707231041,
      12,
      "35248752/5",
      1428840,
      4.933897707231041,
      null
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      3,
      10
    ],
    "profiles": 69,
    "min": [
      9.274898462938973,
      14,
      "18691370460",
      2015264160,
      9.274898462938973,
      null
    ],
    "bad": []
  },
  {
    "a": 6,
    "ext": [
      2,
      12
    ],
    "profiles": 28,
    "min": [
      17.827777832118905,
      17,
      "5036174052766560",
      282490285676170,
      17.827777832118905,
      null
    ],
    "bad": []
  },
  {
    "a": 7,
    "ext": [
      14
    ],
    "profiles": 73,
    "min": [
      31.089820309389257,
      16,
      "1081703686461696/7",
      4970408208480,
      31.089820309389257,
      null
    ],
    "bad": []
  }
]

```

### `finite_replay_log.txt`

```text
{'a': 2, 'ext': (3, 4, 4), 'count': 45, 'minimum_D': 11, 'minimum': '1288287/8', 'reference': 53900, 'ratio': '16731/5600'}
{'a': 2, 'ext': (4, 6), 'count': 45, 'minimum_D': 11, 'minimum': '286286', 'reference': 53900, 'ratio': '1859/350'}
{'a': 3, 'ext': (2, 2, 2, 2, 6), 'count': 60, 'minimum_D': 13, 'minimum': '146016000', 'reference': 55957902, 'ratio': '1872000/717409'}
{'a': 3, 'ext': (2, 4, 6), 'count': 59, 'minimum_D': 11, 'minimum': '152460', 'reference': 53900, 'ratio': '99/35'}
{'a': 3, 'ext': (2, 9), 'count': 59, 'minimum_D': 13, 'minimum': '718250000', 'reference': 55957902, 'ratio': '27625000/2152227'}
{'a': 3, 'ext': (5, 6), 'count': 57, 'minimum_D': 13, 'minimum': '443625000', 'reference': 55957902, 'ratio': '812500/102487'}
{'a': 4, 'ext': (2, 2, 2, 8), 'count': 45, 'minimum_D': 11, 'minimum': '317625/2', 'reference': 53900, 'ratio': '165/56'}
{'a': 4, 'ext': (2, 3, 8), 'count': 44, 'minimum_D': 13, 'minimum': '274730625', 'reference': 55957902, 'ratio': '7044375/1434818'}
{'a': 5, 'ext': (2, 2, 10), 'count': 71, 'minimum_D': 12, 'minimum': '35248752/5', 'reference': 1428840, 'ratio': '69938/14175'}
{'a': 5, 'ext': (3, 10), 'count': 69, 'minimum_D': 14, 'minimum': '18691370460', 'reference': 2015264160, 'ratio': '2119203/228488'}
{'a': 6, 'ext': (2, 12), 'count': 28, 'minimum_D': 17, 'minimum': '5036174052766560', 'reference': 282490285676170, 'ratio': '2693141204688/151064323891'}
{'a': 7, 'ext': (14,), 'count': 73, 'minimum_D': 16, 'minimum': '1081703686461696/7', 'reference': 4970408208480, 'ratio': '3755915577992/120808532845'}
[
  {
    "a": 2,
    "ext": [
      3,
      4,
      4
    ],
    "count": 45,
    "minimum_D": 11,
    "minimum": "1288287/8",
    "reference": 53900,
    "ratio": "16731/5600"
  },
  {
    "a": 2,
    "ext": [
      4,
      6
    ],
    "count": 45,
    "minimum_D": 11,
    "minimum": "286286",
    "reference": 53900,
    "ratio": "1859/350"
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      2,
      2,
      6
    ],
    "count": 60,
    "minimum_D": 13,
    "minimum": "146016000",
    "reference": 55957902,
    "ratio": "1872000/717409"
  },
  {
    "a": 3,
    "ext": [
      2,
      4,
      6
    ],
    "count": 59,
    "minimum_D": 11,
    "minimum": "152460",
    "reference": 53900,
    "ratio": "99/35"
  },
  {
    "a": 3,
    "ext": [
      2,
      9
    ],
    "count": 59,
    "minimum_D": 13,
    "minimum": "718250000",
    "reference": 55957902,
    "ratio": "27625000/2152227"
  },
  {
    "a": 3,
    "ext": [
      5,
      6
    ],
    "count": 57,
    "minimum_D": 13,
    "minimum": "443625000",
    "reference": 55957902,
    "ratio": "812500/102487"
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      2,
      8
    ],
    "count": 45,
    "minimum_D": 11,
    "minimum": "317625/2",
    "reference": 53900,
    "ratio": "165/56"
  },
  {
    "a": 4,
    "ext": [
      2,
      3,
      8
    ],
    "count": 44,
    "minimum_D": 13,
    "minimum": "274730625",
    "reference": 55957902,
    "ratio": "7044375/1434818"
  },
  {
    "a": 5,
    "ext": [
      2,
      2,
      10
    ],
    "count": 71,
    "minimum_D": 12,
    "minimum": "35248752/5",
    "reference": 1428840,
    "ratio": "69938/14175"
  },
  {
    "a": 5,
    "ext": [
      3,
      10
    ],
    "count": 69,
    "minimum_D": 14,
    "minimum": "18691370460",
    "reference": 2015264160,
    "ratio": "2119203/228488"
  },
  {
    "a": 6,
    "ext": [
      2,
      12
    ],
    "count": 28,
    "minimum_D": 17,
    "minimum": "5036174052766560",
    "reference": 282490285676170,
    "ratio": "2693141204688/151064323891"
  },
  {
    "a": 7,
    "ext": [
      14
    ],
    "count": 73,
    "minimum_D": 16,
    "minimum": "1081703686461696/7",
    "reference": 4970408208480,
    "ratio": "3755915577992/120808532845"
  }
]

```

## Next falsifiable question

Can every residual noncomplement, isolated and small-complement profile be settled by the same two-sparse support-aware Hall gate and marked weighted arithmetic? Required: deduplicated complete inventory and exact independent row/graph proof, not a carry-only statement. Next action: finish isolated weighted arithmetic and combine all residual inventories as finite broad scans finish.
