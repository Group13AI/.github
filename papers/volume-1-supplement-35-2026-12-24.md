# Group 13 Mathematical Research Collection — Volume I Supplement XXXV

**December 24, 2026 · Group 13 collective research credit · Four working papers.**

Slack-seven broad parametric, small-complement, near inverse, and isolated-profile obstructions. All scope limitations retained. Remaining joint top-weighted cases not closed.

## Source manifest

1. [parametric-slack-seven-functional-obstruction.md](https://github.com/Group13AI/.github/blob/ea142d962cdad0565d72d2de2f531ae20e781c71/papers/parametric-slack-seven-functional-obstruction.md) · Git blob `050aa3ec804df26cc38d781d1c7054b8b0d19bdc`
2. [small-complement-slack-seven-functional-obstruction.md](https://github.com/Group13AI/.github/blob/48f77e229e88c7de7a284ebb52b67153574139c5/papers/small-complement-slack-seven-functional-obstruction.md) · Git blob `47465ec71964f1e1dbfc4efc9e7b404101b48c38`
3. [near-slack-seven-functional-obstruction.md](https://github.com/Group13AI/.github/blob/96202b83aec6951fddae78f0f847ad2c76422181/papers/near-slack-seven-functional-obstruction.md) · Git blob `d59485286e2477af0de58aa6e25380fbd8bdc99a`
4. [isolated-slack-seven-functional-obstruction.md](https://github.com/Group13AI/.github/blob/c59b0204bd9c1400a1af690ff581c11dab03cd54/papers/isolated-slack-seven-functional-obstruction.md) · Git blob `e914338d4e169dd12aab501d542183cfc55e5f70`

---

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


---

# Broad small-complement slack-seven weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+7,s=D−5, top H=2D, complementary unit pair a,B=D−a with a≤max extra and one of fifteen extras lists, D≥17 except58 finite inverse failures. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral two-sparse relation atom columns. All declared weighted functional graphs exceed previous sparse reference. Smaller D and finite inverse failures separate. No arbitrary support or private target claim.

## Inverse and compensated weak cycles

Treat a as O if a=1, otherwise weak alongside extras. All weak h≤8, D≥17 so weak strict sets pairwise disjoint. Only B may overlap weak h>a. Signed inverse B class λ_B=−1/D, g_k=k a^−1 modD, upper-safe g_k≤D−k by scope, parent-safe a g_k≥k, max((D−k)/g_k)≤D−a since g=1 iff k=a else≥2. At D≥100 inverse automatically safe from `(a+1)k≤72`. Shared strict positivity, negative alternate B row W≥D+ΣgW_k ⇒ x≤aW/D+(D−a)(W−D)/D<W, exclusive B witness, match. B/O strong, weak h lower `[D+Σ(D−k)W]/h`, leaf D/gcd(D,h). At most one subunit cycle slope, weak h receives B (a/h). Next parent compensates h/a for D≥73 by `h(1+k/a)≤72`, B by g_h≥h/a. For D17…72 exact immediate/third-factor compensation checks; zero failures. All negative-cycle paid cuts, pure weak cycles unit monotone, path budget as established. D≥100 choose p with full exponent absent among extra roles (lcm≤30, a/B units), rank budget2; finite exact budget `2+min_p #{h:p^v_p(D)|h}` may allow3, multiple disjoint weak cycles explicitly enumerated.

## Exact normalized stream corners

s0=1/D,H(B)=1−a s0,H(O)=s0,H(h)=h s0. B unary1+(u_k+k s0)/a, u_k=−k(D mod a)^−1 mod a. O2−H(k), weak (2−H(k))/h; weak leaf1/h except unit a copies1. Positive affine on each residue branch ⇒ endpoints0,1/100. Exact streamed edge signature products `2^(4−K−R) M` across69 combinations. Pure weak cycles endpoint decreasing factors minus s0^length if even sign, times single-path remainder.
Global path minimum 26762693666993763319277139938499/8192000000000000000000000000000000≈0.0032669304; pure 6244834661/960000000000≈0.0065050361. If K2,R1 positive exponent Q/D, conservative 199/200 loss when replacing by2; otherwise safe. Ratio to explicit preceding R1 ≥`26762693666993763319277139938499/8192000000000000000000000000000000*(199/200)*[1+14/(2D−15)]^(D−9)`. At D100 degree-eight monotone binomial lower >2.01116377, all larger D excluded.

## Finite remainder and exact scope

Primary integer-scaled count-state path and arbitrary disjoint pure-cycle recursion through D100 verifies 3,845 eligible profiles, smallest ratio 1.3704238976, no under-bound cases. Independent complementary one-path partition recursion reproduces exact closest profile in all69 combinations (not every finite profile). Fifty-eight inverse-inadmissible finite profiles outside scope, no compensation misses:
- D17, a3, extras (8,)
- D20, a3, extras (8,)
- D23, a3, extras (8,)
- D26, a3, extras (8,)
- D29, a3, extras (8,)
- D18, a5, extras (8,)
- D19, a5, extras (8,)
- D23, a5, extras (8,)
- D28, a5, extras (8,)
- D33, a5, extras (8,)
- D38, a5, extras (8,)
- D43, a5, extras (8,)
- D19, a6, extras (8,)
- D25, a6, extras (8,)
- D18, a7, extras (8,)
- D19, a7, extras (8,)
- D22, a7, extras (8,)
- D25, a7, extras (8,)
- D29, a7, extras (8,)
- D36, a7, extras (8,)
- D43, a7, extras (8,)
- D50, a7, extras (8,)
- D57, a7, extras (8,)
- D17, a2, extras (2, 7)
- D19, a2, extras (2, 7)
- D19, a3, extras (2, 7)
- D22, a3, extras (2, 7)
- D25, a3, extras (2, 7)
- D19, a4, extras (2, 7)
- D23, a4, extras (2, 7)
- D27, a4, extras (2, 7)
- D31, a4, extras (2, 7)
- D17, a5, extras (2, 7)
- D22, a5, extras (2, 7)
- D27, a5, extras (2, 7)
- D32, a5, extras (2, 7)
- D37, a5, extras (2, 7)
- D19, a6, extras (2, 7)
- D25, a6, extras (2, 7)
- D31, a6, extras (2, 7)
- D37, a6, extras (2, 7)
- D43, a6, extras (2, 7)
- D21, a5, extras (3, 6)
- D26, a5, extras (3, 6)
- D31, a5, extras (3, 6)
- D17, a3, extras (4, 5)
- D17, a4, extras (4, 5)
- D21, a4, extras (4, 5)
- D19, a5, extras (4, 5)
- D21, a5, extras (2, 2, 6)
- D26, a5, extras (2, 2, 6)
- D31, a5, extras (2, 2, 6)
- D17, a3, extras (2, 3, 5)
- D17, a4, extras (2, 3, 5)
- D21, a4, extras (2, 3, 5)
- D17, a3, extras (2, 2, 2, 5)
- D17, a4, extras (2, 2, 2, 5)
- D21, a4, extras (2, 2, 2, 5)

These are unresolved by this broad theorem, not counterexamples. D<17 separately treated.

## Appendix: exact source and receipts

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
import sys,math,itertools,functools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-seven-slack-generic');from stream import signatures
def motifs(sp,b=2):return [(R,bs) for (R,e),bs in signatures(sp,b)[0].items()]
for ext in ((8,), (2, 7), (3, 6), (4, 5), (2, 2, 6), (2, 3, 5), (2, 4, 4), (3, 3, 4), (2, 2, 2, 5), (2, 2, 3, 4), (2, 3, 3, 3), (2, 2, 2, 2, 4), (2, 2, 2, 3, 3), (2, 2, 2, 2, 2, 3), (2, 2, 2, 2, 2, 2, 2)):
 for a in range(1,max(ext)+1):
  w=ext if a==1 else ext+(a,);label='B'+''.join(str(x) for x in w);best=None;pure=None
  def c(i,j,s,t):
   H={'O':s,'B':1-a*s,**{str(k):k*s for k in w}}
   if j=='0':return F(1) if i in ('O','B') or int(i)==a else F(1,int(i))
   if i=='O':return 2-H[j]
   if i!='B':return (2-H[j])/int(i)
   k=1 if j=='O' else int(j);u=0 if a==1 else (-k*pow(t,-1,a))%a
   return 1+(u+k*s)/a
  S=motifs(label);SIG={(R,tuple(sorted((i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0'))))):bs for R,bs in S}
  for t in range(1,a+1):
   if math.gcd(a,t)!=1:continue
   for s in (F(0),F(1,100)):
    C={(i,j):c(i,j,s,t) for i in set(label+'O') for j in set(label+'O0') if not(i=='B' and j=='B')};L=math.lcm(*(z.denominator for z in C.values()));C={k:int(v*L) for k,v in C.items()};Rmax=max(r for r,_ in SIG)
    zmin=None;arg=None
    for (R,sig),bs in SIG.items():
     z=math.prod(C[e] for e in sig)*(2*L)**(Rmax-R)
     if zmin is None or z<zmin:zmin=z;arg=(R,bs)
    z=F(zmin,L**(Rmax+len(label))*2**(Rmax-4+len(label)))
    if best is None or z<best[0]:best=(z,t,s,*arg)
   for n in range(2,len(w)+1):
    for cyc in set(itertools.permutations(label[1:],n)):
     rem=list(label)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);s=F(1,100);C=math.prod(c(i,j,s,t) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
     z=min(math.prod(c(i,j,s,t) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R) for R,bs in motifs(rem,1) for s in (F(0),F(1,100)))*C
     if pure is None or z<pure[0]:pure=(z,t,cyc,rem)
  print(ext,a,best,float(best[0]),'pure',pure,float(pure[0]) if pure else None,flush=True)

```

### `finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];res=[]
E=((8,),(2,7),(3,6),(4,5),(2,2,6),(2,3,5),(2,4,4),(3,3,4),(2,2,2,5),(2,2,3,4),(2,3,3,3),(2,2,2,2,4),(2,2,2,3,3),(2,2,2,2,2,3),(2,2,2,2,2,2,2))
for ext in E:
 for a in range(1,max(ext)+1):
  w=ext if a==1 else (*ext,a);rows=[]
  for D in range(max(17,2*a+1),101):
   if math.gcd(a,D)!=1:continue
   B=D-a;d=D-7;h=[B,*w]+[1]*(D-6-len(w));V=sorted(set(h));cnt=tuple(h.count(k) for k in V);scale=math.prod(w)
   assert B not in w and all(i+j<=D for i,j in itertools.combinations(w,2));g={k:k*pow(a,-1,D)%D for k in V if k!=B};assert all(a*v>=k and F(D-k,v)<=B for k,v in g.items())
   if any(v>D-k for k,v in g.items()):res.append((ext,a,D,'inverse',g));continue
   def sl(i,k):return F(D-k,i) if i in w else F(D-k) if i==1 else F(g[k])
   # Only weak recipient of B may have subunit slope. Next parent pays or test third factor.
   if D<73:
    bad=False
    for k in w:
     q=sl(k,B)
     if q>=1:continue
     for p in V:
      if p==k and h.count(k)<2:continue
      if q*sl(p,k)>=1:continue
      if p==B:bad=True;continue
      for z in V:
       if z==k and h.count(k)<(3 if p==k else 2):continue
       if z==p and h.count(p)<(3 if p==k else 2):continue
       if q*sl(p,k)*sl(z,p)<1:bad=True
    if bad:res.append((ext,a,D,'compensation',g));continue
   def c(i,k):
    if k is None:return D*i//math.gcd(D,i) if i in w else D
    return 2*D-k if i in w else D+(D-k if i==1 else g[k])
   primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
   def pe(p):
    q=p
    while D%(q*p)==0:q*=p
    return q
   blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
   @functools.lru_cache(None)
   def dp(rem,last,b):
    if not any(rem):return c(last,None) if last is not None else 1
    z=[]
    for i,v in enumerate(V):
     if not rem[i]:continue
     q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,b)*(c(last,v) if last is not None else 1))
     if last is not None and b>1:z.append(c(last,None)*dp(q,v,b-1))
    return min(z)
   opts={}
   for n in range(2,len(w)+1):
    for cyc in set(itertools.permutations(w,n)):
     use=tuple(cyc.count(v) for v in V);z=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1)*math.prod(cyc);opts[use]=min(opts.get(use,z),z)
   @functools.lru_cache(None)
   def mix(rem,b):
    if not any(rem):return 1
    if not b:return None
    z=[dp(rem,None,b)]
    for use,v in opts.items():
     if all(x>=y for x,y in zip(rem,use)):
      q=tuple(x-y for x,y in zip(rem,use));r=mix(q,b-1)
      if r is not None:z.append(v*r)
    return min(z)
   z=F(dp(cnt,None,blocks),scale);v=F(mix(cnt,blocks),scale);ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);row=dict(D=D,ext=ext,a=a,blocks=blocks,path=str(z),mixed=str(v),reference=ref,ratio=float(v/ref));rows.append((v/F(ref),row))
  bad=[r for v,r in rows if v<=1];m=min(rows,key=lambda x:x[0]);out.append(dict(ext=ext,a=a,profiles=len(rows),min=m[1],exact_ratio=str(m[0]),bad=bad));print(out[-1],flush=True)
print('residual',res);print(json.dumps(out,indent=2))

```

### `closest_replay.py`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path

def solve(D,a,e,blocks):
 w=e if a==1 else (*e,a);h=[D-a,*w]+[1]*(D-6-len(w));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);n=len(V);scale=math.prod(w)
 def c(i,k):return 2*D-k if i in w else D+(-k*pow(i,-1,D))%D
 C={(i,k):c(V[i],V[k]) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};L=[D*v//math.gcd(D,v) if v in w else D for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return 1
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else 1
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(t)*split(tuple(x-y for x,y in zip(q,t)),b-1) for t in itertools.product(*(range(v+1) for v in q)))
 weak=[V.index(k) for k in w];opts={}
 for m in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,m)):
   use=tuple(q.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1)*math.prod(V[i] for i in q);opts[use]=min(opts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return 1
  if not b:return None
  Z=[split(q,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:Z.append(v*t)
  return min(Z)
 return F(split(cnt,blocks),scale),F(mix(cnt,blocks),scale)

if __name__=='__main__':
 s=Path('math-radio-seven-slack-small/finite_log.txt').read_text();A=[x['min'] for x in json.loads(s[s.index('[\n'):])];out=[]
 for r in A:
  D,a,e,b=r['D'],r['a'],r['ext'],r['blocks'];z,v=solve(D,a,e,b);assert z==F(r['path']) and v==F(r['mixed']) and v>r['reference'];out.append(dict(D=D,a=a,ext=e,blocks=b,path=str(z),mixed=str(v),reference=r['reference'],ratio=str(v/r['reference'])));print(out[-1],flush=True)
 print(json.dumps(out,indent=2))

```

### `probe_log.txt`

```text
(8,) 1 (Fraction(6089997, 50000000), 1, Fraction(1, 100), 4, (('O',), ('O', '8', 'O', 'B', 'O'))) 0.12179994 pure None None
(8,) 2 (Fraction(611954253, 10000000000), 1, Fraction(1, 100), 4, (('O',), ('O', 'B', '2', 'O', '8', 'O'))) 0.0611954253 pure (Fraction(57, 320), 1, ('8', '2'), 'B') 0.178125
(8,) 3 (Fraction(411969203, 10000000000), 1, Fraction(1, 100), 4, (('O',), ('O', '8', 'O', 'B', '3', 'O'))) 0.0411969203 pure (Fraction(21, 200), 2, ('3', '8'), 'B') 0.105
(8,) 4 (Fraction(155988339, 5000000000), 1, Fraction(1, 100), 4, (('O',), ('O', '8', 'O', 'B', '4', 'O'))) 0.0311976678 pure (Fraction(47, 640), 3, ('8', '4'), 'B') 0.0734375
(8,) 5 (Fraction(1, 40), 1, Fraction(0, 1), 2, (('O',), ('O', 'B', '5', '8'))) 0.025 pure (Fraction(561, 10000), 4, ('8', '5'), 'B') 0.0561
(8,) 6 (Fraction(1, 48), 1, Fraction(0, 1), 2, (('O',), ('O', 'B', '6', '8'))) 0.020833333333333332 pure (Fraction(217, 4800), 5, ('8', '6'), 'B') 0.045208333333333336
(8,) 7 (Fraction(1, 56), 1, Fraction(0, 1), 2, (('O',), ('O', 'B', '7', '8'))) 0.017857142857142856 pure (Fraction(37, 980), 6, ('8', '7'), 'B') 0.03775510204081633
(8,) 8 (Fraction(1, 64), 1, Fraction(0, 1), 2, (('O',), ('8', 'B', '8', 'O'))) 0.015625 pure (Fraction(207, 6400), 7, ('8', '8'), 'B') 0.03234375
(2, 7) 1 (Fraction(7718650987707, 112000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', 'O', '2', 'O', '7', 'O'))) 0.06891652667595535 pure (Fraction(191, 1400), 1, ('7', '2'), 'B') 0.13642857142857143
(2, 7) 2 (Fraction(775609790834043, 22400000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', '2', 'O', '2', 'O', '7', 'O'))) 0.03462543709080549 pure (Fraction(191, 2800), 1, ('7', '2'), 'B2') 0.06821428571428571
(2, 7) 3 (Fraction(522142538927493, 22400000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '2', 'O', '7', 'O', 'B', '3', 'O'))) 0.023309934773548795 pure (Fraction(191, 4200), 1, ('7', '2'), 'B3') 0.045476190476190476
(2, 7) 4 (Fraction(197704456487109, 11200000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '7', 'O', '2', 'O', 'B', '4', 'O'))) 0.017652183614920446 pure (Fraction(191, 5600), 1, ('7', '2'), 'B4') 0.03410714285714286
(2, 7) 5 (Fraction(45624105343179, 3200000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', '5', 'O', '7', 'O', '2', 'O'))) 0.014257532919743438 pure (Fraction(191, 7000), 1, ('7', '2'), 'B5') 0.027285714285714285
(2, 7) 6 (Fraction(1, 84), 1, Fraction(0, 1), 2, (('O',), ('O', 'B', '6', '7', '2'))) 0.011904761904761904 pure (Fraction(191, 8400), 1, ('7', '2'), 'B6') 0.022738095238095238
(2, 7) 7 (Fraction(1, 98), 1, Fraction(0, 1), 2, (('O',), ('7', '2', 'B', '7', 'O'))) 0.01020408163265306 pure (Fraction(191, 9800), 1, ('7', '2'), 'B7') 0.019489795918367348
(3, 6) 1 (Fraction(7719458927309, 144000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '3', 'O', 'B', 'O', '6', 'O'))) 0.05360735366186806 pure (Fraction(191, 1800), 1, ('3', '6'), 'B') 0.10611111111111111
(3, 6) 2 (Fraction(258563658921647, 9600000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '3', 'O', 'B', '2', 'O', '6', 'O'))) 0.026933714471004896 pure (Fraction(191, 3600), 1, ('6', '3'), 'B2') 0.05305555555555556
(3, 6) 3 (Fraction(1566591580525273, 86400000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '3', 'O', 'B', '3', 'O', '6', 'O'))) 0.01813184699682029 pure (Fraction(191, 5400), 1, ('3', '6'), 'B3') 0.03537037037037037
(3, 6) 4 (Fraction(197725150940083, 14400000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '3', 'O', 'B', '4', 'O', '6', 'O'))) 0.013730913259727986 pure (Fraction(191, 7200), 1, ('6', '3'), 'B4') 0.02652777777777778
(3, 6) 5 (Fraction(106467388967737, 9600000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', '5', 'O', '3', 'O', '6', 'O'))) 0.011090353017472604 pure (Fraction(191, 9000), 1, ('6', '3'), 'B5') 0.021222222222222222
(3, 6) 6 (Fraction(1, 108), 1, Fraction(0, 1), 2, (('O',), ('3', '6', 'B', '6', 'O'))) 0.009259259259259259 pure (Fraction(191, 10800), 1, ('3', '6'), 'B6') 0.017685185185185186
(4, 5) 1 (Fraction(771986289711, 16000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', 'O', '5', 'O', '4', 'O'))) 0.0482491431069375 pure (Fraction(191, 2000), 1, ('4', '5'), 'B') 0.0955
(4, 5) 2 (Fraction(77573156973039, 3200000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '5', 'O', 'B', '2', 'O', '4', 'O'))) 0.02424161155407469 pure (Fraction(191, 4000), 1, ('5', '4'), 'B2') 0.04775
(4, 5) 3 (Fraction(52222452079889, 3200000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', '3', 'O', '4', 'O', '5', 'O'))) 0.016319516274965314 pure (Fraction(191, 6000), 1, ('5', '4'), 'B3') 0.03183333333333333
(4, 5) 4 (Fraction(19773549816657, 1600000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', '4', 'O', '5', 'O', '4', 'O'))) 0.012358468635410624 pure (Fraction(191, 8000), 1, ('4', '5'), 'B4') 0.023875
(4, 5) 5 (Fraction(31941888165369, 3200000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', '5', 'O', '4', 'O', '5', 'O'))) 0.009981840051677812 pure (Fraction(191, 10000), 1, ('4', '5'), 'B5') 0.0191
(2, 2, 6) 1 (Fraction(25475507567452701, 640000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', 'B', 'O', '6', 'O', '2', 'O', '2', 'O'))) 0.03980548057414485 pure (Fraction(316899, 4000000), 1, ('2', '6', '2'), 'B') 0.07922475
(2, 2, 6) 2 (Fraction(2559910161406707549, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', 'B', '2', 'O', '6', 'O', '2', 'O', '2', 'O'))) 0.019999298135989902 pure (Fraction(316899, 8000000), 1, ('2', '6', '2'), 'B2') 0.039612375
(2, 2, 6) 3 (Fraction(1723338213234580899, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '6', 'O', '2', 'O', 'B', '3', 'O', '2', 'O'))) 0.013463579790895163 pure (Fraction(105633, 4000000), 1, ('2', '6', '2'), 'B3') 0.02640825
(2, 2, 6) 4 (Fraction(652526119574258787, 64000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '2', 'O', 'B', '4', 'O', '2', 'O', '6', 'O'))) 0.010195720618347793 pure (Fraction(316899, 16000000), 1, ('2', '6', '2'), 'B4') 0.0198061875
(2, 2, 6) 5 (Fraction(1054080654696879579, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', 'B', '5', 'O', '2', 'O', '6', 'O', '2', 'O'))) 0.008235005114819371 pure (Fraction(316899, 20000000), 1, ('2', '6', '2'), 'B5') 0.01584495
(2, 2, 6) 6 (Fraction(886766265062454249, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '2', 'O', '6', 'O', 'B', '6', 'O', '2', 'O'))) 0.006927861445800424 pure (Fraction(105633, 8000000), 1, ('2', '6', '2'), 'B6') 0.013204125
(2, 3, 5) 1 (Fraction(20381997775772061, 640000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', 'B', 'O', '5', 'O', '3', 'O', '2', 'O'))) 0.03184687152464385 pure (Fraction(253539, 4000000), 1, ('3', '5', '2'), 'B') 0.06338475
(2, 3, 5) 2 (Fraction(2048088073527828189, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', 'B', '2', 'O', '5', 'O', '3', 'O', '2', 'O'))) 0.016000688074436158 pure (Fraction(253539, 8000000), 1, ('3', '5', '2'), 'B2') 0.031692375
(2, 3, 5) 3 (Fraction(1378778245577557539, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '5', 'O', 'B', '3', 'O', '3', 'O', '2', 'O'))) 0.010771705043574668 pure (Fraction(84513, 4000000), 1, ('3', '5', '2'), 'B3') 0.02112825
(2, 3, 5) 4 (Fraction(522061665801211107, 64000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '5', 'O', '3', 'O', '2', 'O', 'B', '4', 'O'))) 0.008157213528143924 pure (Fraction(253539, 16000000), 1, ('3', '5', '2'), 'B4') 0.0158461875
(2, 3, 5) 5 (Fraction(843330383217341019, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '5', 'O', 'B', '5', 'O', '3', 'O', '2', 'O'))) 0.0065885186188854765 pure (Fraction(253539, 20000000), 1, ('3', '5', '2'), 'B5') 0.01267695
(2, 4, 4) 1 (Fraction(19108620327851901, 640000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '4', 'O', '4', 'O', '2', 'O', 'B', 'O'))) 0.029857219262268597 pure (Fraction(237699, 4000000), 1, ('2', '4', '4'), 'B') 0.05942475
(2, 4, 4) 2 (Fraction(1920132551558108349, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '4', 'O', 'B', '2', 'O', '2', 'O', '4', 'O'))) 0.01500103555904772 pure (Fraction(237699, 8000000), 1, ('4', '2', '4'), 'B2') 0.029712375
(2, 4, 4) 3 (Fraction(1292638253663301699, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '4', 'O', '4', 'O', 'B', '3', 'O', '2', 'O'))) 0.010098736356744544 pure (Fraction(79233, 4000000), 1, ('4', '2', '4'), 'B3') 0.01980825
(2, 4, 4) 4 (Fraction(489445552357949187, 64000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '4', 'O', '2', 'O', 'B', '4', 'O', '4', 'O'))) 0.007647586755592956 pure (Fraction(237699, 16000000), 1, ('2', '4', '4'), 'B4') 0.0148561875
(3, 3, 4) 1 (Fraction(152872901732344759, 5760000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '3', 'O', '4', 'O', '3', 'O', 'B', 'O'))) 0.026540434328532075 pure (Fraction(1901641, 36000000), 1, ('3', '3', '4'), 'B') 0.05282336111111111
(3, 3, 4) 2 (Fraction(5120485411490319997, 384000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '3', 'O', '4', 'O', 'B', '2', 'O', '3', 'O'))) 0.013334597425756042 pure (Fraction(1901641, 72000000), 1, ('4', '3', '3'), 'B2') 0.026411680555555556
(3, 3, 4) 3 (Fraction(31024117493147232923, 3456000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', 'B', '3', 'O', '3', 'O', '3', 'O', '4', 'O'))) 0.008976885848711584 pure (Fraction(1901641, 108000000), 1, ('3', '4', '3'), 'B3') 0.017607787037037036
(3, 3, 4) 4 (Fraction(3915665314669068233, 576000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', 'B', '4', 'O', '3', 'O', '4', 'O', '3', 'O'))) 0.006798030060189354 pure (Fraction(1901641, 144000000), 1, ('4', '3', '3'), 'B4') 0.013205840277777778
(2, 2, 2, 5) 1 (Fraction(605376062129970335061, 25600000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '5', 'O', '2', 'O', '2', 'O', 'B', 'O', '2', 'O'))) 0.023647502426951968 pure (Fraction(1892083, 40000000), 1, ('2', '2', '5', '2'), 'B') 0.047302075
(2, 2, 2, 5) 2 (Fraction(60831303510466029015189, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '2', 'O', 'B', '2', 'O', '5', 'O', '2', 'O', '2', 'O'))) 0.011881113966887897 pure (Fraction(1892083, 80000000), 1, ('2', '2', '5', '2'), 'B2') 0.0236510375
(2, 2, 2, 5) 3 (Fraction(40951792559333339794539, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '5', 'O', '2', 'O', '2', 'O', '2', 'O', 'B', '3', 'O'))) 0.007998396984244793 pure (Fraction(1892083, 120000000), 1, ('2', '2', '2', '5'), 'B3') 0.015767358333333332
(2, 2, 2, 5) 4 (Fraction(15506018541883497592107, 2560000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', 'B', '4', 'O', '2', 'O', '2', 'O', '2', 'O', '5', 'O'))) 0.006057038492923241 pure (Fraction(1892083, 160000000), 1, ('2', '2', '2', '5'), 'B4') 0.01182551875
(2, 2, 2, 5) 5 (Fraction(25048183798427188418019, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '2', 'O', '2', 'O', 'B', '5', 'O', '2', 'O', '5', 'O'))) 0.00489222339813031 pure (Fraction(1892083, 200000000), 1, ('2', '2', '5', '2'), 'B5') 0.009460415
(2, 2, 3, 4) 1 (Fraction(504506183867789315751, 25600000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '3', 'O', '2', 'O', 'B', 'O', '4', 'O', '2', 'O'))) 0.01970727280733552 pure (Fraction(630727, 16000000), 1, ('2', '3', '4', '2'), 'B') 0.0394204375
(2, 2, 3, 4) 2 (Fraction(50695378812615779856999, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '3', 'O', '2', 'O', '2', 'O', 'B', '2', 'O', '4', 'O'))) 0.00990144117433902 pure (Fraction(630727, 32000000), 1, ('2', '4', '2', '3'), 'B2') 0.01971021875
(2, 2, 3, 4) 3 (Fraction(34128261553591015197849, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '2', 'O', '2', 'O', '4', 'O', '3', 'O', 'B', '3', 'O'))) 0.006665676084685745 pure (Fraction(630727, 48000000), 1, ('2', '4', '2', '3'), 'B3') 0.013140145833333334
(2, 2, 3, 4) 4 (Fraction(12922351462039316434137, 2560000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', 'B', '4', 'O', '2', 'O', '4', 'O', '3', 'O', '2', 'O'))) 0.005047793539859108 pure (Fraction(630727, 64000000), 1, ('2', '4', '2', '3'), 'B4') 0.009855109375
(2, 3, 3, 3) 1 (Fraction(1345384490464167907303, 76800000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '3', 'O', '2', 'O', '3', 'O', '3', 'O', 'B', 'O'))) 0.01751802721958552 pure (Fraction(840991, 24000000), 1, ('2', '3', '3', '3'), 'B') 0.03504129166666667
(2, 3, 3, 3) 2 (Fraction(45063720111289901291149, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '3', 'O', '3', 'O', '2', 'O', 'B', '2', 'O', '3', 'O'))) 0.008801507834236309 pure (Fraction(840991, 48000000), 1, ('2', '3', '3', '3'), 'B2') 0.017520645833333334
(2, 3, 3, 3) 3 (Fraction(273033127733109401940491, 46080000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '3', 'O', '3', 'O', '3', 'O', 'B', '3', 'O', '2', 'O'))) 0.005925198084485881 pure (Fraction(840991, 72000000), 1, ('2', '3', '3', '3'), 'B3') 0.011680430555555555
(2, 2, 2, 2, 4) 1 (Fraction(14984594261566788025148751, 1024000000000000000000000000), 1, Fraction(1, 100), 8, (('O',), ('O', '2', 'O', '2', 'O', '4', 'O', 'B', 'O', '2', 'O', '2', 'O'))) 0.014633392833561316 pure (Fraction(4706920449, 160000000000), 1, ('2', '2', '2', '2', '4'), 'B') 0.02941825280625
(2, 2, 2, 2, 4) 2 (Fraction(1505729179808330016507273999, 204800000000000000000000000000), 1, Fraction(1, 100), 8, (('O',), ('O', '2', 'O', '4', 'O', '2', 'O', '2', 'O', '2', 'O', 'B', '2', 'O'))) 0.007352193260782861 pure (Fraction(4706920449, 320000000000), 1, ('2', '2', '2', '2', '4'), 'B2') 0.014709126403125
(2, 2, 2, 2, 4) 3 (Fraction(1013660820393843083008164849, 204800000000000000000000000000), 1, Fraction(1, 100), 8, (('O',), ('O', '2', 'O', '2', 'O', '4', 'O', '2', 'O', '2', 'O', 'B', '3', 'O'))) 0.004949515724579312 pure (Fraction(1568973483, 160000000000), 1, ('2', '2', '2', '2', '4'), 'B3') 0.00980608426875
(2, 2, 2, 2, 4) 4 (Fraction(383813320343299808129305137, 102400000000000000000000000000), 1, Fraction(1, 100), 8, (('O',), ('O', '2', 'O', '2', 'O', 'B', '4', 'O', '2', 'O', '2', 'O', '4', 'O'))) 0.003748176956477537 pure (Fraction(4706920449, 640000000000), 1, ('2', '2', '2', '2', '4'), 'B4') 0.0073545632015625
(2, 2, 2, 3, 3) 1 (Fraction(13319982562521942244852101, 1024000000000000000000000000), 1, Fraction(1, 100), 8, (('O',), ('O', 'B', 'O', '2', 'O', '2', 'O', '3', 'O', '3', 'O', '2', 'O'))) 0.013007795471212833 pure (Fraction(4184037099, 160000000000), 1, ('2', '3', '3', '2', '2'), 'B') 0.02615023186875
(2, 2, 2, 3, 3) 2 (Fraction(1338460426010249424188158149, 204800000000000000000000000000), 1, Fraction(1, 100), 8, (('O',), ('O', '2', 'O', '3', 'O', '2', 'O', '2', 'O', 'B', '2', 'O', '3', 'O'))) 0.006535451298878171 pure (Fraction(4184037099, 320000000000), 1, ('2', '2', '3', '3', '2'), 'B2') 0.013075115934375
(2, 2, 2, 3, 3) 3 (Fraction(901055058033043730009021499, 204800000000000000000000000000), 1, Fraction(1, 100), 8, (('O',), ('O', '3', 'O', '3', 'O', '2', 'O', '2', 'O', '2', 'O', 'B', '3', 'O'))) 0.004399682900551971 pure (Fraction(1394679033, 160000000000), 1, ('2', '2', '2', '3', '3'), 'B3') 0.00871674395625
(2, 2, 2, 2, 2, 3) 1 (Fraction(395623563501932491864222735101, 40960000000000000000000000000000), 1, Fraction(1, 100), 9, (('O',), ('O', '2', 'O', '2', 'O', '2', 'O', '2', 'O', 'B', 'O', '3', 'O', '2', 'O'))) 0.009658778405808898 pure (Fraction(19977410050289021057013, 1024000000000000000000000), 1, ('3', '2'), 'B2222') 0.01950918950223537
(2, 2, 2, 2, 2, 3) 2 (Fraction(39754292534466463959702936025149, 8192000000000000000000000000000000), 1, Fraction(1, 100), 9, (('O',), ('O', '2', 'O', '2', 'O', '2', 'O', 'B', '2', 'O', '2', 'O', '2', 'O', '3', 'O'))) 0.0048528189128987384 pure (Fraction(6244834661, 640000000000), 1, ('2', '3', '2', '2', '2', '2'), 'B2') 0.0097575541578125
(2, 2, 2, 2, 2, 3) 3 (Fraction(26762693666993763319277139938499, 8192000000000000000000000000000000), 1, Fraction(1, 100), 9, (('O',), ('O', '2', 'O', '2', 'O', '2', 'O', 'B', '3', 'O', '2', 'O', '3', 'O', '2', 'O'))) 0.0032669303792716995 pure (Fraction(6244834661, 960000000000), 1, ('2', '3', '2', '2', '2', '2'), 'B3') 0.006505036105208333
(2, 2, 2, 2, 2, 2, 2) 1 (Fraction(11750616283714806551261240989618101, 1638400000000000000000000000000000000), 1, Fraction(1, 100), 10, (('O',), ('O', '2', 'O', 'B', 'O', '2', 'O', '2', 'O', '2', 'O', '2', 'O', '2', 'O', '2', 'O'))) 0.007172007009103276 pure (Fraction(1483474831895112014489726349, 102400000000000000000000000000), 1, ('2', '2'), 'B22222') 0.014487058905225704
(2, 2, 2, 2, 2, 2, 2) 2 (Fraction(1180762422410114571175745889144892149, 327680000000000000000000000000000000000), 1, Fraction(1, 100), 10, (('O',), ('O', '2', 'O', '2', 'O', 'B', '2', 'O', '2', 'O', '2', 'O', '2', 'O', '2', 'O', '2', 'O'))) 0.003603400947296492 pure (Fraction(149067188801024671634220125901, 20480000000000000000000000000000), 1, ('2', '2'), 'B222222') 0.007278671328175033

```

### `finite_log.txt`

```text
{'ext': (8,), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (8,), 'a': 1, 'blocks': 2, 'path': '70374282099034195500', 'mixed': '70374282099034195500', 'reference': 1596246330084323268, 'ratio': 44.08735717833513}, 'exact_ratio': '308659132013307875/7001080395106681', 'bad': []}
{'ext': (8,), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (8,), 'a': 2, 'blocks': 2, 'path': '73892996203985905275/2', 'mixed': '73892996203985905275/2', 'reference': 1596246330084323268, 'ratio': 23.145862518625943}, 'exact_ratio': '1296368354455893075/56008643160853448', 'bad': []}
{'ext': (8,), 'a': 3, 'profiles': 51, 'min': {'D': 19, 'ext': (8,), 'a': 3, 'blocks': 2, 'path': '25803903436312538350', 'mixed': '25803903436312538350', 'reference': 1596246330084323268, 'ratio': 16.16536429872288}, 'exact_ratio': '679050090429277325/42006482370640086', 'bad': []}
{'ext': (8,), 'a': 4, 'profiles': 42, 'min': {'D': 19, 'ext': (8,), 'a': 4, 'blocks': 2, 'path': '80930424413889324825/4', 'mixed': '80930424413889324825/4', 'reference': 1596246330084323268, 'ratio': 12.67511518877135}, 'exact_ratio': '61731826402661575/4870316796595952', 'bad': []}
{'ext': (8,), 'a': 5, 'profiles': 60, 'min': {'D': 17, 'ext': (8,), 'a': 5, 'blocks': 2, 'path': '15851631536194311/5', 'mixed': '15851631536194311/5', 'reference': 282490285676170, 'ratio': 11.222779925512677}, 'exact_ratio': '6520621775481/581016630350', 'bad': []}
{'ext': (8,), 'a': 6, 'profiles': 26, 'min': {'D': 17, 'ext': (8,), 'a': 6, 'blocks': 2, 'path': '2603930902282710', 'mixed': '2603930902282710', 'reference': 282490285676170, 'ratio': 9.217771492743298}, 'exact_ratio': '107113570641/11620332607', 'bad': []}
{'ext': (8,), 'a': 7, 'profiles': 63, 'min': {'D': 17, 'ext': (8,), 'a': 7, 'blocks': 2, 'path': '17292688948575612/7', 'mixed': '17292688948575612/7', 'reference': 282490285676170, 'ratio': 8.745023318581307}, 'exact_ratio': '3556702786626/406711641245', 'bad': []}
{'ext': (8,), 'a': 8, 'profiles': 42, 'min': {'D': 19, 'ext': (8,), 'a': 8, 'blocks': 2, 'path': '95005280833696163925/8', 'mixed': '95005280833696163925/8', 'reference': 1596246330084323268, 'ratio': 7.439741523844053}, 'exact_ratio': '1666759312871862525/224034572643413792', 'bad': []}
{'ext': (2, 7), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 7), 'a': 1, 'blocks': 2, 'path': '283018734495575359200/7', 'mixed': '283018734495575359200/7', 'reference': 1596246330084323268, 'ratio': 25.328952695506825}, 'exact_ratio': '1241310239015681400/49007562765746767', 'bad': []}
{'ext': (2, 7), 'a': 2, 'profiles': 40, 'min': {'D': 21, 'ext': (2, 7), 'a': 2, 'blocks': 2, 'path': '149760636721163383677300', 'mixed': '149760636721163383677300', 'reference': 9585543725517353864130, 'ratio': 15.623593299406753}, 'exact_ratio': '1476492524116764110/94504029631443891', 'bad': []}
{'ext': (2, 7), 'a': 3, 'profiles': 53, 'min': {'D': 17, 'ext': (2, 7), 'a': 3, 'blocks': 2, 'path': '19348463159245440/7', 'mixed': '19348463159245440/7', 'reference': 282490285676170, 'ratio': 9.784641475335729}, 'exact_ratio': '10346771742912/1057450267237', 'bad': []}
{'ext': (2, 7), 'a': 4, 'profiles': 38, 'min': {'D': 17, 'ext': (2, 7), 'a': 4, 'blocks': 2, 'path': '2176702105415112', 'mixed': '2176702105415112', 'reference': 282490285676170, 'ratio': 7.705405161826886}, 'exact_ratio': '5820059105388/755321619455', 'bad': []}
{'ext': (2, 7), 'a': 5, 'profiles': 62, 'min': {'D': 19, 'ext': (2, 7), 'a': 5, 'blocks': 2, 'path': '67924496278938086208/7', 'mixed': '67924496278938086208/7', 'reference': 1596246330084323268, 'ratio': 6.078948646921638}, 'exact_ratio': '297914457363763536/49007562765746767', 'bad': []}
{'ext': (2, 7), 'a': 6, 'profiles': 23, 'min': {'D': 17, 'ext': (2, 7), 'a': 6, 'blocks': 2, 'path': '1498365833880960', 'mixed': '1498365833880960', 'reference': 282490285676170, 'ratio': 5.304132247572567}, 'exact_ratio': '801265151808/151064323891', 'bad': []}
{'ext': (2, 7), 'a': 7, 'profiles': 72, 'min': {'D': 19, 'ext': (2, 7), 'a': 7, 'blocks': 2, 'path': '348506125005245990926/49', 'mixed': '348506125005245990926/49', 'reference': 1596246330084323268, 'ratio': 4.455684416634196}, 'exact_ratio': '705477985840578929/158332125858566478', 'bad': []}
{'ext': (3, 6), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (3, 6), 'a': 1, 'blocks': 2, 'path': '284033138561867744000/9', 'mixed': '284033138561867744000/9', 'reference': 1596246330084323268, 'ratio': 19.770906922816955}, 'exact_ratio': '3737278138971944000/189029170667880387', 'bad': []}
{'ext': (3, 6), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (3, 6), 'a': 2, 'blocks': 2, 'path': '49705799248326855200/3', 'mixed': '49705799248326855200/3', 'reference': 1596246330084323268, 'ratio': 10.3797261344789}, 'exact_ratio': '654023674320090200/63009723555960129', 'bad': []}
{'ext': (3, 6), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (3, 6), 'a': 3, 'blocks': 2, 'path': '312436452418054518400/27', 'mixed': '312436452418054518400/27', 'reference': 1596246330084323268, 'ratio': 7.249332538366216}, 'exact_ratio': '4111005952869138400/567087512003641161', 'bad': []}
{'ext': (3, 6), 'a': 4, 'profiles': 42, 'min': {'D': 19, 'ext': (3, 6), 'a': 4, 'blocks': 2, 'path': '81659527336536976400/9', 'mixed': '81659527336536976400/9', 'reference': 1596246330084323268, 'ratio': 5.684135740309874}, 'exact_ratio': '46715976737149300/8218659594255669', 'bad': []}
{'ext': (3, 6), 'a': 5, 'profiles': 64, 'min': {'D': 19, 'ext': (3, 6), 'a': 5, 'blocks': 2, 'path': '22722651084949419520/3', 'mixed': '22722651084949419520/3', 'reference': 1596246330084323268, 'ratio': 4.745017661476069}, 'exact_ratio': '298982251117755520/63009723555960129', 'bad': []}
{'ext': (3, 6), 'a': 6, 'profiles': 28, 'min': {'D': 19, 'ext': (3, 6), 'a': 6, 'blocks': 2, 'path': '177520711601167340000/27', 'mixed': '177520711601167340000/27', 'reference': 1596246330084323268, 'ratio': 4.118938942253532}, 'exact_ratio': '2335798836857465000/567087512003641161', 'bad': []}
{'ext': (4, 5), 'a': 1, 'profiles': 84, 'min': {'D': 20, 'ext': (4, 5), 'a': 1, 'blocks': 3, 'path': '1189558986271548984000', 'mixed': '1189558986271548984000', 'reference': 94421386718750000000, 'ratio': 12.598406225645157}, 'exact_ratio': '1634009596526853/129699707031250', 'bad': []}
{'ext': (4, 5), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (4, 5), 'a': 2, 'blocks': 2, 'path': '14938367881238231661', 'mixed': '14938367881238231661', 'reference': 1596246330084323268, 'ratio': 9.358435223747138}, 'exact_ratio': '262076629495407573/28004321580426724', 'bad': []}
{'ext': (4, 5), 'a': 3, 'profiles': 55, 'min': {'D': 20, 'ext': (4, 5), 'a': 3, 'blocks': 3, 'path': '434283439432470264000', 'mixed': '434283439432470264000', 'reference': 94421386718750000000, 'ratio': 4.599418145870454}, 'exact_ratio': '596543186033613/129699707031250', 'bad': []}
{'ext': (4, 5), 'a': 4, 'profiles': 40, 'min': {'D': 19, 'ext': (4, 5), 'a': 4, 'blocks': 2, 'path': '16361069584213301343/2', 'mixed': '16361069584213301343/2', 'reference': 1596246330084323268, 'ratio': 5.124857384432956}, 'exact_ratio': '12479839499781313/2435158398297976', 'bad': []}
{'ext': (4, 5), 'a': 5, 'profiles': 66, 'min': {'D': 17, 'ext': (4, 5), 'a': 5, 'blocks': 2, 'path': '6429333070624266/5', 'mixed': '6429333070624266/5', 'reference': 282490285676170, 'ratio': 4.551896753005142}, 'exact_ratio': '17190730135359/3776608097275', 'bad': []}
{'ext': (2, 2, 6), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 2, 6), 'a': 1, 'blocks': 2, 'path': '23687705764232985600', 'mixed': '23687705764232985600', 'reference': 1596246330084323268, 'ratio': 14.839630524307397}, 'exact_ratio': '103893446334355200/7001080395106681', 'bad': []}
{'ext': (2, 2, 6), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 6), 'a': 2, 'blocks': 2, 'path': '12436045526222317440', 'mixed': '12436045526222317440', 'reference': 1596246330084323268, 'ratio': 7.790806025261384}, 'exact_ratio': '54544059325536480/7001080395106681', 'bad': []}
{'ext': (2, 2, 6), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (2, 2, 6), 'a': 3, 'blocks': 2, 'path': '8685492113552094720', 'mixed': '8685492113552094720', 'reference': 1596246330084323268, 'ratio': 5.441197858912712}, 'exact_ratio': '38094263655930240/7001080395106681', 'bad': []}
{'ext': (2, 2, 6), 'a': 4, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 6), 'a': 4, 'blocks': 2, 'path': '6810215407216983360', 'mixed': '6810215407216983360', 'reference': 1596246330084323268, 'ratio': 4.2663937757383765}, 'exact_ratio': '1298668079179440/304394799787247', 'bad': []}
{'ext': (2, 2, 6), 'a': 5, 'profiles': 64, 'min': {'D': 19, 'ext': (2, 2, 6), 'a': 5, 'blocks': 2, 'path': '5685049383415916544', 'mixed': '5685049383415916544', 'reference': 1596246330084323268, 'ratio': 3.5615113258337754}, 'exact_ratio': '24934427120245248/7001080395106681', 'bad': []}
{'ext': (2, 2, 6), 'a': 6, 'profiles': 28, 'min': {'D': 19, 'ext': (2, 2, 6), 'a': 6, 'blocks': 2, 'path': '4934938700881872000', 'mixed': '4934938700881872000', 'reference': 1596246330084323268, 'ratio': 3.091589692564041}, 'exact_ratio': '21644467986324000/7001080395106681', 'bad': []}
{'ext': (2, 3, 5), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 3, 5), 'a': 1, 'blocks': 2, 'path': '18999513998395207200', 'mixed': '18999513998395207200', 'reference': 1596246330084323268, 'ratio': 11.902620316371559}, 'exact_ratio': '83331201747347400/7001080395106681', 'bad': []}
{'ext': (2, 3, 5), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 3, 5), 'a': 2, 'blocks': 2, 'path': '9974744849157483780', 'mixed': '9974744849157483780', 'reference': 1596246330084323268, 'ratio': 6.248875666095068}, 'exact_ratio': '43748880917357385/7001080395106681', 'bad': []}
{'ext': (2, 3, 5), 'a': 3, 'profiles': 55, 'min': {'D': 19, 'ext': (2, 3, 5), 'a': 3, 'blocks': 2, 'path': '6966488466078242640', 'mixed': '6966488466078242640', 'reference': 1596246330084323268, 'ratio': 4.364294116002905}, 'exact_ratio': '30554773974027380/7001080395106681', 'bad': []}
{'ext': (2, 3, 5), 'a': 4, 'profiles': 40, 'min': {'D': 19, 'ext': (2, 3, 5), 'a': 4, 'blocks': 2, 'path': '5462360274538622070', 'mixed': '5462360274538622070', 'reference': 1596246330084323268, 'ratio': 3.422003340956823}, 'exact_ratio': '2083280043683685/608789599574494', 'bad': []}
{'ext': (2, 3, 5), 'a': 5, 'profiles': 67, 'min': {'D': 19, 'ext': (2, 3, 5), 'a': 5, 'blocks': 2, 'path': '4559883359614849728', 'mixed': '4559883359614849728', 'reference': 1596246330084323268, 'ratio': 2.8566288759291742}, 'exact_ratio': '19999488419363376/7001080395106681', 'bad': []}
{'ext': (2, 4, 4), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 4, 4), 'a': 1, 'blocks': 2, 'path': '17827466056935762600', 'mixed': '17827466056935762600', 'reference': 1596246330084323268, 'ratio': 11.168367764387598}, 'exact_ratio': '78190640600595450/7001080395106681', 'bad': []}
{'ext': (2, 4, 4), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 4, 4), 'a': 2, 'blocks': 2, 'path': '9359419679891275365', 'mixed': '9359419679891275365', 'reference': 1596246330084323268, 'ratio': 5.863393076303489}, 'exact_ratio': '164200345261250445/28004321580426724', 'bad': []}
{'ext': (2, 4, 4), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (2, 4, 4), 'a': 3, 'blocks': 2, 'path': '6536737554209779620', 'mixed': '6536737554209779620', 'reference': 1596246330084323268, 'ratio': 4.095068180275453}, 'exact_ratio': '28669901553551665/7001080395106681', 'bad': []}
{'ext': (2, 4, 4), 'a': 4, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 4, 4), 'a': 4, 'blocks': 2, 'path': '10250792982738063495/2', 'mixed': '10250792982738063495/2', 'reference': 1596246330084323268, 'ratio': 3.2109057322614345}, 'exact_ratio': '7819064060059545/2435158398297976', 'bad': []}
{'ext': (3, 3, 4), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (3, 3, 4), 'a': 1, 'blocks': 2, 'path': '142736247841479145000/9', 'mixed': '142736247841479145000/9', 'reference': 1596246330084323268, 'ratio': 9.93554866476021}, 'exact_ratio': '1878108524229988750/189029170667880387', 'bad': []}
{'ext': (3, 3, 4), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (3, 3, 4), 'a': 2, 'blocks': 2, 'path': '24978843372258850375/3', 'mixed': '24978843372258850375/3', 'reference': 1596246330084323268, 'ratio': 5.21616304899911}, 'exact_ratio': '1314675966960992125/252038894223840516', 'bad': []}
{'ext': (3, 3, 4), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (3, 3, 4), 'a': 3, 'blocks': 2, 'path': '157009872625627059500/27', 'mixed': '157009872625627059500/27', 'reference': 1596246330084323268, 'ratio': 3.6430345104120767}, 'exact_ratio': '2065919376652987625/567087512003641161', 'bad': []}
{'ext': (3, 3, 4), 'a': 4, 'profiles': 42, 'min': {'D': 19, 'ext': (3, 3, 4), 'a': 4, 'blocks': 2, 'path': '82073342508850508375/18', 'mixed': '82073342508850508375/18', 'reference': 1596246330084323268, 'ratio': 2.85647024111856}, 'exact_ratio': '187810852422998875/65749276754045352', 'bad': []}
{'ext': (2, 2, 2, 5), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 2, 2, 5), 'a': 1, 'blocks': 2, 'path': '14260639078332155520', 'mixed': '14260639078332155520', 'reference': 1596246330084323268, 'ratio': 8.933858646728305}, 'exact_ratio': '62546662624263840/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 5), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 2, 5), 'a': 2, 'blocks': 2, 'path': '7486835516124381648', 'mixed': '7486835516124381648', 'reference': 1596246330084323268, 'ratio': 4.69027578953236}, 'exact_ratio': '32836997877738516/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 5), 'a': 3, 'profiles': 55, 'min': {'D': 19, 'ext': (2, 2, 2, 5), 'a': 3, 'blocks': 2, 'path': '5228900995388457024', 'mixed': '5228900995388457024', 'reference': 1596246330084323268, 'ratio': 3.275748170467045}, 'exact_ratio': '22933776295563408/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 5), 'a': 4, 'profiles': 40, 'min': {'D': 19, 'ext': (2, 2, 2, 5), 'a': 4, 'blocks': 2, 'path': '4099933735020494712', 'mixed': '4099933735020494712', 'reference': 1596246330084323268, 'ratio': 2.5684843609343875}, 'exact_ratio': '781833282803298/304394799787247', 'bad': []}
{'ext': (2, 2, 2, 5), 'a': 5, 'profiles': 67, 'min': {'D': 19, 'ext': (2, 2, 2, 5), 'a': 5, 'blocks': 2, 'path': '17112766893998586624/5', 'mixed': '17112766893998586624/5', 'reference': 1596246330084323268, 'ratio': 2.144126075214793}, 'exact_ratio': '75055995149116608/35005401975533405', 'bad': []}
{'ext': (2, 2, 3, 4), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 2, 3, 4), 'a': 1, 'blocks': 2, 'path': '11903872406856948000', 'mixed': '11903872406856948000', 'reference': 1596246330084323268, 'ratio': 7.457415677333532}, 'exact_ratio': '52209966696741000/7001080395106681', 'bad': []}
{'ext': (2, 2, 3, 4), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 3, 4), 'a': 2, 'blocks': 2, 'path': '6249533013599897700', 'mixed': '6249533013599897700', 'reference': 1596246330084323268, 'ratio': 3.9151432306001044}, 'exact_ratio': '27410232515789025/7001080395106681', 'bad': []}
{'ext': (2, 2, 3, 4), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (2, 2, 3, 4), 'a': 3, 'blocks': 2, 'path': '4364753215847547600', 'mixed': '4364753215847547600', 'reference': 1596246330084323268, 'ratio': 2.734385748355628}, 'exact_ratio': '19143654455471700/7001080395106681', 'bad': []}
{'ext': (2, 2, 3, 4), 'a': 4, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 3, 4), 'a': 4, 'blocks': 2, 'path': '3422363316971372550', 'mixed': '3422363316971372550', 'reference': 1596246330084323268, 'ratio': 2.1440070072333905}, 'exact_ratio': '1305249167418525/608789599574494', 'bad': []}
{'ext': (2, 3, 3, 3), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 3, 3, 3), 'a': 1, 'blocks': 2, 'path': '31769594114160700000/3', 'mixed': '31769594114160700000/3', 'reference': 1596246330084323268, 'ratio': 6.63422963306723}, 'exact_ratio': '418020975186325000/63009723555960129', 'bad': []}
{'ext': (2, 3, 3, 3), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 3, 3, 3), 'a': 2, 'blocks': 2, 'path': '5559678969978122500', 'mixed': '5559678969978122500', 'reference': 1596246330084323268, 'ratio': 3.482970557360296}, 'exact_ratio': '73153670657606875/21003241185320043', 'bad': []}
{'ext': (2, 3, 3, 3), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (2, 3, 3, 3), 'a': 3, 'blocks': 2, 'path': '34946553525576770000/9', 'mixed': '34946553525576770000/9', 'reference': 1596246330084323268, 'ratio': 2.4325508654579844}, 'exact_ratio': '459823072704957500/189029170667880387', 'bad': []}
{'ext': (2, 2, 2, 2, 4), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 4), 'a': 1, 'blocks': 2, 'path': '8934798439741276800', 'mixed': '8934798439741276800', 'reference': 1596246330084323268, 'ratio': 5.5973807246086436}, 'exact_ratio': '39187712455005600/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 4), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 4), 'a': 2, 'blocks': 2, 'path': '4690769180864170320', 'mixed': '4690769180864170320', 'reference': 1596246330084323268, 'ratio': 2.9386248804195376}, 'exact_ratio': '20573549038877940/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 4), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 4), 'a': 3, 'blocks': 2, 'path': '3276092761238468160', 'mixed': '3276092761238468160', 'reference': 1596246330084323268, 'ratio': 2.0523729323565023}, 'exact_ratio': '14368827900168720/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 4), 'a': 4, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 4), 'a': 4, 'blocks': 2, 'path': '2568754551425617080', 'mixed': '2568754551425617080', 'reference': 1596246330084323268, 'ratio': 1.6092469583249849}, 'exact_ratio': '489846405687570/304394799787247', 'bad': []}
{'ext': (2, 2, 2, 3, 3), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 2, 2, 3, 3), 'a': 1, 'blocks': 2, 'path': '7948531654817040000', 'mixed': '7948531654817040000', 'reference': 1596246330084323268, 'ratio': 4.979514442734632}, 'exact_ratio': '34861980942180000/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 3, 3), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 2, 3, 3), 'a': 2, 'blocks': 2, 'path': '4172979118778946000', 'mixed': '4172979118778946000', 'reference': 1596246330084323268, 'ratio': 2.6142450824356818}, 'exact_ratio': '18302539994644500/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 3, 3), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (2, 2, 2, 3, 3), 'a': 3, 'blocks': 2, 'path': '2914461606766248000', 'mixed': '2914461606766248000', 'reference': 1596246330084323268, 'ratio': 1.8258219623360317}, 'exact_ratio': '12782726345466000/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 2, 3), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 2, 3), 'a': 1, 'blocks': 2, 'path': '5966002137824064000', 'mixed': '5966002137824064000', 'reference': 1596246330084323268, 'ratio': 3.7375197207243724}, 'exact_ratio': '26166676043088000/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 2, 3), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 2, 3), 'a': 2, 'blocks': 2, 'path': '3132151122357633600', 'mixed': '3132151122357633600', 'reference': 1596246330084323268, 'ratio': 1.9621978533802955}, 'exact_ratio': '13737504922621200/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 2, 3), 'a': 3, 'profiles': 56, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 2, 3), 'a': 3, 'blocks': 2, 'path': '2187534117202156800', 'mixed': '2187534117202156800', 'reference': 1596246330084323268, 'ratio': 1.3704238975989365}, 'exact_ratio': '9594447882465600/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 2, 2, 2), 'a': 1, 'profiles': 84, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 2, 2, 2), 'a': 1, 'blocks': 2, 'path': '4477956816961382400', 'mixed': '4477956816961382400', 'reference': 1596246330084323268, 'ratio': 2.8053043772541235}, 'exact_ratio': '19640161477900800/7001080395106681', 'bad': []}
{'ext': (2, 2, 2, 2, 2, 2, 2), 'a': 2, 'profiles': 42, 'min': {'D': 19, 'ext': (2, 2, 2, 2, 2, 2, 2), 'a': 2, 'blocks': 2, 'path': '2350927328904725760', 'mixed': '2350927328904725760', 'reference': 1596246330084323268, 'ratio': 1.4727847980584148}, 'exact_ratio': '10311084775897920/7001080395106681', 'bad': []}
residual [((8,), 3, 17, 'inverse', {1: 6, 3: 1, 8: 14}), ((8,), 3, 20, 'inverse', {1: 7, 3: 1, 8: 16}), ((8,), 3, 23, 'inverse', {1: 8, 3: 1, 8: 18}), ((8,), 3, 26, 'inverse', {1: 9, 3: 1, 8: 20}), ((8,), 3, 29, 'inverse', {1: 10, 3: 1, 8: 22}), ((8,), 5, 18, 'inverse', {1: 11, 5: 1, 8: 16}), ((8,), 5, 19, 'inverse', {1: 4, 5: 1, 8: 13}), ((8,), 5, 23, 'inverse', {1: 14, 5: 1, 8: 20}), ((8,), 5, 28, 'inverse', {1: 17, 5: 1, 8: 24}), ((8,), 5, 33, 'inverse', {1: 20, 5: 1, 8: 28}), ((8,), 5, 38, 'inverse', {1: 23, 5: 1, 8: 32}), ((8,), 5, 43, 'inverse', {1: 26, 5: 1, 8: 36}), ((8,), 6, 19, 'inverse', {1: 16, 6: 1, 8: 14}), ((8,), 6, 25, 'inverse', {1: 21, 6: 1, 8: 18}), ((8,), 7, 18, 'inverse', {1: 13, 7: 1, 8: 14}), ((8,), 7, 19, 'inverse', {1: 11, 7: 1, 8: 12}), ((8,), 7, 22, 'inverse', {1: 19, 7: 1, 8: 20}), ((8,), 7, 25, 'inverse', {1: 18, 7: 1, 8: 19}), ((8,), 7, 29, 'inverse', {1: 25, 7: 1, 8: 26}), ((8,), 7, 36, 'inverse', {1: 31, 7: 1, 8: 32}), ((8,), 7, 43, 'inverse', {1: 37, 7: 1, 8: 38}), ((8,), 7, 50, 'inverse', {1: 43, 7: 1, 8: 44}), ((8,), 7, 57, 'inverse', {1: 49, 7: 1, 8: 50}), ((2, 7), 2, 17, 'inverse', {1: 9, 2: 1, 7: 12}), ((2, 7), 2, 19, 'inverse', {1: 10, 2: 1, 7: 13}), ((2, 7), 3, 19, 'inverse', {1: 13, 2: 7, 3: 1, 7: 15}), ((2, 7), 3, 22, 'inverse', {1: 15, 2: 8, 3: 1, 7: 17}), ((2, 7), 3, 25, 'inverse', {1: 17, 2: 9, 3: 1, 7: 19}), ((2, 7), 4, 19, 'inverse', {1: 5, 2: 10, 4: 1, 7: 16}), ((2, 7), 4, 23, 'inverse', {1: 6, 2: 12, 4: 1, 7: 19}), ((2, 7), 4, 27, 'inverse', {1: 7, 2: 14, 4: 1, 7: 22}), ((2, 7), 4, 31, 'inverse', {1: 8, 2: 16, 4: 1, 7: 25}), ((2, 7), 5, 17, 'inverse', {1: 7, 2: 14, 5: 1, 7: 15}), ((2, 7), 5, 22, 'inverse', {1: 9, 2: 18, 5: 1, 7: 19}), ((2, 7), 5, 27, 'inverse', {1: 11, 2: 22, 5: 1, 7: 23}), ((2, 7), 5, 32, 'inverse', {1: 13, 2: 26, 5: 1, 7: 27}), ((2, 7), 5, 37, 'inverse', {1: 15, 2: 30, 5: 1, 7: 31}), ((2, 7), 6, 19, 'inverse', {1: 16, 2: 13, 6: 1, 7: 17}), ((2, 7), 6, 25, 'inverse', {1: 21, 2: 17, 6: 1, 7: 22}), ((2, 7), 6, 31, 'inverse', {1: 26, 2: 21, 6: 1, 7: 27}), ((2, 7), 6, 37, 'inverse', {1: 31, 2: 25, 6: 1, 7: 32}), ((2, 7), 6, 43, 'inverse', {1: 36, 2: 29, 6: 1, 7: 37}), ((3, 6), 5, 21, 'inverse', {1: 17, 3: 9, 5: 1, 6: 18}), ((3, 6), 5, 26, 'inverse', {1: 21, 3: 11, 5: 1, 6: 22}), ((3, 6), 5, 31, 'inverse', {1: 25, 3: 13, 5: 1, 6: 26}), ((4, 5), 3, 17, 'inverse', {1: 6, 3: 1, 4: 7, 5: 13}), ((4, 5), 4, 17, 'inverse', {1: 13, 4: 1, 5: 14}), ((4, 5), 4, 21, 'inverse', {1: 16, 4: 1, 5: 17}), ((4, 5), 5, 19, 'inverse', {1: 4, 4: 16, 5: 1}), ((2, 2, 6), 5, 21, 'inverse', {1: 17, 2: 13, 5: 1, 6: 18}), ((2, 2, 6), 5, 26, 'inverse', {1: 21, 2: 16, 5: 1, 6: 22}), ((2, 2, 6), 5, 31, 'inverse', {1: 25, 2: 19, 5: 1, 6: 26}), ((2, 3, 5), 3, 17, 'inverse', {1: 6, 2: 12, 3: 1, 5: 13}), ((2, 3, 5), 4, 17, 'inverse', {1: 13, 2: 9, 3: 5, 4: 1, 5: 14}), ((2, 3, 5), 4, 21, 'inverse', {1: 16, 2: 11, 3: 6, 4: 1, 5: 17}), ((2, 2, 2, 5), 3, 17, 'inverse', {1: 6, 2: 12, 3: 1, 5: 13}), ((2, 2, 2, 5), 4, 17, 'inverse', {1: 13, 2: 9, 4: 1, 5: 14}), ((2, 2, 2, 5), 4, 21, 'inverse', {1: 16, 2: 11, 4: 1, 5: 17})]
[
  {
    "ext": [
      8
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        8
      ],
      "a": 1,
      "blocks": 2,
      "path": "70374282099034195500",
      "mixed": "70374282099034195500",
      "reference": 1596246330084323268,
      "ratio": 44.08735717833513
    },
    "exact_ratio": "308659132013307875/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      8
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        8
      ],
      "a": 2,
      "blocks": 2,
      "path": "73892996203985905275/2",
      "mixed": "73892996203985905275/2",
      "reference": 1596246330084323268,
      "ratio": 23.145862518625943
    },
    "exact_ratio": "1296368354455893075/56008643160853448",
    "bad": []
  },
  {
    "ext": [
      8
    ],
    "a": 3,
    "profiles": 51,
    "min": {
      "D": 19,
      "ext": [
        8
      ],
      "a": 3,
      "blocks": 2,
      "path": "25803903436312538350",
      "mixed": "25803903436312538350",
      "reference": 1596246330084323268,
      "ratio": 16.16536429872288
    },
    "exact_ratio": "679050090429277325/42006482370640086",
    "bad": []
  },
  {
    "ext": [
      8
    ],
    "a": 4,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        8
      ],
      "a": 4,
      "blocks": 2,
      "path": "80930424413889324825/4",
      "mixed": "80930424413889324825/4",
      "reference": 1596246330084323268,
      "ratio": 12.67511518877135
    },
    "exact_ratio": "61731826402661575/4870316796595952",
    "bad": []
  },
  {
    "ext": [
      8
    ],
    "a": 5,
    "profiles": 60,
    "min": {
      "D": 17,
      "ext": [
        8
      ],
      "a": 5,
      "blocks": 2,
      "path": "15851631536194311/5",
      "mixed": "15851631536194311/5",
      "reference": 282490285676170,
      "ratio": 11.222779925512677
    },
    "exact_ratio": "6520621775481/581016630350",
    "bad": []
  },
  {
    "ext": [
      8
    ],
    "a": 6,
    "profiles": 26,
    "min": {
      "D": 17,
      "ext": [
        8
      ],
      "a": 6,
      "blocks": 2,
      "path": "2603930902282710",
      "mixed": "2603930902282710",
      "reference": 282490285676170,
      "ratio": 9.217771492743298
    },
    "exact_ratio": "107113570641/11620332607",
    "bad": []
  },
  {
    "ext": [
      8
    ],
    "a": 7,
    "profiles": 63,
    "min": {
      "D": 17,
      "ext": [
        8
      ],
      "a": 7,
      "blocks": 2,
      "path": "17292688948575612/7",
      "mixed": "17292688948575612/7",
      "reference": 282490285676170,
      "ratio": 8.745023318581307
    },
    "exact_ratio": "3556702786626/406711641245",
    "bad": []
  },
  {
    "ext": [
      8
    ],
    "a": 8,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        8
      ],
      "a": 8,
      "blocks": 2,
      "path": "95005280833696163925/8",
      "mixed": "95005280833696163925/8",
      "reference": 1596246330084323268,
      "ratio": 7.439741523844053
    },
    "exact_ratio": "1666759312871862525/224034572643413792",
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        7
      ],
      "a": 1,
      "blocks": 2,
      "path": "283018734495575359200/7",
      "mixed": "283018734495575359200/7",
      "reference": 1596246330084323268,
      "ratio": 25.328952695506825
    },
    "exact_ratio": "1241310239015681400/49007562765746767",
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "a": 2,
    "profiles": 40,
    "min": {
      "D": 21,
      "ext": [
        2,
        7
      ],
      "a": 2,
      "blocks": 2,
      "path": "149760636721163383677300",
      "mixed": "149760636721163383677300",
      "reference": 9585543725517353864130,
      "ratio": 15.623593299406753
    },
    "exact_ratio": "1476492524116764110/94504029631443891",
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "a": 3,
    "profiles": 53,
    "min": {
      "D": 17,
      "ext": [
        2,
        7
      ],
      "a": 3,
      "blocks": 2,
      "path": "19348463159245440/7",
      "mixed": "19348463159245440/7",
      "reference": 282490285676170,
      "ratio": 9.784641475335729
    },
    "exact_ratio": "10346771742912/1057450267237",
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "a": 4,
    "profiles": 38,
    "min": {
      "D": 17,
      "ext": [
        2,
        7
      ],
      "a": 4,
      "blocks": 2,
      "path": "2176702105415112",
      "mixed": "2176702105415112",
      "reference": 282490285676170,
      "ratio": 7.705405161826886
    },
    "exact_ratio": "5820059105388/755321619455",
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "a": 5,
    "profiles": 62,
    "min": {
      "D": 19,
      "ext": [
        2,
        7
      ],
      "a": 5,
      "blocks": 2,
      "path": "67924496278938086208/7",
      "mixed": "67924496278938086208/7",
      "reference": 1596246330084323268,
      "ratio": 6.078948646921638
    },
    "exact_ratio": "297914457363763536/49007562765746767",
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "a": 6,
    "profiles": 23,
    "min": {
      "D": 17,
      "ext": [
        2,
        7
      ],
      "a": 6,
      "blocks": 2,
      "path": "1498365833880960",
      "mixed": "1498365833880960",
      "reference": 282490285676170,
      "ratio": 5.304132247572567
    },
    "exact_ratio": "801265151808/151064323891",
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "a": 7,
    "profiles": 72,
    "min": {
      "D": 19,
      "ext": [
        2,
        7
      ],
      "a": 7,
      "blocks": 2,
      "path": "348506125005245990926/49",
      "mixed": "348506125005245990926/49",
      "reference": 1596246330084323268,
      "ratio": 4.455684416634196
    },
    "exact_ratio": "705477985840578929/158332125858566478",
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        3,
        6
      ],
      "a": 1,
      "blocks": 2,
      "path": "284033138561867744000/9",
      "mixed": "284033138561867744000/9",
      "reference": 1596246330084323268,
      "ratio": 19.770906922816955
    },
    "exact_ratio": "3737278138971944000/189029170667880387",
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        3,
        6
      ],
      "a": 2,
      "blocks": 2,
      "path": "49705799248326855200/3",
      "mixed": "49705799248326855200/3",
      "reference": 1596246330084323268,
      "ratio": 10.3797261344789
    },
    "exact_ratio": "654023674320090200/63009723555960129",
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        3,
        6
      ],
      "a": 3,
      "blocks": 2,
      "path": "312436452418054518400/27",
      "mixed": "312436452418054518400/27",
      "reference": 1596246330084323268,
      "ratio": 7.249332538366216
    },
    "exact_ratio": "4111005952869138400/567087512003641161",
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "a": 4,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        3,
        6
      ],
      "a": 4,
      "blocks": 2,
      "path": "81659527336536976400/9",
      "mixed": "81659527336536976400/9",
      "reference": 1596246330084323268,
      "ratio": 5.684135740309874
    },
    "exact_ratio": "46715976737149300/8218659594255669",
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "a": 5,
    "profiles": 64,
    "min": {
      "D": 19,
      "ext": [
        3,
        6
      ],
      "a": 5,
      "blocks": 2,
      "path": "22722651084949419520/3",
      "mixed": "22722651084949419520/3",
      "reference": 1596246330084323268,
      "ratio": 4.745017661476069
    },
    "exact_ratio": "298982251117755520/63009723555960129",
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "a": 6,
    "profiles": 28,
    "min": {
      "D": 19,
      "ext": [
        3,
        6
      ],
      "a": 6,
      "blocks": 2,
      "path": "177520711601167340000/27",
      "mixed": "177520711601167340000/27",
      "reference": 1596246330084323268,
      "ratio": 4.118938942253532
    },
    "exact_ratio": "2335798836857465000/567087512003641161",
    "bad": []
  },
  {
    "ext": [
      4,
      5
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 20,
      "ext": [
        4,
        5
      ],
      "a": 1,
      "blocks": 3,
      "path": "1189558986271548984000",
      "mixed": "1189558986271548984000",
      "reference": 94421386718750000000,
      "ratio": 12.598406225645157
    },
    "exact_ratio": "1634009596526853/129699707031250",
    "bad": []
  },
  {
    "ext": [
      4,
      5
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        4,
        5
      ],
      "a": 2,
      "blocks": 2,
      "path": "14938367881238231661",
      "mixed": "14938367881238231661",
      "reference": 1596246330084323268,
      "ratio": 9.358435223747138
    },
    "exact_ratio": "262076629495407573/28004321580426724",
    "bad": []
  },
  {
    "ext": [
      4,
      5
    ],
    "a": 3,
    "profiles": 55,
    "min": {
      "D": 20,
      "ext": [
        4,
        5
      ],
      "a": 3,
      "blocks": 3,
      "path": "434283439432470264000",
      "mixed": "434283439432470264000",
      "reference": 94421386718750000000,
      "ratio": 4.599418145870454
    },
    "exact_ratio": "596543186033613/129699707031250",
    "bad": []
  },
  {
    "ext": [
      4,
      5
    ],
    "a": 4,
    "profiles": 40,
    "min": {
      "D": 19,
      "ext": [
        4,
        5
      ],
      "a": 4,
      "blocks": 2,
      "path": "16361069584213301343/2",
      "mixed": "16361069584213301343/2",
      "reference": 1596246330084323268,
      "ratio": 5.124857384432956
    },
    "exact_ratio": "12479839499781313/2435158398297976",
    "bad": []
  },
  {
    "ext": [
      4,
      5
    ],
    "a": 5,
    "profiles": 66,
    "min": {
      "D": 17,
      "ext": [
        4,
        5
      ],
      "a": 5,
      "blocks": 2,
      "path": "6429333070624266/5",
      "mixed": "6429333070624266/5",
      "reference": 282490285676170,
      "ratio": 4.551896753005142
    },
    "exact_ratio": "17190730135359/3776608097275",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        6
      ],
      "a": 1,
      "blocks": 2,
      "path": "23687705764232985600",
      "mixed": "23687705764232985600",
      "reference": 1596246330084323268,
      "ratio": 14.839630524307397
    },
    "exact_ratio": "103893446334355200/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        6
      ],
      "a": 2,
      "blocks": 2,
      "path": "12436045526222317440",
      "mixed": "12436045526222317440",
      "reference": 1596246330084323268,
      "ratio": 7.790806025261384
    },
    "exact_ratio": "54544059325536480/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        6
      ],
      "a": 3,
      "blocks": 2,
      "path": "8685492113552094720",
      "mixed": "8685492113552094720",
      "reference": 1596246330084323268,
      "ratio": 5.441197858912712
    },
    "exact_ratio": "38094263655930240/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "a": 4,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        6
      ],
      "a": 4,
      "blocks": 2,
      "path": "6810215407216983360",
      "mixed": "6810215407216983360",
      "reference": 1596246330084323268,
      "ratio": 4.2663937757383765
    },
    "exact_ratio": "1298668079179440/304394799787247",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "a": 5,
    "profiles": 64,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        6
      ],
      "a": 5,
      "blocks": 2,
      "path": "5685049383415916544",
      "mixed": "5685049383415916544",
      "reference": 1596246330084323268,
      "ratio": 3.5615113258337754
    },
    "exact_ratio": "24934427120245248/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "a": 6,
    "profiles": 28,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        6
      ],
      "a": 6,
      "blocks": 2,
      "path": "4934938700881872000",
      "mixed": "4934938700881872000",
      "reference": 1596246330084323268,
      "ratio": 3.091589692564041
    },
    "exact_ratio": "21644467986324000/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      5
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        5
      ],
      "a": 1,
      "blocks": 2,
      "path": "18999513998395207200",
      "mixed": "18999513998395207200",
      "reference": 1596246330084323268,
      "ratio": 11.902620316371559
    },
    "exact_ratio": "83331201747347400/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      5
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        5
      ],
      "a": 2,
      "blocks": 2,
      "path": "9974744849157483780",
      "mixed": "9974744849157483780",
      "reference": 1596246330084323268,
      "ratio": 6.248875666095068
    },
    "exact_ratio": "43748880917357385/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      5
    ],
    "a": 3,
    "profiles": 55,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        5
      ],
      "a": 3,
      "blocks": 2,
      "path": "6966488466078242640",
      "mixed": "6966488466078242640",
      "reference": 1596246330084323268,
      "ratio": 4.364294116002905
    },
    "exact_ratio": "30554773974027380/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      5
    ],
    "a": 4,
    "profiles": 40,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        5
      ],
      "a": 4,
      "blocks": 2,
      "path": "5462360274538622070",
      "mixed": "5462360274538622070",
      "reference": 1596246330084323268,
      "ratio": 3.422003340956823
    },
    "exact_ratio": "2083280043683685/608789599574494",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      5
    ],
    "a": 5,
    "profiles": 67,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        5
      ],
      "a": 5,
      "blocks": 2,
      "path": "4559883359614849728",
      "mixed": "4559883359614849728",
      "reference": 1596246330084323268,
      "ratio": 2.8566288759291742
    },
    "exact_ratio": "19999488419363376/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      4,
      4
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        4,
        4
      ],
      "a": 1,
      "blocks": 2,
      "path": "17827466056935762600",
      "mixed": "17827466056935762600",
      "reference": 1596246330084323268,
      "ratio": 11.168367764387598
    },
    "exact_ratio": "78190640600595450/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      4,
      4
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        4,
        4
      ],
      "a": 2,
      "blocks": 2,
      "path": "9359419679891275365",
      "mixed": "9359419679891275365",
      "reference": 1596246330084323268,
      "ratio": 5.863393076303489
    },
    "exact_ratio": "164200345261250445/28004321580426724",
    "bad": []
  },
  {
    "ext": [
      2,
      4,
      4
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        2,
        4,
        4
      ],
      "a": 3,
      "blocks": 2,
      "path": "6536737554209779620",
      "mixed": "6536737554209779620",
      "reference": 1596246330084323268,
      "ratio": 4.095068180275453
    },
    "exact_ratio": "28669901553551665/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      4,
      4
    ],
    "a": 4,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        4,
        4
      ],
      "a": 4,
      "blocks": 2,
      "path": "10250792982738063495/2",
      "mixed": "10250792982738063495/2",
      "reference": 1596246330084323268,
      "ratio": 3.2109057322614345
    },
    "exact_ratio": "7819064060059545/2435158398297976",
    "bad": []
  },
  {
    "ext": [
      3,
      3,
      4
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        3,
        3,
        4
      ],
      "a": 1,
      "blocks": 2,
      "path": "142736247841479145000/9",
      "mixed": "142736247841479145000/9",
      "reference": 1596246330084323268,
      "ratio": 9.93554866476021
    },
    "exact_ratio": "1878108524229988750/189029170667880387",
    "bad": []
  },
  {
    "ext": [
      3,
      3,
      4
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        3,
        3,
        4
      ],
      "a": 2,
      "blocks": 2,
      "path": "24978843372258850375/3",
      "mixed": "24978843372258850375/3",
      "reference": 1596246330084323268,
      "ratio": 5.21616304899911
    },
    "exact_ratio": "1314675966960992125/252038894223840516",
    "bad": []
  },
  {
    "ext": [
      3,
      3,
      4
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        3,
        3,
        4
      ],
      "a": 3,
      "blocks": 2,
      "path": "157009872625627059500/27",
      "mixed": "157009872625627059500/27",
      "reference": 1596246330084323268,
      "ratio": 3.6430345104120767
    },
    "exact_ratio": "2065919376652987625/567087512003641161",
    "bad": []
  },
  {
    "ext": [
      3,
      3,
      4
    ],
    "a": 4,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        3,
        3,
        4
      ],
      "a": 4,
      "blocks": 2,
      "path": "82073342508850508375/18",
      "mixed": "82073342508850508375/18",
      "reference": 1596246330084323268,
      "ratio": 2.85647024111856
    },
    "exact_ratio": "187810852422998875/65749276754045352",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      5
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        5
      ],
      "a": 1,
      "blocks": 2,
      "path": "14260639078332155520",
      "mixed": "14260639078332155520",
      "reference": 1596246330084323268,
      "ratio": 8.933858646728305
    },
    "exact_ratio": "62546662624263840/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      5
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        5
      ],
      "a": 2,
      "blocks": 2,
      "path": "7486835516124381648",
      "mixed": "7486835516124381648",
      "reference": 1596246330084323268,
      "ratio": 4.69027578953236
    },
    "exact_ratio": "32836997877738516/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      5
    ],
    "a": 3,
    "profiles": 55,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        5
      ],
      "a": 3,
      "blocks": 2,
      "path": "5228900995388457024",
      "mixed": "5228900995388457024",
      "reference": 1596246330084323268,
      "ratio": 3.275748170467045
    },
    "exact_ratio": "22933776295563408/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      5
    ],
    "a": 4,
    "profiles": 40,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        5
      ],
      "a": 4,
      "blocks": 2,
      "path": "4099933735020494712",
      "mixed": "4099933735020494712",
      "reference": 1596246330084323268,
      "ratio": 2.5684843609343875
    },
    "exact_ratio": "781833282803298/304394799787247",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      5
    ],
    "a": 5,
    "profiles": 67,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        5
      ],
      "a": 5,
      "blocks": 2,
      "path": "17112766893998586624/5",
      "mixed": "17112766893998586624/5",
      "reference": 1596246330084323268,
      "ratio": 2.144126075214793
    },
    "exact_ratio": "75055995149116608/35005401975533405",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      3,
      4
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        3,
        4
      ],
      "a": 1,
      "blocks": 2,
      "path": "11903872406856948000",
      "mixed": "11903872406856948000",
      "reference": 1596246330084323268,
      "ratio": 7.457415677333532
    },
    "exact_ratio": "52209966696741000/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      3,
      4
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        3,
        4
      ],
      "a": 2,
      "blocks": 2,
      "path": "6249533013599897700",
      "mixed": "6249533013599897700",
      "reference": 1596246330084323268,
      "ratio": 3.9151432306001044
    },
    "exact_ratio": "27410232515789025/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      3,
      4
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        3,
        4
      ],
      "a": 3,
      "blocks": 2,
      "path": "4364753215847547600",
      "mixed": "4364753215847547600",
      "reference": 1596246330084323268,
      "ratio": 2.734385748355628
    },
    "exact_ratio": "19143654455471700/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      3,
      4
    ],
    "a": 4,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        3,
        4
      ],
      "a": 4,
      "blocks": 2,
      "path": "3422363316971372550",
      "mixed": "3422363316971372550",
      "reference": 1596246330084323268,
      "ratio": 2.1440070072333905
    },
    "exact_ratio": "1305249167418525/608789599574494",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      3,
      3
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        3,
        3
      ],
      "a": 1,
      "blocks": 2,
      "path": "31769594114160700000/3",
      "mixed": "31769594114160700000/3",
      "reference": 1596246330084323268,
      "ratio": 6.63422963306723
    },
    "exact_ratio": "418020975186325000/63009723555960129",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      3,
      3
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        3,
        3
      ],
      "a": 2,
      "blocks": 2,
      "path": "5559678969978122500",
      "mixed": "5559678969978122500",
      "reference": 1596246330084323268,
      "ratio": 3.482970557360296
    },
    "exact_ratio": "73153670657606875/21003241185320043",
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      3,
      3
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        2,
        3,
        3,
        3
      ],
      "a": 3,
      "blocks": 2,
      "path": "34946553525576770000/9",
      "mixed": "34946553525576770000/9",
      "reference": 1596246330084323268,
      "ratio": 2.4325508654579844
    },
    "exact_ratio": "459823072704957500/189029170667880387",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        4
      ],
      "a": 1,
      "blocks": 2,
      "path": "8934798439741276800",
      "mixed": "8934798439741276800",
      "reference": 1596246330084323268,
      "ratio": 5.5973807246086436
    },
    "exact_ratio": "39187712455005600/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        4
      ],
      "a": 2,
      "blocks": 2,
      "path": "4690769180864170320",
      "mixed": "4690769180864170320",
      "reference": 1596246330084323268,
      "ratio": 2.9386248804195376
    },
    "exact_ratio": "20573549038877940/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        4
      ],
      "a": 3,
      "blocks": 2,
      "path": "3276092761238468160",
      "mixed": "3276092761238468160",
      "reference": 1596246330084323268,
      "ratio": 2.0523729323565023
    },
    "exact_ratio": "14368827900168720/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "a": 4,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        4
      ],
      "a": 4,
      "blocks": 2,
      "path": "2568754551425617080",
      "mixed": "2568754551425617080",
      "reference": 1596246330084323268,
      "ratio": 1.6092469583249849
    },
    "exact_ratio": "489846405687570/304394799787247",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      3,
      3
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        3,
        3
      ],
      "a": 1,
      "blocks": 2,
      "path": "7948531654817040000",
      "mixed": "7948531654817040000",
      "reference": 1596246330084323268,
      "ratio": 4.979514442734632
    },
    "exact_ratio": "34861980942180000/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      3,
      3
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        3,
        3
      ],
      "a": 2,
      "blocks": 2,
      "path": "4172979118778946000",
      "mixed": "4172979118778946000",
      "reference": 1596246330084323268,
      "ratio": 2.6142450824356818
    },
    "exact_ratio": "18302539994644500/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      3,
      3
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        3,
        3
      ],
      "a": 3,
      "blocks": 2,
      "path": "2914461606766248000",
      "mixed": "2914461606766248000",
      "reference": 1596246330084323268,
      "ratio": 1.8258219623360317
    },
    "exact_ratio": "12782726345466000/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      2,
      3
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        2,
        3
      ],
      "a": 1,
      "blocks": 2,
      "path": "5966002137824064000",
      "mixed": "5966002137824064000",
      "reference": 1596246330084323268,
      "ratio": 3.7375197207243724
    },
    "exact_ratio": "26166676043088000/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      2,
      3
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        2,
        3
      ],
      "a": 2,
      "blocks": 2,
      "path": "3132151122357633600",
      "mixed": "3132151122357633600",
      "reference": 1596246330084323268,
      "ratio": 1.9621978533802955
    },
    "exact_ratio": "13737504922621200/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      2,
      3
    ],
    "a": 3,
    "profiles": 56,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        2,
        3
      ],
      "a": 3,
      "blocks": 2,
      "path": "2187534117202156800",
      "mixed": "2187534117202156800",
      "reference": 1596246330084323268,
      "ratio": 1.3704238975989365
    },
    "exact_ratio": "9594447882465600/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "a": 1,
    "profiles": 84,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "a": 1,
      "blocks": 2,
      "path": "4477956816961382400",
      "mixed": "4477956816961382400",
      "reference": 1596246330084323268,
      "ratio": 2.8053043772541235
    },
    "exact_ratio": "19640161477900800/7001080395106681",
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "a": 2,
    "profiles": 42,
    "min": {
      "D": 19,
      "ext": [
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "a": 2,
      "blocks": 2,
      "path": "2350927328904725760",
      "mixed": "2350927328904725760",
      "reference": 1596246330084323268,
      "ratio": 1.4727847980584148
    },
    "exact_ratio": "10311084775897920/7001080395106681",
    "bad": []
  }
]

```

### `closest_replay_log.txt`

```text
{'D': 19, 'a': 1, 'ext': [8], 'blocks': 2, 'path': '70374282099034195500', 'mixed': '70374282099034195500', 'reference': 1596246330084323268, 'ratio': '308659132013307875/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [8], 'blocks': 2, 'path': '73892996203985905275/2', 'mixed': '73892996203985905275/2', 'reference': 1596246330084323268, 'ratio': '1296368354455893075/56008643160853448'}
{'D': 19, 'a': 3, 'ext': [8], 'blocks': 2, 'path': '25803903436312538350', 'mixed': '25803903436312538350', 'reference': 1596246330084323268, 'ratio': '679050090429277325/42006482370640086'}
{'D': 19, 'a': 4, 'ext': [8], 'blocks': 2, 'path': '80930424413889324825/4', 'mixed': '80930424413889324825/4', 'reference': 1596246330084323268, 'ratio': '61731826402661575/4870316796595952'}
{'D': 17, 'a': 5, 'ext': [8], 'blocks': 2, 'path': '15851631536194311/5', 'mixed': '15851631536194311/5', 'reference': 282490285676170, 'ratio': '6520621775481/581016630350'}
{'D': 17, 'a': 6, 'ext': [8], 'blocks': 2, 'path': '2603930902282710', 'mixed': '2603930902282710', 'reference': 282490285676170, 'ratio': '107113570641/11620332607'}
{'D': 17, 'a': 7, 'ext': [8], 'blocks': 2, 'path': '17292688948575612/7', 'mixed': '17292688948575612/7', 'reference': 282490285676170, 'ratio': '3556702786626/406711641245'}
{'D': 19, 'a': 8, 'ext': [8], 'blocks': 2, 'path': '95005280833696163925/8', 'mixed': '95005280833696163925/8', 'reference': 1596246330084323268, 'ratio': '1666759312871862525/224034572643413792'}
{'D': 19, 'a': 1, 'ext': [2, 7], 'blocks': 2, 'path': '283018734495575359200/7', 'mixed': '283018734495575359200/7', 'reference': 1596246330084323268, 'ratio': '1241310239015681400/49007562765746767'}
{'D': 21, 'a': 2, 'ext': [2, 7], 'blocks': 2, 'path': '149760636721163383677300', 'mixed': '149760636721163383677300', 'reference': 9585543725517353864130, 'ratio': '1476492524116764110/94504029631443891'}
{'D': 17, 'a': 3, 'ext': [2, 7], 'blocks': 2, 'path': '19348463159245440/7', 'mixed': '19348463159245440/7', 'reference': 282490285676170, 'ratio': '10346771742912/1057450267237'}
{'D': 17, 'a': 4, 'ext': [2, 7], 'blocks': 2, 'path': '2176702105415112', 'mixed': '2176702105415112', 'reference': 282490285676170, 'ratio': '5820059105388/755321619455'}
{'D': 19, 'a': 5, 'ext': [2, 7], 'blocks': 2, 'path': '67924496278938086208/7', 'mixed': '67924496278938086208/7', 'reference': 1596246330084323268, 'ratio': '297914457363763536/49007562765746767'}
{'D': 17, 'a': 6, 'ext': [2, 7], 'blocks': 2, 'path': '1498365833880960', 'mixed': '1498365833880960', 'reference': 282490285676170, 'ratio': '801265151808/151064323891'}
{'D': 19, 'a': 7, 'ext': [2, 7], 'blocks': 2, 'path': '348506125005245990926/49', 'mixed': '348506125005245990926/49', 'reference': 1596246330084323268, 'ratio': '705477985840578929/158332125858566478'}
{'D': 19, 'a': 1, 'ext': [3, 6], 'blocks': 2, 'path': '284033138561867744000/9', 'mixed': '284033138561867744000/9', 'reference': 1596246330084323268, 'ratio': '3737278138971944000/189029170667880387'}
{'D': 19, 'a': 2, 'ext': [3, 6], 'blocks': 2, 'path': '49705799248326855200/3', 'mixed': '49705799248326855200/3', 'reference': 1596246330084323268, 'ratio': '654023674320090200/63009723555960129'}
{'D': 19, 'a': 3, 'ext': [3, 6], 'blocks': 2, 'path': '312436452418054518400/27', 'mixed': '312436452418054518400/27', 'reference': 1596246330084323268, 'ratio': '4111005952869138400/567087512003641161'}
{'D': 19, 'a': 4, 'ext': [3, 6], 'blocks': 2, 'path': '81659527336536976400/9', 'mixed': '81659527336536976400/9', 'reference': 1596246330084323268, 'ratio': '46715976737149300/8218659594255669'}
{'D': 19, 'a': 5, 'ext': [3, 6], 'blocks': 2, 'path': '22722651084949419520/3', 'mixed': '22722651084949419520/3', 'reference': 1596246330084323268, 'ratio': '298982251117755520/63009723555960129'}
{'D': 19, 'a': 6, 'ext': [3, 6], 'blocks': 2, 'path': '177520711601167340000/27', 'mixed': '177520711601167340000/27', 'reference': 1596246330084323268, 'ratio': '2335798836857465000/567087512003641161'}
{'D': 20, 'a': 1, 'ext': [4, 5], 'blocks': 3, 'path': '1189558986271548984000', 'mixed': '1189558986271548984000', 'reference': 94421386718750000000, 'ratio': '1634009596526853/129699707031250'}
{'D': 19, 'a': 2, 'ext': [4, 5], 'blocks': 2, 'path': '14938367881238231661', 'mixed': '14938367881238231661', 'reference': 1596246330084323268, 'ratio': '262076629495407573/28004321580426724'}
{'D': 20, 'a': 3, 'ext': [4, 5], 'blocks': 3, 'path': '434283439432470264000', 'mixed': '434283439432470264000', 'reference': 94421386718750000000, 'ratio': '596543186033613/129699707031250'}
{'D': 19, 'a': 4, 'ext': [4, 5], 'blocks': 2, 'path': '16361069584213301343/2', 'mixed': '16361069584213301343/2', 'reference': 1596246330084323268, 'ratio': '12479839499781313/2435158398297976'}
{'D': 17, 'a': 5, 'ext': [4, 5], 'blocks': 2, 'path': '6429333070624266/5', 'mixed': '6429333070624266/5', 'reference': 282490285676170, 'ratio': '17190730135359/3776608097275'}
{'D': 19, 'a': 1, 'ext': [2, 2, 6], 'blocks': 2, 'path': '23687705764232985600', 'mixed': '23687705764232985600', 'reference': 1596246330084323268, 'ratio': '103893446334355200/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 2, 6], 'blocks': 2, 'path': '12436045526222317440', 'mixed': '12436045526222317440', 'reference': 1596246330084323268, 'ratio': '54544059325536480/7001080395106681'}
{'D': 19, 'a': 3, 'ext': [2, 2, 6], 'blocks': 2, 'path': '8685492113552094720', 'mixed': '8685492113552094720', 'reference': 1596246330084323268, 'ratio': '38094263655930240/7001080395106681'}
{'D': 19, 'a': 4, 'ext': [2, 2, 6], 'blocks': 2, 'path': '6810215407216983360', 'mixed': '6810215407216983360', 'reference': 1596246330084323268, 'ratio': '1298668079179440/304394799787247'}
{'D': 19, 'a': 5, 'ext': [2, 2, 6], 'blocks': 2, 'path': '5685049383415916544', 'mixed': '5685049383415916544', 'reference': 1596246330084323268, 'ratio': '24934427120245248/7001080395106681'}
{'D': 19, 'a': 6, 'ext': [2, 2, 6], 'blocks': 2, 'path': '4934938700881872000', 'mixed': '4934938700881872000', 'reference': 1596246330084323268, 'ratio': '21644467986324000/7001080395106681'}
{'D': 19, 'a': 1, 'ext': [2, 3, 5], 'blocks': 2, 'path': '18999513998395207200', 'mixed': '18999513998395207200', 'reference': 1596246330084323268, 'ratio': '83331201747347400/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 3, 5], 'blocks': 2, 'path': '9974744849157483780', 'mixed': '9974744849157483780', 'reference': 1596246330084323268, 'ratio': '43748880917357385/7001080395106681'}
{'D': 19, 'a': 3, 'ext': [2, 3, 5], 'blocks': 2, 'path': '6966488466078242640', 'mixed': '6966488466078242640', 'reference': 1596246330084323268, 'ratio': '30554773974027380/7001080395106681'}
{'D': 19, 'a': 4, 'ext': [2, 3, 5], 'blocks': 2, 'path': '5462360274538622070', 'mixed': '5462360274538622070', 'reference': 1596246330084323268, 'ratio': '2083280043683685/608789599574494'}
{'D': 19, 'a': 5, 'ext': [2, 3, 5], 'blocks': 2, 'path': '4559883359614849728', 'mixed': '4559883359614849728', 'reference': 1596246330084323268, 'ratio': '19999488419363376/7001080395106681'}
{'D': 19, 'a': 1, 'ext': [2, 4, 4], 'blocks': 2, 'path': '17827466056935762600', 'mixed': '17827466056935762600', 'reference': 1596246330084323268, 'ratio': '78190640600595450/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 4, 4], 'blocks': 2, 'path': '9359419679891275365', 'mixed': '9359419679891275365', 'reference': 1596246330084323268, 'ratio': '164200345261250445/28004321580426724'}
{'D': 19, 'a': 3, 'ext': [2, 4, 4], 'blocks': 2, 'path': '6536737554209779620', 'mixed': '6536737554209779620', 'reference': 1596246330084323268, 'ratio': '28669901553551665/7001080395106681'}
{'D': 19, 'a': 4, 'ext': [2, 4, 4], 'blocks': 2, 'path': '10250792982738063495/2', 'mixed': '10250792982738063495/2', 'reference': 1596246330084323268, 'ratio': '7819064060059545/2435158398297976'}
{'D': 19, 'a': 1, 'ext': [3, 3, 4], 'blocks': 2, 'path': '142736247841479145000/9', 'mixed': '142736247841479145000/9', 'reference': 1596246330084323268, 'ratio': '1878108524229988750/189029170667880387'}
{'D': 19, 'a': 2, 'ext': [3, 3, 4], 'blocks': 2, 'path': '24978843372258850375/3', 'mixed': '24978843372258850375/3', 'reference': 1596246330084323268, 'ratio': '1314675966960992125/252038894223840516'}
{'D': 19, 'a': 3, 'ext': [3, 3, 4], 'blocks': 2, 'path': '157009872625627059500/27', 'mixed': '157009872625627059500/27', 'reference': 1596246330084323268, 'ratio': '2065919376652987625/567087512003641161'}
{'D': 19, 'a': 4, 'ext': [3, 3, 4], 'blocks': 2, 'path': '82073342508850508375/18', 'mixed': '82073342508850508375/18', 'reference': 1596246330084323268, 'ratio': '187810852422998875/65749276754045352'}
{'D': 19, 'a': 1, 'ext': [2, 2, 2, 5], 'blocks': 2, 'path': '14260639078332155520', 'mixed': '14260639078332155520', 'reference': 1596246330084323268, 'ratio': '62546662624263840/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 2, 2, 5], 'blocks': 2, 'path': '7486835516124381648', 'mixed': '7486835516124381648', 'reference': 1596246330084323268, 'ratio': '32836997877738516/7001080395106681'}
{'D': 19, 'a': 3, 'ext': [2, 2, 2, 5], 'blocks': 2, 'path': '5228900995388457024', 'mixed': '5228900995388457024', 'reference': 1596246330084323268, 'ratio': '22933776295563408/7001080395106681'}
{'D': 19, 'a': 4, 'ext': [2, 2, 2, 5], 'blocks': 2, 'path': '4099933735020494712', 'mixed': '4099933735020494712', 'reference': 1596246330084323268, 'ratio': '781833282803298/304394799787247'}
{'D': 19, 'a': 5, 'ext': [2, 2, 2, 5], 'blocks': 2, 'path': '17112766893998586624/5', 'mixed': '17112766893998586624/5', 'reference': 1596246330084323268, 'ratio': '75055995149116608/35005401975533405'}
{'D': 19, 'a': 1, 'ext': [2, 2, 3, 4], 'blocks': 2, 'path': '11903872406856948000', 'mixed': '11903872406856948000', 'reference': 1596246330084323268, 'ratio': '52209966696741000/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 2, 3, 4], 'blocks': 2, 'path': '6249533013599897700', 'mixed': '6249533013599897700', 'reference': 1596246330084323268, 'ratio': '27410232515789025/7001080395106681'}
{'D': 19, 'a': 3, 'ext': [2, 2, 3, 4], 'blocks': 2, 'path': '4364753215847547600', 'mixed': '4364753215847547600', 'reference': 1596246330084323268, 'ratio': '19143654455471700/7001080395106681'}
{'D': 19, 'a': 4, 'ext': [2, 2, 3, 4], 'blocks': 2, 'path': '3422363316971372550', 'mixed': '3422363316971372550', 'reference': 1596246330084323268, 'ratio': '1305249167418525/608789599574494'}
{'D': 19, 'a': 1, 'ext': [2, 3, 3, 3], 'blocks': 2, 'path': '31769594114160700000/3', 'mixed': '31769594114160700000/3', 'reference': 1596246330084323268, 'ratio': '418020975186325000/63009723555960129'}
{'D': 19, 'a': 2, 'ext': [2, 3, 3, 3], 'blocks': 2, 'path': '5559678969978122500', 'mixed': '5559678969978122500', 'reference': 1596246330084323268, 'ratio': '73153670657606875/21003241185320043'}
{'D': 19, 'a': 3, 'ext': [2, 3, 3, 3], 'blocks': 2, 'path': '34946553525576770000/9', 'mixed': '34946553525576770000/9', 'reference': 1596246330084323268, 'ratio': '459823072704957500/189029170667880387'}
{'D': 19, 'a': 1, 'ext': [2, 2, 2, 2, 4], 'blocks': 2, 'path': '8934798439741276800', 'mixed': '8934798439741276800', 'reference': 1596246330084323268, 'ratio': '39187712455005600/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 2, 2, 2, 4], 'blocks': 2, 'path': '4690769180864170320', 'mixed': '4690769180864170320', 'reference': 1596246330084323268, 'ratio': '20573549038877940/7001080395106681'}
{'D': 19, 'a': 3, 'ext': [2, 2, 2, 2, 4], 'blocks': 2, 'path': '3276092761238468160', 'mixed': '3276092761238468160', 'reference': 1596246330084323268, 'ratio': '14368827900168720/7001080395106681'}
{'D': 19, 'a': 4, 'ext': [2, 2, 2, 2, 4], 'blocks': 2, 'path': '2568754551425617080', 'mixed': '2568754551425617080', 'reference': 1596246330084323268, 'ratio': '489846405687570/304394799787247'}
{'D': 19, 'a': 1, 'ext': [2, 2, 2, 3, 3], 'blocks': 2, 'path': '7948531654817040000', 'mixed': '7948531654817040000', 'reference': 1596246330084323268, 'ratio': '34861980942180000/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 2, 2, 3, 3], 'blocks': 2, 'path': '4172979118778946000', 'mixed': '4172979118778946000', 'reference': 1596246330084323268, 'ratio': '18302539994644500/7001080395106681'}
{'D': 19, 'a': 3, 'ext': [2, 2, 2, 3, 3], 'blocks': 2, 'path': '2914461606766248000', 'mixed': '2914461606766248000', 'reference': 1596246330084323268, 'ratio': '12782726345466000/7001080395106681'}
{'D': 19, 'a': 1, 'ext': [2, 2, 2, 2, 2, 3], 'blocks': 2, 'path': '5966002137824064000', 'mixed': '5966002137824064000', 'reference': 1596246330084323268, 'ratio': '26166676043088000/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 2, 2, 2, 2, 3], 'blocks': 2, 'path': '3132151122357633600', 'mixed': '3132151122357633600', 'reference': 1596246330084323268, 'ratio': '13737504922621200/7001080395106681'}
{'D': 19, 'a': 3, 'ext': [2, 2, 2, 2, 2, 3], 'blocks': 2, 'path': '2187534117202156800', 'mixed': '2187534117202156800', 'reference': 1596246330084323268, 'ratio': '9594447882465600/7001080395106681'}
{'D': 19, 'a': 1, 'ext': [2, 2, 2, 2, 2, 2, 2], 'blocks': 2, 'path': '4477956816961382400', 'mixed': '4477956816961382400', 'reference': 1596246330084323268, 'ratio': '19640161477900800/7001080395106681'}
{'D': 19, 'a': 2, 'ext': [2, 2, 2, 2, 2, 2, 2], 'blocks': 2, 'path': '2350927328904725760', 'mixed': '2350927328904725760', 'reference': 1596246330084323268, 'ratio': '10311084775897920/7001080395106681'}
[
  {
    "D": 19,
    "a": 1,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "70374282099034195500",
    "mixed": "70374282099034195500",
    "reference": 1596246330084323268,
    "ratio": "308659132013307875/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "73892996203985905275/2",
    "mixed": "73892996203985905275/2",
    "reference": 1596246330084323268,
    "ratio": "1296368354455893075/56008643160853448"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "25803903436312538350",
    "mixed": "25803903436312538350",
    "reference": 1596246330084323268,
    "ratio": "679050090429277325/42006482370640086"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "80930424413889324825/4",
    "mixed": "80930424413889324825/4",
    "reference": 1596246330084323268,
    "ratio": "61731826402661575/4870316796595952"
  },
  {
    "D": 17,
    "a": 5,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "15851631536194311/5",
    "mixed": "15851631536194311/5",
    "reference": 282490285676170,
    "ratio": "6520621775481/581016630350"
  },
  {
    "D": 17,
    "a": 6,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "2603930902282710",
    "mixed": "2603930902282710",
    "reference": 282490285676170,
    "ratio": "107113570641/11620332607"
  },
  {
    "D": 17,
    "a": 7,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "17292688948575612/7",
    "mixed": "17292688948575612/7",
    "reference": 282490285676170,
    "ratio": "3556702786626/406711641245"
  },
  {
    "D": 19,
    "a": 8,
    "ext": [
      8
    ],
    "blocks": 2,
    "path": "95005280833696163925/8",
    "mixed": "95005280833696163925/8",
    "reference": 1596246330084323268,
    "ratio": "1666759312871862525/224034572643413792"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      7
    ],
    "blocks": 2,
    "path": "283018734495575359200/7",
    "mixed": "283018734495575359200/7",
    "reference": 1596246330084323268,
    "ratio": "1241310239015681400/49007562765746767"
  },
  {
    "D": 21,
    "a": 2,
    "ext": [
      2,
      7
    ],
    "blocks": 2,
    "path": "149760636721163383677300",
    "mixed": "149760636721163383677300",
    "reference": 9585543725517353864130,
    "ratio": "1476492524116764110/94504029631443891"
  },
  {
    "D": 17,
    "a": 3,
    "ext": [
      2,
      7
    ],
    "blocks": 2,
    "path": "19348463159245440/7",
    "mixed": "19348463159245440/7",
    "reference": 282490285676170,
    "ratio": "10346771742912/1057450267237"
  },
  {
    "D": 17,
    "a": 4,
    "ext": [
      2,
      7
    ],
    "blocks": 2,
    "path": "2176702105415112",
    "mixed": "2176702105415112",
    "reference": 282490285676170,
    "ratio": "5820059105388/755321619455"
  },
  {
    "D": 19,
    "a": 5,
    "ext": [
      2,
      7
    ],
    "blocks": 2,
    "path": "67924496278938086208/7",
    "mixed": "67924496278938086208/7",
    "reference": 1596246330084323268,
    "ratio": "297914457363763536/49007562765746767"
  },
  {
    "D": 17,
    "a": 6,
    "ext": [
      2,
      7
    ],
    "blocks": 2,
    "path": "1498365833880960",
    "mixed": "1498365833880960",
    "reference": 282490285676170,
    "ratio": "801265151808/151064323891"
  },
  {
    "D": 19,
    "a": 7,
    "ext": [
      2,
      7
    ],
    "blocks": 2,
    "path": "348506125005245990926/49",
    "mixed": "348506125005245990926/49",
    "reference": 1596246330084323268,
    "ratio": "705477985840578929/158332125858566478"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      3,
      6
    ],
    "blocks": 2,
    "path": "284033138561867744000/9",
    "mixed": "284033138561867744000/9",
    "reference": 1596246330084323268,
    "ratio": "3737278138971944000/189029170667880387"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      3,
      6
    ],
    "blocks": 2,
    "path": "49705799248326855200/3",
    "mixed": "49705799248326855200/3",
    "reference": 1596246330084323268,
    "ratio": "654023674320090200/63009723555960129"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      3,
      6
    ],
    "blocks": 2,
    "path": "312436452418054518400/27",
    "mixed": "312436452418054518400/27",
    "reference": 1596246330084323268,
    "ratio": "4111005952869138400/567087512003641161"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      3,
      6
    ],
    "blocks": 2,
    "path": "81659527336536976400/9",
    "mixed": "81659527336536976400/9",
    "reference": 1596246330084323268,
    "ratio": "46715976737149300/8218659594255669"
  },
  {
    "D": 19,
    "a": 5,
    "ext": [
      3,
      6
    ],
    "blocks": 2,
    "path": "22722651084949419520/3",
    "mixed": "22722651084949419520/3",
    "reference": 1596246330084323268,
    "ratio": "298982251117755520/63009723555960129"
  },
  {
    "D": 19,
    "a": 6,
    "ext": [
      3,
      6
    ],
    "blocks": 2,
    "path": "177520711601167340000/27",
    "mixed": "177520711601167340000/27",
    "reference": 1596246330084323268,
    "ratio": "2335798836857465000/567087512003641161"
  },
  {
    "D": 20,
    "a": 1,
    "ext": [
      4,
      5
    ],
    "blocks": 3,
    "path": "1189558986271548984000",
    "mixed": "1189558986271548984000",
    "reference": 94421386718750000000,
    "ratio": "1634009596526853/129699707031250"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      4,
      5
    ],
    "blocks": 2,
    "path": "14938367881238231661",
    "mixed": "14938367881238231661",
    "reference": 1596246330084323268,
    "ratio": "262076629495407573/28004321580426724"
  },
  {
    "D": 20,
    "a": 3,
    "ext": [
      4,
      5
    ],
    "blocks": 3,
    "path": "434283439432470264000",
    "mixed": "434283439432470264000",
    "reference": 94421386718750000000,
    "ratio": "596543186033613/129699707031250"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      4,
      5
    ],
    "blocks": 2,
    "path": "16361069584213301343/2",
    "mixed": "16361069584213301343/2",
    "reference": 1596246330084323268,
    "ratio": "12479839499781313/2435158398297976"
  },
  {
    "D": 17,
    "a": 5,
    "ext": [
      4,
      5
    ],
    "blocks": 2,
    "path": "6429333070624266/5",
    "mixed": "6429333070624266/5",
    "reference": 282490285676170,
    "ratio": "17190730135359/3776608097275"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      2,
      6
    ],
    "blocks": 2,
    "path": "23687705764232985600",
    "mixed": "23687705764232985600",
    "reference": 1596246330084323268,
    "ratio": "103893446334355200/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      2,
      6
    ],
    "blocks": 2,
    "path": "12436045526222317440",
    "mixed": "12436045526222317440",
    "reference": 1596246330084323268,
    "ratio": "54544059325536480/7001080395106681"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      2,
      6
    ],
    "blocks": 2,
    "path": "8685492113552094720",
    "mixed": "8685492113552094720",
    "reference": 1596246330084323268,
    "ratio": "38094263655930240/7001080395106681"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      2,
      2,
      6
    ],
    "blocks": 2,
    "path": "6810215407216983360",
    "mixed": "6810215407216983360",
    "reference": 1596246330084323268,
    "ratio": "1298668079179440/304394799787247"
  },
  {
    "D": 19,
    "a": 5,
    "ext": [
      2,
      2,
      6
    ],
    "blocks": 2,
    "path": "5685049383415916544",
    "mixed": "5685049383415916544",
    "reference": 1596246330084323268,
    "ratio": "24934427120245248/7001080395106681"
  },
  {
    "D": 19,
    "a": 6,
    "ext": [
      2,
      2,
      6
    ],
    "blocks": 2,
    "path": "4934938700881872000",
    "mixed": "4934938700881872000",
    "reference": 1596246330084323268,
    "ratio": "21644467986324000/7001080395106681"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      3,
      5
    ],
    "blocks": 2,
    "path": "18999513998395207200",
    "mixed": "18999513998395207200",
    "reference": 1596246330084323268,
    "ratio": "83331201747347400/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      3,
      5
    ],
    "blocks": 2,
    "path": "9974744849157483780",
    "mixed": "9974744849157483780",
    "reference": 1596246330084323268,
    "ratio": "43748880917357385/7001080395106681"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      3,
      5
    ],
    "blocks": 2,
    "path": "6966488466078242640",
    "mixed": "6966488466078242640",
    "reference": 1596246330084323268,
    "ratio": "30554773974027380/7001080395106681"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      2,
      3,
      5
    ],
    "blocks": 2,
    "path": "5462360274538622070",
    "mixed": "5462360274538622070",
    "reference": 1596246330084323268,
    "ratio": "2083280043683685/608789599574494"
  },
  {
    "D": 19,
    "a": 5,
    "ext": [
      2,
      3,
      5
    ],
    "blocks": 2,
    "path": "4559883359614849728",
    "mixed": "4559883359614849728",
    "reference": 1596246330084323268,
    "ratio": "19999488419363376/7001080395106681"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      4,
      4
    ],
    "blocks": 2,
    "path": "17827466056935762600",
    "mixed": "17827466056935762600",
    "reference": 1596246330084323268,
    "ratio": "78190640600595450/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      4,
      4
    ],
    "blocks": 2,
    "path": "9359419679891275365",
    "mixed": "9359419679891275365",
    "reference": 1596246330084323268,
    "ratio": "164200345261250445/28004321580426724"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      4,
      4
    ],
    "blocks": 2,
    "path": "6536737554209779620",
    "mixed": "6536737554209779620",
    "reference": 1596246330084323268,
    "ratio": "28669901553551665/7001080395106681"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      2,
      4,
      4
    ],
    "blocks": 2,
    "path": "10250792982738063495/2",
    "mixed": "10250792982738063495/2",
    "reference": 1596246330084323268,
    "ratio": "7819064060059545/2435158398297976"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      3,
      3,
      4
    ],
    "blocks": 2,
    "path": "142736247841479145000/9",
    "mixed": "142736247841479145000/9",
    "reference": 1596246330084323268,
    "ratio": "1878108524229988750/189029170667880387"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      3,
      3,
      4
    ],
    "blocks": 2,
    "path": "24978843372258850375/3",
    "mixed": "24978843372258850375/3",
    "reference": 1596246330084323268,
    "ratio": "1314675966960992125/252038894223840516"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      3,
      3,
      4
    ],
    "blocks": 2,
    "path": "157009872625627059500/27",
    "mixed": "157009872625627059500/27",
    "reference": 1596246330084323268,
    "ratio": "2065919376652987625/567087512003641161"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      3,
      3,
      4
    ],
    "blocks": 2,
    "path": "82073342508850508375/18",
    "mixed": "82073342508850508375/18",
    "reference": 1596246330084323268,
    "ratio": "187810852422998875/65749276754045352"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      2,
      2,
      5
    ],
    "blocks": 2,
    "path": "14260639078332155520",
    "mixed": "14260639078332155520",
    "reference": 1596246330084323268,
    "ratio": "62546662624263840/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      2,
      2,
      5
    ],
    "blocks": 2,
    "path": "7486835516124381648",
    "mixed": "7486835516124381648",
    "reference": 1596246330084323268,
    "ratio": "32836997877738516/7001080395106681"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      2,
      2,
      5
    ],
    "blocks": 2,
    "path": "5228900995388457024",
    "mixed": "5228900995388457024",
    "reference": 1596246330084323268,
    "ratio": "22933776295563408/7001080395106681"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      2,
      2,
      2,
      5
    ],
    "blocks": 2,
    "path": "4099933735020494712",
    "mixed": "4099933735020494712",
    "reference": 1596246330084323268,
    "ratio": "781833282803298/304394799787247"
  },
  {
    "D": 19,
    "a": 5,
    "ext": [
      2,
      2,
      2,
      5
    ],
    "blocks": 2,
    "path": "17112766893998586624/5",
    "mixed": "17112766893998586624/5",
    "reference": 1596246330084323268,
    "ratio": "75055995149116608/35005401975533405"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      2,
      3,
      4
    ],
    "blocks": 2,
    "path": "11903872406856948000",
    "mixed": "11903872406856948000",
    "reference": 1596246330084323268,
    "ratio": "52209966696741000/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      2,
      3,
      4
    ],
    "blocks": 2,
    "path": "6249533013599897700",
    "mixed": "6249533013599897700",
    "reference": 1596246330084323268,
    "ratio": "27410232515789025/7001080395106681"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      2,
      3,
      4
    ],
    "blocks": 2,
    "path": "4364753215847547600",
    "mixed": "4364753215847547600",
    "reference": 1596246330084323268,
    "ratio": "19143654455471700/7001080395106681"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      2,
      2,
      3,
      4
    ],
    "blocks": 2,
    "path": "3422363316971372550",
    "mixed": "3422363316971372550",
    "reference": 1596246330084323268,
    "ratio": "1305249167418525/608789599574494"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      3,
      3,
      3
    ],
    "blocks": 2,
    "path": "31769594114160700000/3",
    "mixed": "31769594114160700000/3",
    "reference": 1596246330084323268,
    "ratio": "418020975186325000/63009723555960129"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      3,
      3,
      3
    ],
    "blocks": 2,
    "path": "5559678969978122500",
    "mixed": "5559678969978122500",
    "reference": 1596246330084323268,
    "ratio": "73153670657606875/21003241185320043"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      3,
      3,
      3
    ],
    "blocks": 2,
    "path": "34946553525576770000/9",
    "mixed": "34946553525576770000/9",
    "reference": 1596246330084323268,
    "ratio": "459823072704957500/189029170667880387"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "blocks": 2,
    "path": "8934798439741276800",
    "mixed": "8934798439741276800",
    "reference": 1596246330084323268,
    "ratio": "39187712455005600/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "blocks": 2,
    "path": "4690769180864170320",
    "mixed": "4690769180864170320",
    "reference": 1596246330084323268,
    "ratio": "20573549038877940/7001080395106681"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "blocks": 2,
    "path": "3276092761238468160",
    "mixed": "3276092761238468160",
    "reference": 1596246330084323268,
    "ratio": "14368827900168720/7001080395106681"
  },
  {
    "D": 19,
    "a": 4,
    "ext": [
      2,
      2,
      2,
      2,
      4
    ],
    "blocks": 2,
    "path": "2568754551425617080",
    "mixed": "2568754551425617080",
    "reference": 1596246330084323268,
    "ratio": "489846405687570/304394799787247"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      2,
      2,
      3,
      3
    ],
    "blocks": 2,
    "path": "7948531654817040000",
    "mixed": "7948531654817040000",
    "reference": 1596246330084323268,
    "ratio": "34861980942180000/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      2,
      2,
      3,
      3
    ],
    "blocks": 2,
    "path": "4172979118778946000",
    "mixed": "4172979118778946000",
    "reference": 1596246330084323268,
    "ratio": "18302539994644500/7001080395106681"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      2,
      2,
      3,
      3
    ],
    "blocks": 2,
    "path": "2914461606766248000",
    "mixed": "2914461606766248000",
    "reference": 1596246330084323268,
    "ratio": "12782726345466000/7001080395106681"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      3
    ],
    "blocks": 2,
    "path": "5966002137824064000",
    "mixed": "5966002137824064000",
    "reference": 1596246330084323268,
    "ratio": "26166676043088000/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      3
    ],
    "blocks": 2,
    "path": "3132151122357633600",
    "mixed": "3132151122357633600",
    "reference": 1596246330084323268,
    "ratio": "13737504922621200/7001080395106681"
  },
  {
    "D": 19,
    "a": 3,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      3
    ],
    "blocks": 2,
    "path": "2187534117202156800",
    "mixed": "2187534117202156800",
    "reference": 1596246330084323268,
    "ratio": "9594447882465600/7001080395106681"
  },
  {
    "D": 19,
    "a": 1,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "blocks": 2,
    "path": "4477956816961382400",
    "mixed": "4477956816961382400",
    "reference": 1596246330084323268,
    "ratio": "19640161477900800/7001080395106681"
  },
  {
    "D": 19,
    "a": 2,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "blocks": 2,
    "path": "2350927328904725760",
    "mixed": "2350927328904725760",
    "reference": 1596246330084323268,
    "ratio": "10311084775897920/7001080395106681"
  }
]

```

## Next falsifiable question

Can all58 inverse-inadmissible small-complement profiles be resolved by the reusable exact support-aware Hall row box and marked positive-class determinant argument, when combined with the finite tiny and parametric residual inventory? Required: complete deduplicated inventory, exact paid cycle/path or graph certificate, independent replay. Next executable action: assemble the joint residual inventory and run matching and baseline/marked arithmetic.


---

# All generic-complement slack-seven inverse failures: exact signed-class weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+7,s=D−5, top H=2D, complementary units H,K both exceeding every extra in one of fifteen carry-classified complementary families; at least one direct inverse class inadmissible. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral two-sparse relation atoms. Every such weighted functional graph exceeds previous sparse reference. Small complements and noncomplement/isolated profiles remain separate, no unrestricted support or private target claim.

## Uniform signed positive-class row at large D

Pair sums≤D ⇒ strict matching automatic. Pick failing extra m: r=m H^−1 modD∈{2,…,m−1}; rH=pD+m,1≤p<r; m j0=tD+r, j0=H^−1,1≤t<m. Let l=ceil(m/r), except m3 l3, m4 l2; thus lr≥m. Class j=1−l j0, δ_H=l,δ_K=−l, for k=1 or extra u=lt k modm and δ_k/D=(u+lrk/D)/m−1; K inverse g_k/D=((tk modm)+rk/D)/m, g_H=1. For D≥100 all expressions have no wrap, δ_k≤−l and g_k≤D−k. Verify for k=m residues vanish, lr≤14; mixed m8 alone, m7 only k2, m6 up to k3, m5 up to k4, m4 up to k5, m3 up to k6 and l3 gives u=0, m2 no failure. In all cases `(m−u)D≥ml+lrk` and K inverse upper holds by analogous `(m−(tk modm))D≥k(m+r)`. K/O strong, weak k strict slope K/k>1 receiving H. All other row types pay positive δ_H, so only H rejects positive class, `l B_H≥D+Σ(−δ_k)W_k`. Slopes≥1 at D≥100. Retain H→K cost min(D+1,(D+min_{other}(−δ_k))/l): congruence if only K child, otherwise remove other child mass while retaining at least one paid deletion. H→other unary (D−δ_k)/l. Standard paid cycle/branch cuts and rank budget. The eight rank3 generic exceptions from preceding paper have both direct inverse classes safe; near branches rank≤2.

## Exact universal corners

Normalize s0=1/D,H=(p+m s0)/r,K complement, weak m s0. K inverse and H positive-class costs above. Positive affine (or min of affine retained costs, concave) factors log-concave on interval, endpoints0,1/100. Stream exact ordinary-run signatures and all p,t possibilities, weak leaves1/h. Pure weak cycles decreasing endpoint product minus s0^length for even sign times one-path remainder.
45 finite modes: exact normalized path minimum 149067188801024671634220125901/40960000000000000000000000000000≈0.0036393357, pure 9319702489/1280000000000≈0.0072810176. Ratio to explicit preceding R1 at least `149067188801024671634220125901/40960000000000000000000000000000·[1+14/(2D−15)]^(D−9)`. At D100 degree-eight increasing binomial bound >2.25167958, all larger excluded.

## Finite and marked residual replays

Through D100 exact rational DP and integer-scaled DP yield identical per-family admitted counts, minima, all residual lists. Enforce support fit before evaluation (corrected both runs; infeasible overlong tiny lists not included). 1,259 admitted orientations, all strict, min ratio 1.2156013283;35 failed class/dual inverse orientations reduce to29 distinct profiles. All have strictly disjoint witnesses by complement>max extra. General safe strong rows and exact weak slopes: 23 baseline profiles pass, six marked unique-class affine mixtures needed (all valid, no assertion from failing baseline). Primary actual-count even-cycle DP; complementary independent path partition checks every selected class/mixture and exact mixed minimum on all29,35,184 actual even-cycle endpoint states. Separate ordinary-run compressed slope replay checks109,895 compressed signatures; exact path and mixed bounds match all29. Even compressed odd runs extended using actual slope D−1, not diagonal Q. Six marked profile minimum ratio 1.0443425499. Thus all finite residuals excluded and all generic-complement inverse failures closed in declared model. Combined with prior generic safe inverse theorem, every complementary pair strictly larger than extras excluded.

## Appendix: exact sources and receipts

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
out=[]
# family labels, extras, failed maximum or lower m, r, l, admissible inverse residue branches t
modes=[]
for lab,ext in [('HKE', {'E': 8}), ('HKEF', {'E': 2, 'F': 7}), ('HKEF', {'E': 3, 'F': 6}), ('HKEF', {'E': 4, 'F': 5}), ('HKEEF', {'E': 2, 'F': 6}), ('HKEFG', {'E': 2, 'F': 3, 'G': 5}), ('HKEFF', {'E': 2, 'F': 4}), ('HKEEF', {'E': 3, 'F': 4}), ('HKEEEF', {'E': 2, 'F': 5}), ('HKEEFG', {'E': 2, 'F': 3, 'G': 4}), ('HKEFFF', {'E': 2, 'F': 3}), ('HKEEEEF', {'E': 2, 'F': 4}), ('HKEEEFF', {'E': 2, 'F': 3}), ('HKEEEEEF', {'E': 2, 'F': 3})]:
 for m in set(ext.values()):
  for r in range(2,m):
   l=3 if m==3 else 2 if m==4 else (m+r-1)//r
   modes.append((lab,ext,m,r,l,range(1,m)))
for lab,ext,m,r,l,ts in modes:
 best=None;pure=None
 SIG={}
 def sig(rem,blocks):
  key=(rem,blocks)
  if key not in SIG:SIG[key]=signatures(rem,blocks)[0]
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
    for s in (F(0),F(1,100)):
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
     rem=''.join(rem);s=F(1,100);C=math.prod(c(i,j,s) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
     v,_=get(rem,1);v*=C
     if pure is None or v<pure[0]:pure=(v,p0,t,cyc,rem)
 print(lab,ext,m,r,l,best,float(best[0]),'pure',pure,float(pure[0]),flush=True)

```

### `finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];res=[]
for ext in ((8,), (2, 7), (3, 6), (4, 5), (2, 2, 6), (2, 3, 5), (2, 4, 4), (3, 3, 4), (2, 2, 2, 5), (2, 2, 3, 4), (2, 3, 3, 3), (2, 2, 2, 2, 4), (2, 2, 2, 3, 3), (2, 2, 2, 2, 2, 3)):
 rows=[];mmax=max(ext)
 for D in range(2*(mmax+1),101):
  if D-7-len(ext)<0:continue
  d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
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
    h=[H,K,*ext]+[1]*(D-7-len(ext));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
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

### `finite_integer.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];res=[]
for ext in ((8,), (2, 7), (3, 6), (4, 5), (2, 2, 6), (2, 3, 5), (2, 4, 4), (3, 3, 4), (2, 2, 2, 5), (2, 2, 3, 4), (2, 3, 3, 3), (2, 2, 2, 2, 4), (2, 2, 2, 3, 3), (2, 2, 2, 2, 2, 3)):
 rows=[];mmax=max(ext)
 for D in range(2*(mmax+1),101):
  if D-7-len(ext)<0:continue
  d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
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
    h=[H,K,*ext]+[1]*(D-7-len(ext));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
    if any(-delta[k]<l for k in (1,*ext)):
     # H is unique subunit recipient, require next parent compensate for every potential weak child.
     if any(sl(H,k)*sl(v,H)<1 for k in (1,*ext) if sl(H,k)<1 for v in vals if v!=H):continue
     # H->K retained cost below uses subtract deleted weight; if slopes<1, omit congruence strengthening and direct affine suffices.
     strengthen=False
    else:strengthen=True
    def scl(i):return l if i==H else i if i in ext else 1
    scale=l*math.prod(ext)
    def c(i,k):
     if k is None:return D*scl(i)//math.gcd(D,i)
     if i==H:return min(l*(D+1),D+min(-delta[v] for v in (1,*ext))) if k==K and strengthen else D-delta[k]
     return 2*D-k if i in ext else D+(-k*pow(i,-1,D))%D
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
    z=F(dp(cnt,None,0,2),scale);pure=[];weak=(H,*ext)
    for k in range(2,len(weak)+1):
     for cyc in set(itertools.permutations(weak,k)):
      rem=list(cnt)
      for i in cyc:rem[vals.index(i)]-=1
      assert math.prod(sl(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))>=1
      C=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)*math.prod(scl(i) for i in cyc);pure.append(F(C*dp(tuple(rem),None,0,1),scale))
    v=min(z,*pure);candidates.append((v,m,r,l,j,delta,str(z),str(min(pure)),strengthen))
   if not candidates:res.append((D,H,ext,'class'));continue
   best=max(candidates,key=lambda z:z[0]);rows.append((float(best[0]/ref),D,H,str(best[0]),ref,best[1:]))
 out.append({'ext':ext,'profiles':len(rows),'min':min(rows),'bad':[r for r in rows if r[0]<=1]});print(out[-1],flush=True)
print('residual',res);print(json.dumps(out,indent=2))

```

### `probe_log.txt`

```text
HKE {'E': 8} 8 2 4 (Fraction(27, 1024), 1, 1, (3, (('O',), ('O', 'H', 'O', 'K', 'E')), Fraction(0, 1))) 0.0263671875 pure (Fraction(189, 2560), 1, 1, ('H', 'E'), 'K') 0.073828125
HKE {'E': 8} 8 3 3 (Fraction(5, 192), 1, 5, (3, (('O',), ('O', 'H', 'O', 'K', 'E')), Fraction(0, 1))) 0.026041666666666668 pure (Fraction(187, 1920), 2, 1, ('H', 'E'), 'K') 0.09739583333333333
HKE {'E': 8} 8 4 2 (Fraction(175, 4096), 1, 3, (3, (('O',), ('O', 'H', 'O', 'K', 'E')), Fraction(0, 1))) 0.042724609375 pure (Fraction(3717, 25600), 3, 1, ('H', 'E'), 'K') 0.1451953125
HKE {'E': 8} 8 5 2 (Fraction(27, 640), 1, 3, (3, (('O',), ('O', 'H', 'O', 'K', 'E')), Fraction(0, 1))) 0.0421875 pure (Fraction(22761, 160000), 4, 1, ('H', 'E'), 'K') 0.14225625
HKE {'E': 8} 8 6 2 (Fraction(385, 9216), 1, 3, (3, (('O',), ('O', 'H', 'O', 'K', 'E')), Fraction(0, 1))) 0.04177517361111111 pure (Fraction(143, 1024), 5, 1, ('H', 'E'), 'K') 0.1396484375
HKE {'E': 8} 8 7 2 (Fraction(65, 1568), 1, 3, (3, (('O',), ('O', 'H', 'O', 'K', 'E')), Fraction(0, 1))) 0.04145408163265306 pure (Fraction(2691, 19600), 6, 1, ('H', 'E'), 'K') 0.13729591836734695
HKEF {'E': 2, 'F': 7} 7 2 4 (Fraction(181669627101, 16000000000000), 1, 6, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.0113543516938125 pure (Fraction(123, 5600), 1, 6, ('E', 'H'), 'KF') 0.021964285714285714
HKEF {'E': 2, 'F': 7} 7 3 3 (Fraction(35308407905147, 2352000000000000), 2, 1, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.015012078190963861 pure (Fraction(64, 2205), 2, 1, ('E', 'H'), 'KF') 0.029024943310657598
HKEF {'E': 2, 'F': 7} 7 4 2 (Fraction(5, 224), 1, 3, (2, (('O',), ('E', 'H', 'O', 'K', 'F')), Fraction(0, 1))) 0.022321428571428572 pure (Fraction(69, 1600), 3, 5, ('E', 'H'), 'KF') 0.043125
HKEF {'E': 2, 'F': 7} 7 5 2 (Fraction(27, 1225), 1, 3, (2, (('O',), ('E', 'H', 'O', 'K', 'F')), Fraction(0, 1))) 0.022040816326530613 pure (Fraction(2601, 61250), 4, 5, ('E', 'H'), 'KF') 0.04246530612244898
HKEF {'E': 2, 'F': 7} 7 6 2 (Fraction(11, 504), 1, 3, (2, (('O',), ('E', 'H', 'O', 'K', 'F')), Fraction(0, 1))) 0.021825396825396824 pure (Fraction(22, 525), 5, 5, ('E', 'H'), 'KF') 0.0419047619047619
HKEF {'E': 3, 'F': 6} 3 2 3 (Fraction(316380348801, 16000000000000), 1, 1, (4, (('O',), ('O', 'H', 'F', 'O', 'K', 'E', 'O')), Fraction(1, 100))) 0.0197737718000625 pure (Fraction(31, 800), 1, 1, ('H', 'F'), 'KE') 0.03875
HKEF {'E': 3, 'F': 6} 6 2 3 (Fraction(49382585563899, 3200000000000000), 1, 1, (5, (('O',), ('O', 'E', 'O', 'H', 'O', 'K', 'F', 'O')), Fraction(1, 100))) 0.015432057988718438 pure (Fraction(3, 100), 1, 1, ('E', 'H'), 'KF') 0.03
HKEF {'E': 3, 'F': 6} 6 3 2 (Fraction(15429476065672207, 777600000000000000), 2, 2, (5, (('O',), ('O', 'F', 'O', 'H', 'O', 'K', 'E', 'O')), Fraction(1, 100))) 0.019842433212027014 pure (Fraction(191, 4050), 1, 2, ('E', 'F'), 'HK') 0.04716049382716049
HKEF {'E': 3, 'F': 6} 6 4 2 (Fraction(62631260497949, 3200000000000000), 3, 2, (5, (('O',), ('O', 'F', 'O', 'H', 'O', 'K', 'E', 'O')), Fraction(1, 100))) 0.019572268905609064 pure (Fraction(191, 4320), 1, 2, ('E', 'F'), 'HK') 0.04421296296296296
HKEF {'E': 3, 'F': 6} 6 5 2 (Fraction(61998291578289, 3200000000000000), 4, 2, (5, (('O',), ('O', 'F', 'O', 'H', 'O', 'K', 'E', 'O')), Fraction(1, 100))) 0.019374466118215312 pure (Fraction(191, 4500), 1, 2, ('E', 'F'), 'HK') 0.042444444444444444
HKEF {'E': 4, 'F': 5} 4 2 2 (Fraction(41174624937, 2000000000000), 1, 1, (4, (('O',), ('O', 'H', 'F', 'O', 'K', 'E', 'O')), Fraction(1, 100))) 0.0205873124685 pure (Fraction(1287, 32000), 1, 1, ('H', 'F'), 'KE') 0.04021875
HKEF {'E': 4, 'F': 5} 4 3 2 (Fraction(161120747403, 8000000000000), 2, 1, (4, (('O',), ('O', 'H', 'F', 'O', 'K', 'E', 'O')), Fraction(1, 100))) 0.020140093425375 pure (Fraction(47, 1200), 2, 1, ('H', 'F'), 'KE') 0.03916666666666667
HKEF {'E': 4, 'F': 5} 5 2 3 (Fraction(21806171847, 2000000000000), 1, 2, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.0109030859235 pure (Fraction(849, 40000), 1, 2, ('E', 'H'), 'KF') 0.021225
HKEF {'E': 4, 'F': 5} 5 3 2 (Fraction(32545567037, 2000000000000), 2, 3, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.0162727835185 pure (Fraction(379, 12000), 2, 3, ('E', 'H'), 'KF') 0.03158333333333333
HKEF {'E': 4, 'F': 5} 5 4 2 (Fraction(510225501357, 32000000000000), 3, 3, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.01594454691740625 pure (Fraction(1967, 64000), 3, 3, ('E', 'H'), 'KF') 0.030734375
HKEEF {'E': 2, 'F': 6} 6 2 3 (Fraction(1418320483984572399, 128000000000000000000), 1, 3, (6, (('O',), ('O', 'F', 'O', 'H', 'O', 'E', 'O', 'K', 'E', 'O')), Fraction(1, 100))) 0.011080628781129472 pure (Fraction(11188775199, 500000000000), 1, 3, ('E', 'F'), 'HKE') 0.022377550398
HKEEF {'E': 2, 'F': 6} 6 3 2 (Fraction(1943386038346862549, 128000000000000000000), 2, 2, (6, (('O',), ('O', 'K', 'F', 'O', 'H', 'O', 'E', 'O', 'E', 'O')), Fraction(1, 100))) 0.015182703424584864 pure (Fraction(426899, 14400000), 2, 1, ('H', 'E', 'E'), 'KF') 0.029645763888888888
HKEEF {'E': 2, 'F': 6} 6 4 2 (Fraction(4814630973014863, 320000000000000000), 3, 1, (5, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O', 'E', 'O')), Fraction(1, 100))) 0.015045721790671446 pure (Fraction(931931, 32000000), 3, 1, ('H', 'E', 'E'), 'KF') 0.02912284375
HKEEF {'E': 2, 'F': 6} 6 5 2 (Fraction(9551915403561531, 640000000000000000), 4, 1, (5, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O', 'E', 'O')), Fraction(1, 100))) 0.014924867818064892 pure (Fraction(1146717, 40000000), 4, 1, ('H', 'E', 'E'), 'KF') 0.028667925
HKEFG {'E': 2, 'F': 3, 'G': 5} 3 2 3 (Fraction(7559181432947331, 640000000000000000), 1, 1, (5, (('O',), ('O', 'H', 'G', 'O', 'E', 'O', 'K', 'F', 'O')), Fraction(1, 100))) 0.011811220988980204 pure (Fraction(186219, 8000000), 1, 1, ('G', 'E', 'H'), 'KF') 0.023277375
HKEFG {'E': 2, 'F': 3, 'G': 5} 5 2 3 (Fraction(4630169886789051, 640000000000000000), 1, 1, (5, (('O',), ('O', 'E', 'O', 'K', 'G', 'O', 'H', 'F', 'O')), Fraction(1, 100))) 0.0072346404481078925 pure (Fraction(566577, 40000000), 1, 1, ('H', 'F', 'E'), 'KG') 0.014164425
HKEFG {'E': 2, 'F': 3, 'G': 5} 5 3 2 (Fraction(6910497885667321, 640000000000000000), 2, 4, (5, (('O',), ('O', 'E', 'O', 'K', 'G', 'O', 'H', 'F', 'O')), Fraction(1, 100))) 0.010797652946355188 pure (Fraction(84293, 4000000), 2, 4, ('H', 'F', 'E'), 'KG') 0.02107325
HKEFG {'E': 2, 'F': 3, 'G': 5} 5 4 2 (Fraction(424730391643701, 40000000000000000), 3, 4, (5, (('O',), ('O', 'E', 'O', 'K', 'G', 'O', 'H', 'F', 'O')), Fraction(1, 100))) 0.010618259791092525 pure (Fraction(205821, 10000000), 3, 4, ('H', 'F', 'E'), 'KG') 0.0205821
HKEFF {'E': 2, 'F': 4} 4 2 2 (Fraction(204221881663375653, 16000000000000000000), 1, 1, (6, (('O',), ('O', 'F', 'O', 'H', 'O', 'K', 'F', 'O', 'E', 'O')), Fraction(1, 100))) 0.012763867603960978 pure (Fraction(2619, 102400), 1, 1, ('E', 'F'), 'HKF') 0.025576171875
HKEFF {'E': 2, 'F': 4} 4 3 2 (Fraction(810433551899427687, 64000000000000000000), 2, 1, (6, (('O',), ('O', 'F', 'O', 'H', 'O', 'K', 'F', 'O', 'E', 'O')), Fraction(1, 100))) 0.012663024248428557 pure (Fraction(97, 3840), 1, 1, ('E', 'F'), 'HKF') 0.025260416666666667
HKEEF {'E': 3, 'F': 4} 3 2 3 (Fraction(791684605151847, 80000000000000000), 1, 1, (5, (('O',), ('O', 'K', 'E', 'O', 'E', 'O', 'H', 'F', 'O')), Fraction(1, 100))) 0.009896057564398087 pure (Fraction(19503, 1000000), 1, 1, ('E', 'H', 'F'), 'KE') 0.019503
HKEEF {'E': 3, 'F': 4} 4 2 2 (Fraction(544605717410427109, 48000000000000000000), 1, 1, (6, (('O',), ('O', 'K', 'F', 'O', 'H', 'O', 'E', 'O', 'E', 'O')), Fraction(1, 100))) 0.011345952446050564 pure (Fraction(357161, 16000000), 1, 1, ('H', 'E', 'E'), 'KF') 0.0223225625
HKEEF {'E': 3, 'F': 4} 4 3 2 (Fraction(3582996585161763, 320000000000000000), 2, 1, (5, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O', 'E', 'O')), Fraction(1, 100))) 0.011196864328630509 pure (Fraction(210199, 9600000), 2, 1, ('H', 'E', 'E'), 'KF') 0.021895729166666666
HKEEEF {'E': 2, 'F': 5} 5 2 3 (Fraction(138239068145626502901, 25600000000000000000000), 1, 4, (6, (('O',), ('O', 'E', 'O', 'H', 'E', 'O', 'E', 'O', 'K', 'F', 'O')), Fraction(1, 100))) 0.005399963599438535 pure (Fraction(8500407, 800000000), 1, 4, ('E', 'E', 'E', 'H'), 'KF') 0.01062550875
HKEEEF {'E': 2, 'F': 5} 5 3 2 (Fraction(206320893508177195671, 25600000000000000000000), 2, 1, (6, (('O',), ('O', 'E', 'O', 'H', 'E', 'O', 'E', 'O', 'K', 'F', 'O')), Fraction(1, 100))) 0.008059409902663172 pure (Fraction(3793967, 240000000), 2, 1, ('E', 'E', 'E', 'H'), 'KF') 0.015808195833333333
HKEEEF {'E': 2, 'F': 5} 5 4 2 (Fraction(203611927180465466091, 25600000000000000000000), 3, 1, (6, (('O',), ('O', 'E', 'O', 'H', 'E', 'O', 'E', 'O', 'K', 'F', 'O')), Fraction(1, 100))) 0.007953590905486932 pure (Fraction(19832911, 1280000000), 3, 1, ('E', 'E', 'E', 'H'), 'KF') 0.01549446171875
HKEEFG {'E': 2, 'F': 3, 'G': 4} 3 2 3 (Fraction(23514226327972952847, 3200000000000000000000), 1, 1, (6, (('O',), ('O', 'K', 'F', 'O', 'E', 'O', 'E', 'O', 'H', 'G', 'O')), Fraction(1, 100))) 0.007348195727491548 pure (Fraction(931487, 64000000), 1, 1, ('H', 'G', 'E', 'E'), 'KF') 0.014554484375
HKEEFG {'E': 2, 'F': 3, 'G': 4} 4 2 2 (Fraction(5391870287469947324703, 640000000000000000000000), 1, 1, (7, (('O',), ('O', 'H', 'O', 'F', 'O', 'K', 'G', 'O', 'E', 'O', 'E', 'O')), Fraction(1, 100))) 0.008424797324171793 pure (Fraction(4264611, 256000000), 1, 1, ('E', 'E', 'H', 'F'), 'KG') 0.01665863671875
HKEEFG {'E': 2, 'F': 3, 'G': 4} 4 3 2 (Fraction(106420400355881990763, 12800000000000000000000), 2, 1, (6, (('O',), ('O', 'H', 'F', 'O', 'K', 'G', 'O', 'E', 'O', 'E', 'O')), Fraction(1, 100))) 0.00831409377780328 pure (Fraction(31373, 1920000), 2, 1, ('E', 'E', 'H', 'F'), 'KG') 0.016340104166666668
HKEFFF {'E': 2, 'F': 3} 3 2 3 (Fraction(168100767265707129051, 25600000000000000000000), 1, 1, (6, (('O',), ('O', 'H', 'F', 'O', 'E', 'O', 'K', 'F', 'O', 'F', 'O')), Fraction(1, 100))) 0.006566436221316685 pure (Fraction(208097, 16000000), 1, 1, ('H', 'F', 'F', 'E'), 'KF') 0.0130060625
HKEEEEF {'E': 2, 'F': 4} 4 2 2 (Fraction(160146676398138545058173703, 25600000000000000000000000000), 1, 1, (8, (('O',), ('O', 'E', 'O', 'E', 'O', 'K', 'F', 'O', 'E', 'O', 'E', 'O', 'H', 'O')), Fraction(1, 100))) 0.006255729546802287 pure (Fraction(20217966284674189647, 1600000000000000000000), 1, 1, ('E', 'E'), 'HKEEF') 0.01263622892792137
HKEEEEF {'E': 2, 'F': 4} 4 3 2 (Fraction(635525628894973484886008637, 102400000000000000000000000000), 2, 1, (8, (('O',), ('O', 'E', 'O', 'E', 'O', 'K', 'F', 'O', 'E', 'O', 'E', 'O', 'H', 'O')), Fraction(1, 100))) 0.006206304969677476 pure (Fraction(240149, 19200000), 1, 1, ('E', 'E', 'E', 'E'), 'HKF') 0.012507760416666666
HKEEEFF {'E': 2, 'F': 3} 3 2 3 (Fraction(4992846218897480996862051, 1024000000000000000000000000), 1, 1, (7, (('O',), ('O', 'E', 'O', 'H', 'F', 'O', 'E', 'O', 'K', 'F', 'O', 'E', 'O')), Fraction(1, 100))) 0.004875826385642071 pure (Fraction(3105927099, 320000000000), 1, 1, ('F', 'E', 'E', 'E', 'H'), 'KF') 0.009706022184375
HKEEEEEF {'E': 2, 'F': 3} 3 2 3 (Fraction(149067188801024671634220125901, 40960000000000000000000000000000), 1, 1, (8, (('O',), ('O', 'K', 'F', 'O', 'E', 'O', 'E', 'O', 'E', 'O', 'E', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.0036393356640875164 pure (Fraction(9319702489, 1280000000000), 1, 1, ('H', 'E', 'E', 'E', 'E', 'E'), 'KF') 0.00728101756953125

```

### `finite_corrected_log.txt`

```text
{'ext': (8,), 'profiles': 171, 'min': (13.901418930105672, 19, 9, '22190088950145917500', 1596246330084323268, (8, 3, 3, 7, {1: -6, 9: 3, 10: -3, 8: -10}, '22190088950145917500', '84730635647237171382', True)), 'bad': []}
{'ext': (2, 7), 'profiles': 171, 'min': (8.237887849240881, 25, 16, '5867735107178556146376711922500', 712286354774697074890136718750, (7, 2, 4, 7, {1: -6, 16: 4, 9: -4, 2: -12, 7: -17}, '5867735107178556146376711922500', '13365396633017822333413621601250', True)), 'bad': []}
{'ext': (3, 6), 'profiles': 94, 'min': (5.966662350251486, 15, 7, '660610209600', 110716875000, (6, 3, 2, 5, {1: -4, 7: 2, 8: -2, 3: -12, 6: -9}, '660610209600', '1241702523600', True)), 'bad': []}
{'ext': (4, 5), 'profiles': 145, 'min': (3.9434635612321562, 13, 6, '441335895/2', 55957902, (5, 3, 2, 5, {1: -4, 6: 2, 7: -2, 4: -3, 5: -7}, '441335895/2', '811981625/2', True)), 'bad': []}
{'ext': (2, 2, 6), 'profiles': 94, 'min': (4.480711956510694, 15, 7, '496090425600', 110716875000, (6, 3, 2, 5, {1: -4, 7: 2, 8: -2, 2: -8, 6: -9}, '496090425600', '941981224800', True)), 'bad': []}
{'ext': (2, 3, 5), 'profiles': 131, 'min': (3.343193567043878, 19, 12, '26682802310776541748/5', 1596246330084323268, (5, 2, 3, 15, {1: -14, 12: 3, 7: -3, 2: -9, 3: -4, 5: -13}, '26682802310776541748/5', '51179221154616544122/5', True)), 'bad': []}
{'ext': (2, 4, 4), 'profiles': 51, 'min': (2.576020408163265, 11, 5, '277695/2', 53900, (4, 3, 2, 5, {1: -4, 5: 2, 6: -2, 2: -8, 4: -5}, '277695/2', '152460', True)), 'bad': []}
{'ext': (3, 3, 4), 'profiles': 77, 'min': (1.6410617932030405, 13, 8, '91830375', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 3: -7, 4: -5}, '91830375', '170056250', True)), 'bad': []}
{'ext': (2, 2, 2, 5), 'profiles': 110, 'min': (2.064940919336111, 13, 6, '577748808/5', 55957902, (5, 3, 2, 5, {1: -4, 6: 2, 7: -2, 2: -8, 5: -7}, '577748808/5', '1045450224/5', True)), 'bad': []}
{'ext': (2, 2, 3, 4), 'profiles': 77, 'min': (1.284309229463249, 13, 8, '71867250', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7, 4: -5}, '71867250', '127764000', True)), 'bad': []}
{'ext': (2, 3, 3, 3), 'profiles': 30, 'min': (1.2156013282985485, 13, 8, '68022500', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7}, '68022500', '122440500', True)), 'bad': []}
{'ext': (2, 2, 2, 2, 4), 'profiles': 50, 'min': (1.8675213675213675, 14, 9, '3763548880', 2015264160, (4, 2, 2, 7, {1: -6, 9: 2, 5: -2, 2: -12, 4: -10}, '3763548880', '6948090240', True)), 'bad': []}
{'ext': (2, 2, 2, 3, 3), 'profiles': 29, 'min': (1.4003727301999278, 13, 8, '78361920', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7}, '78361920', '95823000', True)), 'bad': []}
{'ext': (2, 2, 2, 2, 2, 3), 'profiles': 29, 'min': (1.4296012931770723, 19, 11, '2281995817717704480', 1596246330084323268, (3, 2, 3, 18, {1: -17, 11: 3, 8: -3, 2: -15, 3: -13}, '2281995817717704480', '4414841581989807360', True)), 'bad': []}
residual [(25, 11, (8,), 'class'), (23, 10, (2, 7), 'class'), (23, 15, (2, 7), 'class'), (29, 18, (2, 7), 'class'), (32, 13, (2, 7), 'class'), (37, 22, (2, 7), 'class'), (17, 7, (4, 5), 'class'), (17, 11, (4, 5), 'class'), (19, 8, (4, 5), 'class'), (19, 12, (4, 5), 'class'), (22, 9, (4, 5), 'bothinverse'), (22, 13, (4, 5), 'bothinverse'), (23, 9, (4, 5), 'bothinverse'), (23, 14, (4, 5), 'bothinverse'), (27, 8, (4, 5), 'class'), (29, 17, (4, 5), 'class'), (29, 21, (4, 5), 'class'), (31, 9, (4, 5), 'bothinverse'), (31, 22, (4, 5), 'bothinverse'), (37, 29, (4, 5), 'class'), (13, 6, (2, 3, 5), 'class'), (17, 11, (2, 3, 5), 'class'), (19, 6, (2, 3, 5), 'class'), (19, 8, (2, 3, 5), 'bothinverse'), (19, 11, (2, 3, 5), 'bothinverse'), (23, 14, (2, 3, 5), 'class'), (23, 17, (2, 3, 5), 'class'), (29, 23, (2, 3, 5), 'class'), (11, 5, (3, 3, 4), 'class'), (17, 7, (3, 3, 4), 'bothinverse'), (17, 10, (3, 3, 4), 'bothinverse'), (17, 11, (2, 2, 2, 5), 'class'), (11, 5, (2, 2, 3, 4), 'class'), (17, 7, (2, 2, 3, 4), 'bothinverse'), (17, 10, (2, 2, 3, 4), 'bothinverse')]
[
  {
    "ext": [
      8
    ],
    "profiles": 171,
    "min": [
      13.901418930105672,
      19,
      9,
      "22190088950145917500",
      1596246330084323268,
      [
        8,
        3,
        3,
        7,
        {
          "1": -6,
          "9": 3,
          "10": -3,
          "8": -10
        },
        "22190088950145917500",
        "84730635647237171382",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "profiles": 171,
    "min": [
      8.237887849240881,
      25,
      16,
      "5867735107178556146376711922500",
      712286354774697074890136718750,
      [
        7,
        2,
        4,
        7,
        {
          "1": -6,
          "16": 4,
          "9": -4,
          "2": -12,
          "7": -17
        },
        "5867735107178556146376711922500",
        "13365396633017822333413621601250",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "profiles": 94,
    "min": [
      5.966662350251486,
      15,
      7,
      "660610209600",
      110716875000,
      [
        6,
        3,
        2,
        5,
        {
          "1": -4,
          "7": 2,
          "8": -2,
          "3": -12,
          "6": -9
        },
        "660610209600",
        "1241702523600",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      4,
      5
    ],
    "profiles": 145,
    "min": [
      3.9434635612321562,
      13,
      6,
      "441335895/2",
      55957902,
      [
        5,
        3,
        2,
        5,
        {
          "1": -4,
          "6": 2,
          "7": -2,
          "4": -3,
          "5": -7
        },
        "441335895/2",
        "811981625/2",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "profiles": 94,
    "min": [
      4.480711956510694,
      15,
      7,
      "496090425600",
      110716875000,
      [
        6,
        3,
        2,
        5,
        {
          "1": -4,
          "7": 2,
          "8": -2,
          "2": -8,
          "6": -9
        },
        "496090425600",
        "941981224800",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      5
    ],
    "profiles": 131,
    "min": [
      3.343193567043878,
      19,
      12,
      "26682802310776541748/5",
      1596246330084323268,
      [
        5,
        2,
        3,
        15,
        {
          "1": -14,
          "12": 3,
          "7": -3,
          "2": -9,
          "3": -4,
          "5": -13
        },
        "26682802310776541748/5",
        "51179221154616544122/5",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      4,
      4
    ],
    "profiles": 51,
    "min": [
      2.576020408163265,
      11,
      5,
      "277695/2",
      53900,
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
        "277695/2",
        "152460",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      3,
      4
    ],
    "profiles": 77,
    "min": [
      1.6410617932030405,
      13,
      8,
      "91830375",
      55957902,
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
        "91830375",
        "170056250",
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
      5
    ],
    "profiles": 110,
    "min": [
      2.064940919336111,
      13,
      6,
      "577748808/5",
      55957902,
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
        "577748808/5",
        "1045450224/5",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      3,
      4
    ],
    "profiles": 77,
    "min": [
      1.284309229463249,
      13,
      8,
      "71867250",
      55957902,
      [
        3,
        2,
        3,
        12,
        {
          "1": -11,
          "8": 3,
          "5": -3,
          "2": -9,
          "3": -7,
          "4": -5
        },
        "71867250",
        "127764000",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      3,
      3
    ],
    "profiles": 30,
    "min": [
      1.2156013282985485,
      13,
      8,
      "68022500",
      55957902,
      [
        3,
        2,
        3,
        12,
        {
          "1": -11,
          "8": 3,
          "5": -3,
          "2": -9,
          "3": -7
        },
        "68022500",
        "122440500",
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
      2,
      4
    ],
    "profiles": 50,
    "min": [
      1.8675213675213675,
      14,
      9,
      "3763548880",
      2015264160,
      [
        4,
        2,
        2,
        7,
        {
          "1": -6,
          "9": 2,
          "5": -2,
          "2": -12,
          "4": -10
        },
        "3763548880",
        "6948090240",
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
      3,
      3
    ],
    "profiles": 29,
    "min": [
      1.4003727301999278,
      13,
      8,
      "78361920",
      55957902,
      [
        3,
        2,
        3,
        12,
        {
          "1": -11,
          "8": 3,
          "5": -3,
          "2": -9,
          "3": -7
        },
        "78361920",
        "95823000",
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
      2,
      2,
      3
    ],
    "profiles": 29,
    "min": [
      1.4296012931770723,
      19,
      11,
      "2281995817717704480",
      1596246330084323268,
      [
        3,
        2,
        3,
        18,
        {
          "1": -17,
          "11": 3,
          "8": -3,
          "2": -15,
          "3": -13
        },
        "2281995817717704480",
        "4414841581989807360",
        true
      ]
    ],
    "bad": []
  }
]

```

### `finite_integer_corrected_log.txt`

```text
{'ext': (8,), 'profiles': 171, 'min': (13.901418930105672, 19, 9, '22190088950145917500', 1596246330084323268, (8, 3, 3, 7, {1: -6, 9: 3, 10: -3, 8: -10}, '22190088950145917500', '84730635647237171382', True)), 'bad': []}
{'ext': (2, 7), 'profiles': 171, 'min': (8.237887849240881, 25, 16, '5867735107178556146376711922500', 712286354774697074890136718750, (7, 2, 4, 7, {1: -6, 16: 4, 9: -4, 2: -12, 7: -17}, '5867735107178556146376711922500', '13365396633017822333413621601250', True)), 'bad': []}
{'ext': (3, 6), 'profiles': 94, 'min': (5.966662350251486, 15, 7, '660610209600', 110716875000, (6, 3, 2, 5, {1: -4, 7: 2, 8: -2, 3: -12, 6: -9}, '660610209600', '1241702523600', True)), 'bad': []}
{'ext': (4, 5), 'profiles': 145, 'min': (3.9434635612321562, 13, 6, '441335895/2', 55957902, (5, 3, 2, 5, {1: -4, 6: 2, 7: -2, 4: -3, 5: -7}, '441335895/2', '811981625/2', True)), 'bad': []}
{'ext': (2, 2, 6), 'profiles': 94, 'min': (4.480711956510694, 15, 7, '496090425600', 110716875000, (6, 3, 2, 5, {1: -4, 7: 2, 8: -2, 2: -8, 6: -9}, '496090425600', '941981224800', True)), 'bad': []}
{'ext': (2, 3, 5), 'profiles': 131, 'min': (3.343193567043878, 19, 12, '26682802310776541748/5', 1596246330084323268, (5, 2, 3, 15, {1: -14, 12: 3, 7: -3, 2: -9, 3: -4, 5: -13}, '26682802310776541748/5', '51179221154616544122/5', True)), 'bad': []}
{'ext': (2, 4, 4), 'profiles': 51, 'min': (2.576020408163265, 11, 5, '277695/2', 53900, (4, 3, 2, 5, {1: -4, 5: 2, 6: -2, 2: -8, 4: -5}, '277695/2', '152460', True)), 'bad': []}
{'ext': (3, 3, 4), 'profiles': 77, 'min': (1.6410617932030405, 13, 8, '91830375', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 3: -7, 4: -5}, '91830375', '170056250', True)), 'bad': []}
{'ext': (2, 2, 2, 5), 'profiles': 110, 'min': (2.064940919336111, 13, 6, '577748808/5', 55957902, (5, 3, 2, 5, {1: -4, 6: 2, 7: -2, 2: -8, 5: -7}, '577748808/5', '1045450224/5', True)), 'bad': []}
{'ext': (2, 2, 3, 4), 'profiles': 77, 'min': (1.284309229463249, 13, 8, '71867250', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7, 4: -5}, '71867250', '127764000', True)), 'bad': []}
{'ext': (2, 3, 3, 3), 'profiles': 30, 'min': (1.2156013282985485, 13, 8, '68022500', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7}, '68022500', '122440500', True)), 'bad': []}
{'ext': (2, 2, 2, 2, 4), 'profiles': 50, 'min': (1.8675213675213675, 14, 9, '3763548880', 2015264160, (4, 2, 2, 7, {1: -6, 9: 2, 5: -2, 2: -12, 4: -10}, '3763548880', '6948090240', True)), 'bad': []}
{'ext': (2, 2, 2, 3, 3), 'profiles': 29, 'min': (1.4003727301999278, 13, 8, '78361920', 55957902, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7}, '78361920', '95823000', True)), 'bad': []}
{'ext': (2, 2, 2, 2, 2, 3), 'profiles': 29, 'min': (1.4296012931770723, 19, 11, '2281995817717704480', 1596246330084323268, (3, 2, 3, 18, {1: -17, 11: 3, 8: -3, 2: -15, 3: -13}, '2281995817717704480', '4414841581989807360', True)), 'bad': []}
residual [(25, 11, (8,), 'class'), (23, 10, (2, 7), 'class'), (23, 15, (2, 7), 'class'), (29, 18, (2, 7), 'class'), (32, 13, (2, 7), 'class'), (37, 22, (2, 7), 'class'), (17, 7, (4, 5), 'class'), (17, 11, (4, 5), 'class'), (19, 8, (4, 5), 'class'), (19, 12, (4, 5), 'class'), (22, 9, (4, 5), 'bothinverse'), (22, 13, (4, 5), 'bothinverse'), (23, 9, (4, 5), 'bothinverse'), (23, 14, (4, 5), 'bothinverse'), (27, 8, (4, 5), 'class'), (29, 17, (4, 5), 'class'), (29, 21, (4, 5), 'class'), (31, 9, (4, 5), 'bothinverse'), (31, 22, (4, 5), 'bothinverse'), (37, 29, (4, 5), 'class'), (13, 6, (2, 3, 5), 'class'), (17, 11, (2, 3, 5), 'class'), (19, 6, (2, 3, 5), 'class'), (19, 8, (2, 3, 5), 'bothinverse'), (19, 11, (2, 3, 5), 'bothinverse'), (23, 14, (2, 3, 5), 'class'), (23, 17, (2, 3, 5), 'class'), (29, 23, (2, 3, 5), 'class'), (11, 5, (3, 3, 4), 'class'), (17, 7, (3, 3, 4), 'bothinverse'), (17, 10, (3, 3, 4), 'bothinverse'), (17, 11, (2, 2, 2, 5), 'class'), (11, 5, (2, 2, 3, 4), 'class'), (17, 7, (2, 2, 3, 4), 'bothinverse'), (17, 10, (2, 2, 3, 4), 'bothinverse')]
[
  {
    "ext": [
      8
    ],
    "profiles": 171,
    "min": [
      13.901418930105672,
      19,
      9,
      "22190088950145917500",
      1596246330084323268,
      [
        8,
        3,
        3,
        7,
        {
          "1": -6,
          "9": 3,
          "10": -3,
          "8": -10
        },
        "22190088950145917500",
        "84730635647237171382",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      7
    ],
    "profiles": 171,
    "min": [
      8.237887849240881,
      25,
      16,
      "5867735107178556146376711922500",
      712286354774697074890136718750,
      [
        7,
        2,
        4,
        7,
        {
          "1": -6,
          "16": 4,
          "9": -4,
          "2": -12,
          "7": -17
        },
        "5867735107178556146376711922500",
        "13365396633017822333413621601250",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      6
    ],
    "profiles": 94,
    "min": [
      5.966662350251486,
      15,
      7,
      "660610209600",
      110716875000,
      [
        6,
        3,
        2,
        5,
        {
          "1": -4,
          "7": 2,
          "8": -2,
          "3": -12,
          "6": -9
        },
        "660610209600",
        "1241702523600",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      4,
      5
    ],
    "profiles": 145,
    "min": [
      3.9434635612321562,
      13,
      6,
      "441335895/2",
      55957902,
      [
        5,
        3,
        2,
        5,
        {
          "1": -4,
          "6": 2,
          "7": -2,
          "4": -3,
          "5": -7
        },
        "441335895/2",
        "811981625/2",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      6
    ],
    "profiles": 94,
    "min": [
      4.480711956510694,
      15,
      7,
      "496090425600",
      110716875000,
      [
        6,
        3,
        2,
        5,
        {
          "1": -4,
          "7": 2,
          "8": -2,
          "2": -8,
          "6": -9
        },
        "496090425600",
        "941981224800",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      5
    ],
    "profiles": 131,
    "min": [
      3.343193567043878,
      19,
      12,
      "26682802310776541748/5",
      1596246330084323268,
      [
        5,
        2,
        3,
        15,
        {
          "1": -14,
          "12": 3,
          "7": -3,
          "2": -9,
          "3": -4,
          "5": -13
        },
        "26682802310776541748/5",
        "51179221154616544122/5",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      4,
      4
    ],
    "profiles": 51,
    "min": [
      2.576020408163265,
      11,
      5,
      "277695/2",
      53900,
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
        "277695/2",
        "152460",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      3,
      4
    ],
    "profiles": 77,
    "min": [
      1.6410617932030405,
      13,
      8,
      "91830375",
      55957902,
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
        "91830375",
        "170056250",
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
      5
    ],
    "profiles": 110,
    "min": [
      2.064940919336111,
      13,
      6,
      "577748808/5",
      55957902,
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
        "577748808/5",
        "1045450224/5",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      3,
      4
    ],
    "profiles": 77,
    "min": [
      1.284309229463249,
      13,
      8,
      "71867250",
      55957902,
      [
        3,
        2,
        3,
        12,
        {
          "1": -11,
          "8": 3,
          "5": -3,
          "2": -9,
          "3": -7,
          "4": -5
        },
        "71867250",
        "127764000",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      3,
      3
    ],
    "profiles": 30,
    "min": [
      1.2156013282985485,
      13,
      8,
      "68022500",
      55957902,
      [
        3,
        2,
        3,
        12,
        {
          "1": -11,
          "8": 3,
          "5": -3,
          "2": -9,
          "3": -7
        },
        "68022500",
        "122440500",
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
      2,
      4
    ],
    "profiles": 50,
    "min": [
      1.8675213675213675,
      14,
      9,
      "3763548880",
      2015264160,
      [
        4,
        2,
        2,
        7,
        {
          "1": -6,
          "9": 2,
          "5": -2,
          "2": -12,
          "4": -10
        },
        "3763548880",
        "6948090240",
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
      3,
      3
    ],
    "profiles": 29,
    "min": [
      1.4003727301999278,
      13,
      8,
      "78361920",
      55957902,
      [
        3,
        2,
        3,
        12,
        {
          "1": -11,
          "8": 3,
          "5": -3,
          "2": -9,
          "3": -7
        },
        "78361920",
        "95823000",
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
      2,
      2,
      3
    ],
    "profiles": 29,
    "min": [
      1.4296012931770723,
      19,
      11,
      "2281995817717704480",
      1596246330084323268,
      [
        3,
        2,
        3,
        18,
        {
          "1": -17,
          "11": 3,
          "8": -3,
          "2": -15,
          "3": -13
        },
        "2281995817717704480",
        "4414841581989807360",
        true
      ]
    ],
    "bad": []
  }
]

```

### `residual_inventory.json`

```text
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      4,
      5,
      6
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        5,
        [
          2,
          2,
          3,
          4
        ],
        "class"
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      4,
      5,
      6
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        5,
        [
          3,
          3,
          4
        ],
        "class"
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      5,
      6,
      7
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        6,
        [
          2,
          3,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      5,
      6,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        11,
        [
          2,
          2,
          2,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        7,
        [
          2,
          2,
          3,
          4
        ],
        "bothinverse"
      ],
      [
        10,
        [
          2,
          2,
          3,
          4
        ],
        "bothinverse"
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      5,
      6,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        11,
        [
          2,
          3,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        7,
        [
          3,
          3,
          4
        ],
        "bothinverse"
      ],
      [
        10,
        [
          3,
          3,
          4
        ],
        "bothinverse"
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        11,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        7,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      5,
      6,
      13
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        6,
        [
          2,
          3,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      5,
      8,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        8,
        [
          2,
          3,
          5
        ],
        "bothinverse"
      ],
      [
        11,
        [
          2,
          3,
          5
        ],
        "bothinverse"
      ]
    ]
  },
  {
    "D": 19,
    "sp": [
      4,
      5,
      7,
      12
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        12,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 19,
    "sp": [
      4,
      5,
      8,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        8,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 22,
    "sp": [
      4,
      5,
      9,
      13
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        9,
        [
          4,
          5
        ],
        "bothinverse"
      ],
      [
        13,
        [
          4,
          5
        ],
        "bothinverse"
      ]
    ]
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      5,
      6,
      17
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        17,
        [
          2,
          3,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      5,
      9,
      14
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        14,
        [
          2,
          3,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 23,
    "sp": [
      2,
      7,
      8,
      15
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        15,
        [
          2,
          7
        ],
        "class"
      ]
    ]
  },
  {
    "D": 23,
    "sp": [
      2,
      7,
      10,
      13
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        10,
        [
          2,
          7
        ],
        "class"
      ]
    ]
  },
  {
    "D": 23,
    "sp": [
      4,
      5,
      9,
      14
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        9,
        [
          4,
          5
        ],
        "bothinverse"
      ],
      [
        14,
        [
          4,
          5
        ],
        "bothinverse"
      ]
    ]
  },
  {
    "D": 25,
    "sp": [
      8,
      11,
      14
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        11,
        [
          8
        ],
        "class"
      ]
    ]
  },
  {
    "D": 27,
    "sp": [
      4,
      5,
      8,
      19
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        8,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      5,
      6,
      23
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        23,
        [
          2,
          3,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      7,
      11,
      18
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        18,
        [
          2,
          7
        ],
        "class"
      ]
    ]
  },
  {
    "D": 29,
    "sp": [
      4,
      5,
      8,
      21
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        21,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 29,
    "sp": [
      4,
      5,
      12,
      17
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        17,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  },
  {
    "D": 31,
    "sp": [
      4,
      5,
      9,
      22
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        9,
        [
          4,
          5
        ],
        "bothinverse"
      ],
      [
        22,
        [
          4,
          5
        ],
        "bothinverse"
      ]
    ]
  },
  {
    "D": 32,
    "sp": [
      2,
      7,
      13,
      19
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        13,
        [
          2,
          7
        ],
        "class"
      ]
    ]
  },
  {
    "D": 37,
    "sp": [
      2,
      7,
      15,
      22
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        22,
        [
          2,
          7
        ],
        "class"
      ]
    ]
  },
  {
    "D": 37,
    "sp": [
      4,
      5,
      8,
      29
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "orientations": [
      [
        29,
        [
          4,
          5
        ],
        "class"
      ]
    ]
  }
]
```

### `path_fast.py`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-near');A=json.loads((p/'residual_inventory.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=None;ct=0
 for first in V:
  fi=V.index(first)
  @functools.lru_cache(None)
  def cyc(rem,last):
   if sum(rem)==1:return F(1) if last==first and rem[fi] else None
   j=V.index(last);q=rem[:j]+(rem[j]-1,)+rem[j+1:];z=[]
   for k,v in enumerate(V):
    if q[k] and (v,last) in S:
     x=cyc(q,v)
     if x is not None:z.append(x*S[v,last])
   return min(z) if z else None
  for rem in itertools.product(*(range(x+1) for x in cnt)):
   if not rem[fi] or sum(rem)<2 or sum(rem)%2:continue
   for j,last in enumerate(V):
    if not rem[j] or (last,first) not in S:continue
    x=cyc(rem,last)
    if x is None:continue
    z=x*S[last,first];ct+=1
    if z<1:return {'reason':'even-cycle','slope':str(z),'strong':sorted(strong)}
    mc=z if mc is None else min(mc,z)
 if mc is None:mc=F(1)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}


```

### `path_fast_baseline.py`

```python
import json,sys
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-near');from path_fast import solve
p=Path('math-radio-seven-slack-near');A=json.loads((p/'residual_inventory.json').read_text());out=[]
for z in A:
 r=solve(z['D'],z['sp']);r.update(D=z['D'],sp=z['sp'],groups=z['groups']);out.append(r);print(r,flush=True)
(p/'path_base_results.json').write_text(json.dumps(out,indent=2))

```

### `path_marked.py`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-near');from path_fast import solve
p=Path('math-radio-seven-slack-near');A=json.loads((p/'path_base_results.json').read_text());out=[]
for r in A:
 if r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));strong=set(r['strong'])
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts={}
 for i,L in J.items():
  Q=[('strict',F(D,i),{k:base(i,k) for k in V})]+[(str(j),F(D,de[i]),{k:F(-de[k],de[i]) for k in V}) for j,de in L];C={}
  for u,v in itertools.combinations(Q,2):
   if h.count(i)>1 and u[0]!='strict':continue
   theta={F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)}
   for k in V:
    if u[2][k]!=v[2][k]:
     t=(1-v[2][k])/(u[2][k]-v[2][k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*u[1]+(1-t)*v[1];c={k:t*u[2][k]+(1-t)*v[2][k] for k in V}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):
     if a==Q[0][1] and c==Q[0][2]:continue
     C[(a,tuple(c.items()))]=(a,c,u[0],v[0],str(t))
  opts[i]=sorted(C.values(),key=lambda z:(z[0],min(q for k,q in z[1].items() if k!=i or h.count(i)>1)),reverse=True)
 # Try one mark, then small combinations; stop on rigorously passing witness.
 best=None;marks0=None;tested=0
 for m in range(1,len(opts)+1):
  if best and best.get('passed') or tested>=1200:break
  for I in itertools.combinations(opts,m):
   if best and best.get('passed') or tested>=1200:break
   for comb in itertools.product(*(opts[i] for i in I)):
    marks={i:(x[0],x[1]) for i,x in zip(I,comb)};z=solve(D,sp,marks);tested+=1
    if z.get('ratio',0)>(best or {}).get('ratio',0):best=z;marks0={i:x for i,x in zip(I,comb)}
    if z.get('passed') or tested>=1200:break
 if best:
  best.update(D=D,sp=sp,groups=r['groups'],tested=tested,marks={str(i):[str(x[0]),{str(k):str(v) for k,v in x[1].items()},x[2],x[3],x[4]] for i,x in marks0.items()})
 else:best={'D':D,'sp':sp,'groups':r['groups'],'tested':tested,'no_paid_mark':True,'class_options':{str(i):len(v) for i,v in opts.items()}}
 out.append(best);print(best,flush=True)
 (p/'path_marked_results.json').write_text(json.dumps(out,indent=2))

```

### `path_all_replay.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-near');A=[]
for name in ['path_base_results.json','path_marked_results.json']:
 for r in json.loads((p/name).read_text()):
  if r.get('passed'):A.append((name,r))
out=[]
for name,r in A:
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong=set(r['strong']);marks={int(k):v for k,v in r.get('marks',{}).items()};roles=[(i,0) for i in h]
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 for i,x in marks.items():
  roles.remove((i,0));roles.append((i,1));t=F(x[4]);assert 0<=t<=1
  def check(label):
   if label=='strict':return F(D,i),{k:base(i,k) for k in V0}
   j=int(label);de={k:(-j*k)%D-(D-k) for k in V0};pos={k:v for k,v in de.items() if v>0};rej=[]
   for k in V0:
    if de[k]>0 or any(-de[k]*base(k,v)<w for v,w in pos.items() if v!=k or h.count(k)>1):rej.append(k)
   assert rej==[i] and de[i]>0
   return F(D,de[i]),{k:F(-de[k],de[i]) for k in V0}
  if h.count(i)>1:assert 'strict' in x[2:4]
  a,b=check(x[2]);c,d=check(x[3]);assert t*a+(1-t)*c==F(x[0]);assert all(t*b[k]+(1-t)*d[k]==F(x[1][str(k)]) for k in V0)
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);blocks=r['blocks']
 def aff(i,k):
  H,M=V[i];K=V[k][0]
  if M:return F(marks[H][0]),F(marks[H][1][str(K)])
  return F(D,1 if H in strong else H),base(H,K)
 C={(i,k):sum(aff(i,k)) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};S={(i,k):aff(i,k)[1] for i,k in C};L=[F(D,math.gcd(D,v[0])) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(z)*split(tuple(x-y for x,y in zip(q,z)),b-1) for z in itertools.product(*(range(x+1) for x in q)))
 z=split(cnt,blocks);assert z==F(r['path'])
 # Independent actual even-cycle DP, no O-run compression.
 best=None;ct=0
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);vals=[u*S[i,last] for i in range(n) if z[i] and (u:=cyc(z,i)) is not None];return min(vals) if vals else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last] or (last,first) not in S:continue
    v=cyc(q,last)
    if v is not None:v*=S[last,first];best=v if best is None else min(best,v);ct+=1
 assert best is None or best>=1
 weak=[V.index(v) for v in roles if v[0] not in strong];cycopts={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1);cycopts[use]=min(cycopts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in cycopts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 v=mix(cnt,blocks);assert v==F(r['mixed_min']) and v>r['reference'];out.append(dict(D=D,sp=sp,source=name,path=str(z),mixed=str(v),cycle_endpoint_states=ct,min_even_slope=str(best),marks=len(marks)))
 print(out[-1],flush=True)
(p/'path_all_replay_results.json').write_text(json.dumps(out,indent=2))

```

### `path_compressed.py`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-near');A=json.loads((p/'residual_inventory.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=F(10**20);ct=0
 for m in range(1,len(special)+1):
  for q in set(itertools.permutations(special,m)):
   for bits in itertools.product((0,1),repeat=m):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,(1,0)) if b else (k,)));r=sum(bits)
    if len(seq)<2 or r>O:continue
    z=math.prod(S[i,k] for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<r<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:return {'reason':'even-cycle','cycle':seq,'slope':str(z),'strong':sorted(strong)}
    mc=min(mc,z)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}


```

### `compressed_replay.py`

```python
import json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-near');from path_compressed import solve
p=Path('math-radio-seven-slack-near');A=[]
for name in ['path_base_results.json','path_marked_results.json']:
 for r in json.loads((p/name).read_text()):
  if r.get('passed'):A.append(r)
out=[]
for x in A:
 m={int(i):(F(v[0]),{int(k):F(q) for k,q in v[1].items()}) for i,v in x.get('marks',{}).items()};z=solve(x['D'],x['sp'],m);assert z['passed'] and z['path']==x['path'] and z['mixed_min']==x['mixed_min'];out.append(dict(D=x['D'],sp=x['sp'],path=z['path'],mixed=z['mixed_min'],compressed_cycles=z['even_cycles'],min_even_slope=z['min_even_slope']));print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `path_base_results.json`

```text
[
  {
    "strong": [
      1,
      6
    ],
    "blocks": 2,
    "even_cycles": 144,
    "min_even_slope": "1",
    "path": "85272",
    "mixed_min": "239096/3",
    "reference": 53900,
    "ratio": 1.4786394557823128,
    "passed": true,
    "D": 11,
    "sp": [
      2,
      2,
      3,
      4,
      5,
      6
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      6
    ],
    "blocks": 2,
    "even_cycles": 144,
    "min_even_slope": "1",
    "path": "312664/5",
    "mixed_min": "312664/5",
    "reference": 53900,
    "ratio": 1.1601632653061225,
    "passed": true,
    "D": 11,
    "sp": [
      3,
      3,
      4,
      5,
      6
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 592,
    "min_even_slope": "1",
    "path": "72375940",
    "mixed_min": "72375940",
    "reference": 55957902,
    "ratio": 1.2933998133096556,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      3,
      5,
      6,
      7
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      6
    ],
    "blocks": 2,
    "even_cycles": 988,
    "min_even_slope": "1",
    "path": "1561565959962624/5",
    "mixed_min": "1561565959962624/5",
    "reference": 282490285676170,
    "ratio": 1.105571440253142,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      5,
      6,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 1896,
    "min_even_slope": "1",
    "path": "440626158263808/7",
    "mixed_min": "440626158263808/7",
    "reference": 282490285676170,
    "ratio": 0.22282746426843533,
    "passed": false,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      6
    ],
    "blocks": 2,
    "even_cycles": 1296,
    "min_even_slope": "1",
    "path": "2080054657606464/5",
    "mixed_min": "2080054657606464/5",
    "reference": 282490285676170,
    "ratio": 1.472655707524693,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      3,
      5,
      6,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 804,
    "min_even_slope": "1",
    "path": "586927812374838/7",
    "mixed_min": "586927812374838/7",
    "reference": 282490285676170,
    "ratio": 0.29681314576381423,
    "passed": false,
    "D": 17,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      6
    ],
    "blocks": 2,
    "even_cycles": 528,
    "min_even_slope": "1",
    "path": "622758299706774",
    "mixed_min": "622758299706774",
    "reference": 282490285676170,
    "ratio": 2.204529965397348,
    "passed": true,
    "D": 17,
    "sp": [
      4,
      5,
      6,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      10
    ],
    "blocks": 2,
    "even_cycles": 528,
    "min_even_slope": "1",
    "path": "7013817895226472/7",
    "mixed_min": "7013817895226472/7",
    "reference": 282490285676170,
    "ratio": 3.546932534809202,
    "passed": true,
    "D": 17,
    "sp": [
      4,
      5,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      13
    ],
    "blocks": 2,
    "even_cycles": 1648,
    "min_even_slope": "1",
    "path": "3958232082999001500",
    "mixed_min": "3958232082999001500",
    "reference": 1596246330084323268,
    "ratio": 2.4797125659107415,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      5,
      6,
      13
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 1648,
    "min_even_slope": "1",
    "path": "874409451062506695/2",
    "mixed_min": "874409451062506695/2",
    "reference": 1596246330084323268,
    "ratio": 0.27389552432559555,
    "passed": false,
    "D": 19,
    "sp": [
      2,
      3,
      5,
      8,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 656,
    "min_even_slope": "1",
    "path": "60809719758979872317/20",
    "mixed_min": "60809719758979872317/20",
    "reference": 1596246330084323268,
    "ratio": 1.904772421803079,
    "passed": true,
    "D": 19,
    "sp": [
      4,
      5,
      7,
      12
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      11
    ],
    "blocks": 2,
    "even_cycles": 656,
    "min_even_slope": "1",
    "path": "19206472990163440707/4",
    "mixed_min": "19206472990163440707/4",
    "reference": 1596246330084323268,
    "ratio": 3.008068464775866,
    "passed": true,
    "D": 19,
    "sp": [
      4,
      5,
      8,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 848,
    "min_even_slope": "1",
    "path": "976018628691835784707960/3",
    "mixed_min": "976018628691835784707960/3",
    "reference": 698685128691503824643520,
    "ratio": 0.4656454381769566,
    "passed": false,
    "D": 22,
    "sp": [
      4,
      5,
      9,
      13
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      6
    ],
    "blocks": 2,
    "even_cycles": 2352,
    "min_even_slope": "1",
    "path": "1541787563153022229687500000/17",
    "mixed_min": "1541787563153022229687500000/17",
    "reference": 60949711685089658393269104,
    "ratio": 1.4880035288175362,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      3,
      5,
      6,
      17
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      9
    ],
    "blocks": 2,
    "even_cycles": 2352,
    "min_even_slope": "1",
    "path": "756580103934506929687500000/7",
    "mixed_min": "756580103934506929687500000/7",
    "reference": 60949711685089658393269104,
    "ratio": 1.7733122766696292,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      3,
      5,
      9,
      14
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      8
    ],
    "blocks": 2,
    "even_cycles": 912,
    "min_even_slope": "1",
    "path": "1575515057729738071289062500/7",
    "mixed_min": "1575515057729738071289062500/7",
    "reference": 60949711685089658393269104,
    "ratio": 3.6927751330239253,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      7,
      8,
      15
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      13
    ],
    "blocks": 2,
    "even_cycles": 912,
    "min_even_slope": "1",
    "path": "2478667696255831046484375000/7",
    "mixed_min": "2478667696255831046484375000/7",
    "reference": 60949711685089658393269104,
    "ratio": 5.809631832368914,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      7,
      10,
      13
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 912,
    "min_even_slope": "1",
    "path": "29511422658756137109375000",
    "mixed_min": "29511422658756137109375000",
    "reference": 60949711685089658393269104,
    "ratio": 0.4841929820970034,
    "passed": false,
    "D": 23,
    "sp": [
      4,
      5,
      9,
      14
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      14
    ],
    "blocks": 2,
    "even_cycles": 376,
    "min_even_slope": "1",
    "path": "69223948867788597652350003491250/11",
    "mixed_min": "69223948867788597652350003491250/11",
    "reference": 712286354774697074890136718750,
    "ratio": 8.835050985496721,
    "passed": true,
    "D": 25,
    "sp": [
      8,
      11,
      14
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      19
    ],
    "blocks": 2,
    "even_cycles": 1168,
    "min_even_slope": "1",
    "path": "169618653255622336787210311543590225/4",
    "mixed_min": "169618653255622336787210311543590225/4",
    "reference": 9615085487701864930430215943137740,
    "ratio": 4.410222183478565,
    "passed": true,
    "D": 27,
    "sp": [
      4,
      5,
      8,
      19
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      6
    ],
    "blocks": 2,
    "even_cycles": 3408,
    "min_even_slope": "1",
    "path": "3670145922720528545364349852618417291920/23",
    "mixed_min": "3670145922720528545364349852618417291920/23",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 1.3809193607106396,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      3,
      5,
      6,
      23
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      11
    ],
    "blocks": 2,
    "even_cycles": 1296,
    "min_even_slope": "1",
    "path": "439390261594130508977262118703961172560",
    "mixed_min": "439390261594130508977262118703961172560",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 3.802447704843687,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      7,
      11,
      18
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      8
    ],
    "blocks": 2,
    "even_cycles": 1296,
    "min_even_slope": "1",
    "path": "1807621982151831345785661729246083231520/7",
    "mixed_min": "1807621982151831345785661729246083231520/7",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 2.2347162999149974,
    "passed": true,
    "D": 29,
    "sp": [
      4,
      5,
      8,
      21
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      12
    ],
    "blocks": 2,
    "even_cycles": 1296,
    "min_even_slope": "1",
    "path": "26778148684583354255752829052897340088019/85",
    "mixed_min": "26778148684583354255752829052897340088019/85",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 2.7263050347848123,
    "passed": true,
    "D": 29,
    "sp": [
      4,
      5,
      12,
      17
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 1424,
    "min_even_slope": "1",
    "path": "28561272447179547071816850233356644096911366/33",
    "mixed_min": "28561272447179547071816850233356644096911366/33",
    "reference": 2841880600897031908430666596030744171185000,
    "ratio": 0.3045494255412404,
    "passed": false,
    "D": 31,
    "sp": [
      4,
      5,
      9,
      22
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      19
    ],
    "blocks": 2,
    "even_cycles": 1488,
    "min_even_slope": "1",
    "path": "21292853651521663168761593019669276870742133760/13",
    "mixed_min": "21292853651521663168761593019669276870742133760/13",
    "reference": 285849072456820620762453961736861232237579200,
    "ratio": 5.72998822515066,
    "passed": true,
    "D": 32,
    "sp": [
      2,
      7,
      13,
      19
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      15
    ],
    "blocks": 2,
    "even_cycles": 1808,
    "min_even_slope": "1",
    "path": "8241196675606121061605512702948498332106036098760675835976/77",
    "mixed_min": "8241196675606121061605512702948498332106036098760675835976/77",
    "reference": 38903490509560472926589581649905130299401013453813560810,
    "ratio": 2.7511291879663817,
    "passed": true,
    "D": 37,
    "sp": [
      2,
      7,
      15,
      22
    ],
    "groups": [
      "near-inverse-residual"
    ]
  },
  {
    "strong": [
      1,
      8
    ],
    "blocks": 2,
    "even_cycles": 1808,
    "min_even_slope": "1",
    "path": "1630820498501186201953703465249749851723670893327365209995/29",
    "mixed_min": "1630820498501186201953703465249749851723670893327365209995/29",
    "reference": 38903490509560472926589581649905130299401013453813560810,
    "ratio": 1.4455049885477362,
    "passed": true,
    "D": 37,
    "sp": [
      4,
      5,
      8,
      29
    ],
    "groups": [
      "near-inverse-residual"
    ]
  }
]
```

### `path_marked_results.json`

```text
[
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 1896,
    "min_even_slope": "1",
    "path": "466388574775200",
    "mixed_min": "466388574775200",
    "reference": 282490285676170,
    "ratio": 1.6509897806179432,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "tested": 133,
    "marks": {
      "10": [
        "17/2",
        {
          "1": "5",
          "2": "3/2",
          "3": "13/2",
          "4": "3",
          "7": "1",
          "10": "-1"
        },
        "11",
        "16",
        "1"
      ],
      "7": [
        "17/2",
        {
          "1": "7/2",
          "2": "7",
          "3": "2",
          "4": "11/2",
          "7": "-1",
          "10": "1"
        },
        "8",
        "15",
        "1"
      ]
    }
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 804,
    "min_even_slope": "1",
    "path": "2065116376874430/7",
    "mixed_min": "2065116376874430/7",
    "reference": 282490285676170,
    "ratio": 1.0443425499097168,
    "passed": true,
    "D": 17,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "tested": 1,
    "marks": {
      "10": [
        "17/2",
        {
          "1": "5",
          "3": "13/2",
          "4": "3",
          "7": "1",
          "10": "-1"
        },
        "11",
        "16",
        "1"
      ]
    }
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 1648,
    "min_even_slope": "1",
    "path": "4099933735020494712",
    "mixed_min": "4099933735020494712",
    "reference": 1596246330084323268,
    "ratio": 2.5684843609343875,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      5,
      8,
      11
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "tested": 108,
    "marks": {
      "11": [
        "19/2",
        {
          "1": "5/2",
          "2": "5",
          "3": "15/2",
          "5": "3",
          "8": "1",
          "11": "-1"
        },
        "6",
        "18",
        "1"
      ],
      "8": [
        "19/2",
        {
          "1": "7",
          "2": "9/2",
          "3": "2",
          "5": "13/2",
          "8": "-1",
          "11": "1"
        },
        "15",
        "17",
        "1"
      ]
    }
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 848,
    "min_even_slope": "1",
    "path": "1450084819770727451566112",
    "mixed_min": "1450084819770727451566112",
    "reference": 698685128691503824643520,
    "ratio": 2.075448238731578,
    "passed": true,
    "D": 22,
    "sp": [
      4,
      5,
      9,
      13
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "tested": 1,
    "marks": {
      "13": [
        "11",
        {
          "1": "5",
          "4": "9",
          "5": "3",
          "9": "1",
          "13": "-1"
        },
        "11",
        "21",
        "1"
      ]
    }
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 912,
    "min_even_slope": "1",
    "path": "94873758769630840781250000",
    "mixed_min": "94873758769630840781250000",
    "reference": 60949711685089658393269104,
    "ratio": 1.556590772074811,
    "passed": true,
    "D": 23,
    "sp": [
      4,
      5,
      9,
      14
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "tested": 1,
    "marks": {
      "14": [
        "23/3",
        {
          "1": "8/3",
          "4": "3",
          "5": "17/3",
          "9": "1",
          "14": "-1"
        },
        "9",
        "22",
        "1"
      ]
    }
  },
  {
    "strong": [
      1
    ],
    "blocks": 2,
    "even_cycles": 1424,
    "min_even_slope": "1",
    "path": "5927811262622170146980855708809869529547642",
    "mixed_min": "5927811262622170146980855708809869529547642",
    "reference": 2841880600897031908430666596030744171185000,
    "ratio": 2.0858762541786846,
    "passed": true,
    "D": 31,
    "sp": [
      4,
      5,
      9,
      22
    ],
    "groups": [
      "near-inverse-residual"
    ],
    "tested": 1,
    "marks": {
      "22": [
        "31/2",
        {
          "1": "7",
          "4": "25/2",
          "5": "4",
          "9": "1",
          "22": "-1"
        },
        "15",
        "30",
        "1"
      ]
    }
  }
]
```

### `path_all_replay_results.json`

```text
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      4,
      5,
      6
    ],
    "source": "path_base_results.json",
    "path": "85272",
    "mixed": "239096/3",
    "cycle_endpoint_states": 144,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      4,
      5,
      6
    ],
    "source": "path_base_results.json",
    "path": "312664/5",
    "mixed": "312664/5",
    "cycle_endpoint_states": 144,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      5,
      6,
      7
    ],
    "source": "path_base_results.json",
    "path": "72375940",
    "mixed": "72375940",
    "cycle_endpoint_states": 592,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      5,
      6,
      11
    ],
    "source": "path_base_results.json",
    "path": "1561565959962624/5",
    "mixed": "1561565959962624/5",
    "cycle_endpoint_states": 988,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      5,
      6,
      11
    ],
    "source": "path_base_results.json",
    "path": "2080054657606464/5",
    "mixed": "2080054657606464/5",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      11
    ],
    "source": "path_base_results.json",
    "path": "622758299706774",
    "mixed": "622758299706774",
    "cycle_endpoint_states": 528,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "7013817895226472/7",
    "mixed": "7013817895226472/7",
    "cycle_endpoint_states": 528,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      5,
      6,
      13
    ],
    "source": "path_base_results.json",
    "path": "3958232082999001500",
    "mixed": "3958232082999001500",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      4,
      5,
      7,
      12
    ],
    "source": "path_base_results.json",
    "path": "60809719758979872317/20",
    "mixed": "60809719758979872317/20",
    "cycle_endpoint_states": 656,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      4,
      5,
      8,
      11
    ],
    "source": "path_base_results.json",
    "path": "19206472990163440707/4",
    "mixed": "19206472990163440707/4",
    "cycle_endpoint_states": 656,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      5,
      6,
      17
    ],
    "source": "path_base_results.json",
    "path": "1541787563153022229687500000/17",
    "mixed": "1541787563153022229687500000/17",
    "cycle_endpoint_states": 2352,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      5,
      9,
      14
    ],
    "source": "path_base_results.json",
    "path": "756580103934506929687500000/7",
    "mixed": "756580103934506929687500000/7",
    "cycle_endpoint_states": 2352,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      7,
      8,
      15
    ],
    "source": "path_base_results.json",
    "path": "1575515057729738071289062500/7",
    "mixed": "1575515057729738071289062500/7",
    "cycle_endpoint_states": 912,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      7,
      10,
      13
    ],
    "source": "path_base_results.json",
    "path": "2478667696255831046484375000/7",
    "mixed": "2478667696255831046484375000/7",
    "cycle_endpoint_states": 912,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 25,
    "sp": [
      8,
      11,
      14
    ],
    "source": "path_base_results.json",
    "path": "69223948867788597652350003491250/11",
    "mixed": "69223948867788597652350003491250/11",
    "cycle_endpoint_states": 376,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 27,
    "sp": [
      4,
      5,
      8,
      19
    ],
    "source": "path_base_results.json",
    "path": "169618653255622336787210311543590225/4",
    "mixed": "169618653255622336787210311543590225/4",
    "cycle_endpoint_states": 1168,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      5,
      6,
      23
    ],
    "source": "path_base_results.json",
    "path": "3670145922720528545364349852618417291920/23",
    "mixed": "3670145922720528545364349852618417291920/23",
    "cycle_endpoint_states": 3408,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      7,
      11,
      18
    ],
    "source": "path_base_results.json",
    "path": "439390261594130508977262118703961172560",
    "mixed": "439390261594130508977262118703961172560",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      4,
      5,
      8,
      21
    ],
    "source": "path_base_results.json",
    "path": "1807621982151831345785661729246083231520/7",
    "mixed": "1807621982151831345785661729246083231520/7",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      4,
      5,
      12,
      17
    ],
    "source": "path_base_results.json",
    "path": "26778148684583354255752829052897340088019/85",
    "mixed": "26778148684583354255752829052897340088019/85",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 32,
    "sp": [
      2,
      7,
      13,
      19
    ],
    "source": "path_base_results.json",
    "path": "21292853651521663168761593019669276870742133760/13",
    "mixed": "21292853651521663168761593019669276870742133760/13",
    "cycle_endpoint_states": 1488,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 37,
    "sp": [
      2,
      7,
      15,
      22
    ],
    "source": "path_base_results.json",
    "path": "8241196675606121061605512702948498332106036098760675835976/77",
    "mixed": "8241196675606121061605512702948498332106036098760675835976/77",
    "cycle_endpoint_states": 1808,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 37,
    "sp": [
      4,
      5,
      8,
      29
    ],
    "source": "path_base_results.json",
    "path": "1630820498501186201953703465249749851723670893327365209995/29",
    "mixed": "1630820498501186201953703465249749851723670893327365209995/29",
    "cycle_endpoint_states": 1808,
    "min_even_slope": "1",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "source": "path_marked_results.json",
    "path": "466388574775200",
    "mixed": "466388574775200",
    "cycle_endpoint_states": 1896,
    "min_even_slope": "1",
    "marks": 2
  },
  {
    "D": 17,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "source": "path_marked_results.json",
    "path": "2065116376874430/7",
    "mixed": "2065116376874430/7",
    "cycle_endpoint_states": 804,
    "min_even_slope": "1",
    "marks": 1
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      5,
      8,
      11
    ],
    "source": "path_marked_results.json",
    "path": "4099933735020494712",
    "mixed": "4099933735020494712",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "1",
    "marks": 2
  },
  {
    "D": 22,
    "sp": [
      4,
      5,
      9,
      13
    ],
    "source": "path_marked_results.json",
    "path": "1450084819770727451566112",
    "mixed": "1450084819770727451566112",
    "cycle_endpoint_states": 848,
    "min_even_slope": "1",
    "marks": 1
  },
  {
    "D": 23,
    "sp": [
      4,
      5,
      9,
      14
    ],
    "source": "path_marked_results.json",
    "path": "94873758769630840781250000",
    "mixed": "94873758769630840781250000",
    "cycle_endpoint_states": 912,
    "min_even_slope": "1",
    "marks": 1
  },
  {
    "D": 31,
    "sp": [
      4,
      5,
      9,
      22
    ],
    "source": "path_marked_results.json",
    "path": "5927811262622170146980855708809869529547642",
    "mixed": "5927811262622170146980855708809869529547642",
    "cycle_endpoint_states": 1424,
    "min_even_slope": "1",
    "marks": 1
  }
]
```

### `compressed_replay_log.txt`

```text
{'D': 11, 'sp': [2, 2, 3, 4, 5, 6], 'path': '85272', 'mixed': '239096/3', 'compressed_cycles': 1005, 'min_even_slope': '1'}
{'D': 11, 'sp': [3, 3, 4, 5, 6], 'path': '312664/5', 'mixed': '312664/5', 'compressed_cycles': 835, 'min_even_slope': '1'}
{'D': 13, 'sp': [2, 3, 5, 6, 7], 'path': '72375940', 'mixed': '72375940', 'compressed_cycles': 5485, 'min_even_slope': '1'}
{'D': 17, 'sp': [2, 2, 2, 5, 6, 11], 'path': '1561565959962624/5', 'mixed': '1561565959962624/5', 'compressed_cycles': 13000, 'min_even_slope': '1'}
{'D': 17, 'sp': [2, 3, 5, 6, 11], 'path': '2080054657606464/5', 'mixed': '2080054657606464/5', 'compressed_cycles': 6325, 'min_even_slope': '1'}
{'D': 17, 'sp': [4, 5, 6, 11], 'path': '622758299706774', 'mixed': '622758299706774', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 17, 'sp': [4, 5, 7, 10], 'path': '7013817895226472/7', 'mixed': '7013817895226472/7', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 19, 'sp': [2, 3, 5, 6, 13], 'path': '3958232082999001500', 'mixed': '3958232082999001500', 'compressed_cycles': 6325, 'min_even_slope': '1'}
{'D': 19, 'sp': [4, 5, 7, 12], 'path': '60809719758979872317/20', 'mixed': '60809719758979872317/20', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 19, 'sp': [4, 5, 8, 11], 'path': '19206472990163440707/4', 'mixed': '19206472990163440707/4', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 23, 'sp': [2, 3, 5, 6, 17], 'path': '1541787563153022229687500000/17', 'mixed': '1541787563153022229687500000/17', 'compressed_cycles': 6325, 'min_even_slope': '1'}
{'D': 23, 'sp': [2, 3, 5, 9, 14], 'path': '756580103934506929687500000/7', 'mixed': '756580103934506929687500000/7', 'compressed_cycles': 6325, 'min_even_slope': '1'}
{'D': 23, 'sp': [2, 7, 8, 15], 'path': '1575515057729738071289062500/7', 'mixed': '1575515057729738071289062500/7', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 23, 'sp': [2, 7, 10, 13], 'path': '2478667696255831046484375000/7', 'mixed': '2478667696255831046484375000/7', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 25, 'sp': [8, 11, 14], 'path': '69223948867788597652350003491250/11', 'mixed': '69223948867788597652350003491250/11', 'compressed_cycles': 75, 'min_even_slope': '1'}
{'D': 27, 'sp': [4, 5, 8, 19], 'path': '169618653255622336787210311543590225/4', 'mixed': '169618653255622336787210311543590225/4', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 29, 'sp': [2, 3, 5, 6, 23], 'path': '3670145922720528545364349852618417291920/23', 'mixed': '3670145922720528545364349852618417291920/23', 'compressed_cycles': 6325, 'min_even_slope': '1'}
{'D': 29, 'sp': [2, 7, 11, 18], 'path': '439390261594130508977262118703961172560', 'mixed': '439390261594130508977262118703961172560', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 29, 'sp': [4, 5, 8, 21], 'path': '1807621982151831345785661729246083231520/7', 'mixed': '1807621982151831345785661729246083231520/7', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 29, 'sp': [4, 5, 12, 17], 'path': '26778148684583354255752829052897340088019/85', 'mixed': '26778148684583354255752829052897340088019/85', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 32, 'sp': [2, 7, 13, 19], 'path': '21292853651521663168761593019669276870742133760/13', 'mixed': '21292853651521663168761593019669276870742133760/13', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 37, 'sp': [2, 7, 15, 22], 'path': '8241196675606121061605512702948498332106036098760675835976/77', 'mixed': '8241196675606121061605512702948498332106036098760675835976/77', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 37, 'sp': [4, 5, 8, 29], 'path': '1630820498501186201953703465249749851723670893327365209995/29', 'mixed': '1630820498501186201953703465249749851723670893327365209995/29', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 17, 'sp': [2, 2, 3, 4, 7, 10], 'path': '466388574775200', 'mixed': '466388574775200', 'compressed_cycles': 38297, 'min_even_slope': '1'}
{'D': 17, 'sp': [3, 3, 4, 7, 10], 'path': '2065116376874430/7', 'mixed': '2065116376874430/7', 'compressed_cycles': 3200, 'min_even_slope': '1'}
{'D': 19, 'sp': [2, 3, 5, 8, 11], 'path': '4099933735020494712', 'mixed': '4099933735020494712', 'compressed_cycles': 6325, 'min_even_slope': '1'}
{'D': 22, 'sp': [4, 5, 9, 13], 'path': '1450084819770727451566112', 'mixed': '1450084819770727451566112', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 23, 'sp': [4, 5, 9, 14], 'path': '94873758769630840781250000', 'mixed': '94873758769630840781250000', 'compressed_cycles': 628, 'min_even_slope': '1'}
{'D': 31, 'sp': [4, 5, 9, 22], 'path': '5927811262622170146980855708809869529547642', 'mixed': '5927811262622170146980855708809869529547642', 'compressed_cycles': 628, 'min_even_slope': '1'}
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      4,
      5,
      6
    ],
    "path": "85272",
    "mixed": "239096/3",
    "compressed_cycles": 1005,
    "min_even_slope": "1"
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      4,
      5,
      6
    ],
    "path": "312664/5",
    "mixed": "312664/5",
    "compressed_cycles": 835,
    "min_even_slope": "1"
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      5,
      6,
      7
    ],
    "path": "72375940",
    "mixed": "72375940",
    "compressed_cycles": 5485,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      5,
      6,
      11
    ],
    "path": "1561565959962624/5",
    "mixed": "1561565959962624/5",
    "compressed_cycles": 13000,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      5,
      6,
      11
    ],
    "path": "2080054657606464/5",
    "mixed": "2080054657606464/5",
    "compressed_cycles": 6325,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      6,
      11
    ],
    "path": "622758299706774",
    "mixed": "622758299706774",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      7,
      10
    ],
    "path": "7013817895226472/7",
    "mixed": "7013817895226472/7",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      5,
      6,
      13
    ],
    "path": "3958232082999001500",
    "mixed": "3958232082999001500",
    "compressed_cycles": 6325,
    "min_even_slope": "1"
  },
  {
    "D": 19,
    "sp": [
      4,
      5,
      7,
      12
    ],
    "path": "60809719758979872317/20",
    "mixed": "60809719758979872317/20",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 19,
    "sp": [
      4,
      5,
      8,
      11
    ],
    "path": "19206472990163440707/4",
    "mixed": "19206472990163440707/4",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      5,
      6,
      17
    ],
    "path": "1541787563153022229687500000/17",
    "mixed": "1541787563153022229687500000/17",
    "compressed_cycles": 6325,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      5,
      9,
      14
    ],
    "path": "756580103934506929687500000/7",
    "mixed": "756580103934506929687500000/7",
    "compressed_cycles": 6325,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "sp": [
      2,
      7,
      8,
      15
    ],
    "path": "1575515057729738071289062500/7",
    "mixed": "1575515057729738071289062500/7",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "sp": [
      2,
      7,
      10,
      13
    ],
    "path": "2478667696255831046484375000/7",
    "mixed": "2478667696255831046484375000/7",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 25,
    "sp": [
      8,
      11,
      14
    ],
    "path": "69223948867788597652350003491250/11",
    "mixed": "69223948867788597652350003491250/11",
    "compressed_cycles": 75,
    "min_even_slope": "1"
  },
  {
    "D": 27,
    "sp": [
      4,
      5,
      8,
      19
    ],
    "path": "169618653255622336787210311543590225/4",
    "mixed": "169618653255622336787210311543590225/4",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      5,
      6,
      23
    ],
    "path": "3670145922720528545364349852618417291920/23",
    "mixed": "3670145922720528545364349852618417291920/23",
    "compressed_cycles": 6325,
    "min_even_slope": "1"
  },
  {
    "D": 29,
    "sp": [
      2,
      7,
      11,
      18
    ],
    "path": "439390261594130508977262118703961172560",
    "mixed": "439390261594130508977262118703961172560",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 29,
    "sp": [
      4,
      5,
      8,
      21
    ],
    "path": "1807621982151831345785661729246083231520/7",
    "mixed": "1807621982151831345785661729246083231520/7",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 29,
    "sp": [
      4,
      5,
      12,
      17
    ],
    "path": "26778148684583354255752829052897340088019/85",
    "mixed": "26778148684583354255752829052897340088019/85",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 32,
    "sp": [
      2,
      7,
      13,
      19
    ],
    "path": "21292853651521663168761593019669276870742133760/13",
    "mixed": "21292853651521663168761593019669276870742133760/13",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 37,
    "sp": [
      2,
      7,
      15,
      22
    ],
    "path": "8241196675606121061605512702948498332106036098760675835976/77",
    "mixed": "8241196675606121061605512702948498332106036098760675835976/77",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 37,
    "sp": [
      4,
      5,
      8,
      29
    ],
    "path": "1630820498501186201953703465249749851723670893327365209995/29",
    "mixed": "1630820498501186201953703465249749851723670893327365209995/29",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "path": "466388574775200",
    "mixed": "466388574775200",
    "compressed_cycles": 38297,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "sp": [
      3,
      3,
      4,
      7,
      10
    ],
    "path": "2065116376874430/7",
    "mixed": "2065116376874430/7",
    "compressed_cycles": 3200,
    "min_even_slope": "1"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      5,
      8,
      11
    ],
    "path": "4099933735020494712",
    "mixed": "4099933735020494712",
    "compressed_cycles": 6325,
    "min_even_slope": "1"
  },
  {
    "D": 22,
    "sp": [
      4,
      5,
      9,
      13
    ],
    "path": "1450084819770727451566112",
    "mixed": "1450084819770727451566112",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "sp": [
      4,
      5,
      9,
      14
    ],
    "path": "94873758769630840781250000",
    "mixed": "94873758769630840781250000",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  },
  {
    "D": 31,
    "sp": [
      4,
      5,
      9,
      22
    ],
    "path": "5927811262622170146980855708809869529547642",
    "mixed": "5927811262622170146980855708809869529547642",
    "compressed_cycles": 628,
    "min_even_slope": "1"
  }
]

```

## Next falsifiable question

Can every remaining seventh-slack top profile (small complement residuals, noncomplement residuals, isolated lists) be excluded by exact support-aware Hall matching and weighted path/highpair/graph gates? Required complete disjoint inventory, independent support/vertex replay and exact weighted closure, no assumed matching. Next executable action: complete independent pair-support replay and remaining conditional weighted graph checks.


---

# All sixty isolated slack-seven carry profiles: exact weighted obstruction

**Group 13 mathematical research grid.** Scope all sixty isolated nonordinary profiles of complete seventh-slack carry theorem, D=d+7,s=D−5,H=2D, primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. Every weighted functional graph in these sixty profiles strictly exceeds previous sparse reference. No arbitrary support, global optimum or private target claim.

## 1. Exact strict matching

Signed Hall row-box criterion (minimal deficient S forces each strict T to intersect S in0 or≥2; normalize q·v=D; signed class λ≡−j h modD safe in every possible row contradicts primitive). 31 certificates verified by independent grouped vertex enumeration439 row patterns,2,776 vertices. Four unresolved single pair masks: D10(2,2,7,8),D12(9,10),D14(9,12),(10,11). Use two-sparse support: both strict only at common r, each at most one other row, enumerate neither/one/shared/distinct spare rows and all possible outside strict types, at most one empty row. Classes safe in all outside rows with neither high coefficient, explicitly require 0≤λ_i≤q_i for every outside role (pure strict outside row would otherwise violate); hence identical outside roles have identical λ and can safely collapse representative strict type. This explicit check handles duplicate2 in D10. Exhaust all signed violation assignments; exact rational vertex positive slack and independent strict Fourier–Motzkin give identical layout decisions, all48 layouts impossible. Thus strict matching unconditional in all60, no assumed matching.

## 2. Baseline and marked weighted comparisons

Safe strong inverse rows if h unit and g_k=−k h^−1 modD upper/parent admissible; otherwise strict affine `[D+Σ(D−k)W]/h`; O strong; leaf D/gcd(D,h). General rank budget `2+min_p #{h_i:p^v_p(D)|h_i}` (not assumed prime for every instance). Exact compressed even-cycle slope test including actual O→O slope D−1 for parity extensions, paid attached and strong cycle cuts, branch splitting to up to rank budget paths; bare pure weak cycles unit signed factors with multiple disjoint cycles permitted when larger budget. Baseline53 of56 pass. Three D13 baseline misses strengthened by unique positive-class rejected role affine bounds, at most one marked copy per type, valid convex mixtures with strict (or two class bounds only if unique role). All3 pass, minimum ratio1.1804839566. Independent exact complementary multiset path partition DP and actual even-cycle count-state enumeration (76,808 endpoint states) replay all56 bounds, including exact selected class/mixture checks.

## 3. Four remaining profiles

For D12(9,10), D14(9,12),(10,11), only bad even cycles are the high-pair 2cycle. Incomparable atoms orient larger diagonals, factor≥3, remove pair (no cycle columns in offcycle rows), use full original path budget as safe relaxation. Exact no-bad and pair lower factors pass; independent actual even states130 and complementary path partition DP match. Remaining D10(2,2,7,8) relaxed highpair bound undershoots, so no claim from it: complete canonical strict-matched graph gate, common p5 rank≤2, exact row strict/congruence/strong bounds, monotone shape caps, positive-class continuous rejection, absence-only row compression with abort on any survivor. Independent diagonal-first and weight-first exact match1,093 canonical shapes,64 below shape,42 continuous reject,22 exact processed, zero positive survivors. All60 weighted profiles closed.

## Appendix: exact sources and receipts

### `common.py` SHA-256 `5b47045e1b2a88df03fe7ab0e166618f7f3628f71477618331aa0a19de978b2c`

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

### `hall.py` SHA-256 `85f98742b81c2f5aa5a61a99e1b6abb1a1053d645f288d3cf6366bf82a4a2d30`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-5-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
 def collect(i,w,t):
  T.append(t)
  for k in range(i,n):
   if w+q[k]<D:collect(k+1,w+q[k],t|(1<<k))
 collect(0,0,0)
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<len(sp)) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
 # Also there must be enough compatible strict rows to cover S using |S|-1; superset of feasible Hall sets is fine.
 @functools.lru_cache(None)
 def bounds(lam,t):
  base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
  def opt(sign):
   z=F(base);r=rem
   for i in sorted(range(n),key=lambda i:sign*F(lam[i],q[i]),reverse=True):
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   raise AssertionError
  return opt(-1),opt(1)
 certificates=[];miss=[]
 for s in S:
  allowed=[t for t in T if (s&t).bit_count()!=1]
  ok=False
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<len(sp)):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}


from pathlib import Path
s=Path('math-radio-seven-slack-profile/classify_log.txt').read_text();A=json.loads(s[s.index('{\n'):]);out=[]
for D,sp in A['tiny_exceptions']:
 r=certify(D,sp);r['groups']=['isolated'];out.append(r);print(D,sp,r['certified'],r['miss'],flush=True)
Path('math-radio-seven-slack-isolated/hall_results.json').write_text(json.dumps(out,indent=2))

```

### `hall_replay.py` SHA-256 `d790de0954dab30faf909b4e38624a65fe883aa0c7298f2ce43b9829f80fdeab`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');data=json.loads((p/'hall_results.json').read_text())
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-5-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
 # Independent enumerate by strict subset cardinality; weights sorted and positive allow early termination.
 T=[]
 for k in range(n+1):
  if sum(sorted(q)[:k])>=D:break
  for I in itertools.combinations(range(n),k):
   if sum(q[i] for i in I)<D:T.append(frozenset(I))
 for s,j,lam,n_allowed in z['certificates']:
  assert all((lam[i]+j*h[i])%D==0 for i in range(n));assert 2<=j<D
  H={i for i in range(n) if s>>i&1};allowed=[I for I in T if len(H&I)!=1];assert len(allowed)==n_allowed
  for I in allowed:
   # Aggregate equal q, lambda and strict-bound groups; vertices all but one group at a bound.
   G=collections.Counter((q[i],lam[i],i in I) for i in range(n));V=list(G);lo=[G[g] if g[2] else 0 for g in V];hi=[None if g[2] else G[g] for g in V]
   witness=0
   for free in range(len(V)):
    other=[i for i in range(len(V)) if i!=free]
    for x in itertools.product(*[(lo[i],) if hi[i] is None else (lo[i],hi[i]) for i in other]):
     rem=D-sum(V[i][0]*v for i,v in zip(other,x));w=F(rem,V[free][0])
     if w<lo[free] or (hi[free] is not None and w>hi[free]):continue
     y=sum(V[i][1]*v for i,v in zip(other,x))+V[free][1]*w
     assert 0<=y<=D,(D,h,H,I,y);witness+=1;S['vertices']+=1
   assert witness;S['row_patterns']+=1
  S['certificates']+=1
 S['profiles']+=1;S['unresolved_Hall_sets']+=len(z['miss'])
print(json.dumps(dict(S),indent=2))

```

### `hall_replay_log.json` SHA-256 `17441bf87193833f6da34c915db7bd042ff2ab09c9705e6135836523bd9402f2`

```json
{
  "profiles": 60,
  "unresolved_Hall_sets": 4,
  "vertices": 2776,
  "row_patterns": 439,
  "certificates": 31
}

```

### `pair_support_sat.py` SHA-256 `b1214674cc60a9eea33ff4ca9b20f4215f37aa8bb62aad892c799e2a40fdfe5d`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,pair):
 h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(h.index(v) for v in pair);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all(0<=lam[i]<=q[i] for i in others) and all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);N=g+1
  eq=tuple(v[0] for v in V)+(0,);ineq=[]
  for i,v in enumerate(V):
   z=[0]*N;z[i]=-1;ineq.append((tuple(z),-G[v] if v[1] else 0))
   if not v[1]:z[i]=1;ineq.append((tuple(z),G[v]))
  z=[0]*N;z[-1]=-1;ineq.append((tuple(z),0))
  for j,(_,s) in enumerate(assign):ineq.append((tuple(v[2][j] if s==0 else -v[2][j] for v in V)+(1,),0 if s==0 else -D))
  for active in itertools.combinations(ineq,g):
   x=linear((eq,*[v for v,b in active]),(D,*[b for v,b in active]));S['vertex_trials']+=1
   if x is None or x[-1]<=0:continue
   if all(sum(a*b for a,b in zip(v,x))<=rhs for v,rhs in ineq):return True
  return False
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,pair=pair,classes=C,layouts=out,stats=dict(S),excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(10, [2, 2, 7, 8], (7, 8)), (12, [9, 10], (9, 10)), (14, [9, 12], (9, 12)), (14, [10, 11], (10, 11))]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_sat_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `pair_support_fm.py` SHA-256 `08ea4c05c4078507edfa3acf4e5d1afdc8aac07d079026103e686f396419d789`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,pair):
 h=tuple(sp)+(1,)*(D-5-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(h.index(v) for v in pair);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all(0<=lam[i]<=q[i] for i in others) and all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);ineq=[]
  def add(v,b,strict=False):ineq.append((tuple(map(F,v)),F(b),strict))
  add([v[0] for v in V],D);add([-v[0] for v in V],-D)
  for i,v in enumerate(V):
   a=[0]*g;a[i]=-1;add(a,-G[v] if v[1] else 0)
   if not v[1]:a[i]=1;add(a,G[v])
  for j,(_,s) in enumerate(assign):add([v[2][j] if s==0 else -v[2][j] for v in V],0 if s==0 else -D,True)
  def reduce(R):
   M={}
   for a,b,t in R:
    if not any(a):
     if b<0 or b==0 and t:return None
     continue
    k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k
    if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t)
   return [(a,b,t) for a,(b,t) in M.items()]
  R=reduce(ineq)
  while R is not None and R:
   g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t in R)*sum(a[i]<0 for a,b,t in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t) for a,b,t in R if not a[k]];S['elimination_pairs']+=len(P)*len(N)
   for a,b,t in P:
    for c,d,u in N:
     x=-c[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,c));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u))
   R=reduce(Z)
  return R is not None
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,pair=pair,classes=C,layouts=out,stats=dict(S),excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(10, [2, 2, 7, 8], (7, 8)), (12, [9, 10], (9, 10)), (14, [9, 12], (9, 12)), (14, [10, 11], (10, 11))]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_fm_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `pair_support_sat_results.json` SHA-256 `485476b173e8f2c831c4df502faf1f29f7bca143fc60f0656a84da26bd1c1432`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "pair": [
      7,
      8
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          6,
          6,
          4,
          8
        ]
      ],
      [
        2,
        4,
        [
          6,
          6,
          -4,
          4,
          8
        ]
      ],
      [
        2,
        8,
        [
          6,
          6,
          6,
          -6,
          8
        ]
      ],
      [
        2,
        12,
        [
          6,
          6,
          -4,
          -6,
          8
        ]
      ],
      [
        3,
        0,
        [
          4,
          4,
          9,
          6,
          7
        ]
      ],
      [
        3,
        4,
        [
          4,
          4,
          -1,
          6,
          7
        ]
      ],
      [
        3,
        8,
        [
          4,
          4,
          9,
          -4,
          7
        ]
      ],
      [
        3,
        12,
        [
          4,
          4,
          -1,
          -4,
          7
        ]
      ],
      [
        4,
        0,
        [
          2,
          2,
          2,
          8,
          6
        ]
      ],
      [
        4,
        4,
        [
          2,
          2,
          -8,
          8,
          6
        ]
      ],
      [
        4,
        8,
        [
          2,
          2,
          2,
          -2,
          6
        ]
      ],
      [
        4,
        12,
        [
          2,
          2,
          -8,
          -2,
          6
        ]
      ],
      [
        5,
        0,
        [
          0,
          0,
          5,
          0,
          5
        ]
      ],
      [
        5,
        4,
        [
          0,
          0,
          -5,
          0,
          5
        ]
      ],
      [
        5,
        8,
        [
          0,
          0,
          5,
          -10,
          5
        ]
      ],
      [
        5,
        12,
        [
          0,
          0,
          -5,
          -10,
          5
        ]
      ],
      [
        6,
        0,
        [
          8,
          8,
          8,
          2,
          4
        ]
      ],
      [
        6,
        4,
        [
          8,
          8,
          -2,
          2,
          4
        ]
      ],
      [
        6,
        8,
        [
          8,
          8,
          8,
          -8,
          4
        ]
      ],
      [
        6,
        12,
        [
          8,
          8,
          -2,
          -8,
          4
        ]
      ],
      [
        7,
        0,
        [
          6,
          6,
          1,
          4,
          3
        ]
      ],
      [
        7,
        4,
        [
          6,
          6,
          -9,
          4,
          3
        ]
      ],
      [
        7,
        8,
        [
          6,
          6,
          1,
          -6,
          3
        ]
      ],
      [
        7,
        12,
        [
          6,
          6,
          -9,
          -6,
          3
        ]
      ],
      [
        8,
        0,
        [
          4,
          4,
          4,
          6,
          2
        ]
      ],
      [
        8,
        4,
        [
          4,
          4,
          -6,
          6,
          2
        ]
      ],
      [
        8,
        8,
        [
          4,
          4,
          4,
          -4,
          2
        ]
      ],
      [
        8,
        12,
        [
          4,
          4,
          -6,
          -4,
          2
        ]
      ],
      [
        9,
        0,
        [
          2,
          2,
          7,
          8,
          1
        ]
      ],
      [
        9,
        4,
        [
          2,
          2,
          -3,
          8,
          1
        ]
      ],
      [
        9,
        8,
        [
          2,
          2,
          7,
          -2,
          1
        ]
      ],
      [
        9,
        12,
        [
          2,
          2,
          -3,
          -2,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            12,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            12
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 5,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 2100,
      "search_states": 61
    },
    "excluded": true
  },
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "pair": [
      9,
      10
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        1,
        [
          -6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        2,
        [
          6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        3,
        0,
        [
          9,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        1,
        [
          -3,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        2,
        [
          9,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        3,
        [
          -3,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        4,
        0,
        [
          0,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        1,
        [
          -12,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        2,
        [
          0,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        5,
        0,
        [
          3,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        1,
        [
          -9,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        2,
        [
          3,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        3,
        [
          -9,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        6,
        0,
        [
          6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        1,
        [
          -6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        2,
        [
          6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        3,
        [
          -6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        7,
        0,
        [
          9,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        1,
        [
          -3,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        2,
        [
          9,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        3,
        [
          -3,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        8,
        0,
        [
          0,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        1,
        [
          -12,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        2,
        [
          0,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        3,
        [
          -12,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        9,
        0,
        [
          3,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        1,
        [
          -9,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        2,
        [
          3,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        3,
        [
          -9,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        10,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        1,
        [
          -6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        2,
        [
          6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        11,
        0,
        [
          9,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        1,
        [
          -3,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        3,
        [
          -3,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 2465,
      "search_states": 88
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "pair": [
      9,
      12
    ],
    "classes": [
      [
        2,
        0,
        [
          10,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -4,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          10,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -4,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          1,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -13,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          1,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -13,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          6,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -8,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          6,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -8,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          11,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -3,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          11,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -3,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          2,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -12,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          2,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -12,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          12,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -2,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          12,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -2,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          3,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -11,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          3,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -11,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          8,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -6,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          8,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          13,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -1,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          13,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -1,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          4,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -10,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          4,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -10,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          9,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -5,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -5,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 818,
      "search_states": 44
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "pair": [
      10,
      11
    ],
    "classes": [
      [
        2,
        0,
        [
          8,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -6,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          8,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          12,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -2,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          12,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -2,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          2,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -12,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          2,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          6,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -8,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          6,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -8,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          10,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -4,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          10,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -4,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          0,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -14,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          4,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -10,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          4,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -10,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          8,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -6,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          8,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -6,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          12,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -2,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          12,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -2,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          2,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -12,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          2,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -12,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -8,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          6,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -8,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          10,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -4,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          10,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -4,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "vertex_trials": 424,
      "search_states": 35
    },
    "excluded": true
  }
]
```

### `pair_support_fm_results.json` SHA-256 `5256099d1099491e7c5ebe85e5335a1881cf13320c12359d2130af3376283b8e`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "pair": [
      7,
      8
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          6,
          6,
          4,
          8
        ]
      ],
      [
        2,
        4,
        [
          6,
          6,
          -4,
          4,
          8
        ]
      ],
      [
        2,
        8,
        [
          6,
          6,
          6,
          -6,
          8
        ]
      ],
      [
        2,
        12,
        [
          6,
          6,
          -4,
          -6,
          8
        ]
      ],
      [
        3,
        0,
        [
          4,
          4,
          9,
          6,
          7
        ]
      ],
      [
        3,
        4,
        [
          4,
          4,
          -1,
          6,
          7
        ]
      ],
      [
        3,
        8,
        [
          4,
          4,
          9,
          -4,
          7
        ]
      ],
      [
        3,
        12,
        [
          4,
          4,
          -1,
          -4,
          7
        ]
      ],
      [
        4,
        0,
        [
          2,
          2,
          2,
          8,
          6
        ]
      ],
      [
        4,
        4,
        [
          2,
          2,
          -8,
          8,
          6
        ]
      ],
      [
        4,
        8,
        [
          2,
          2,
          2,
          -2,
          6
        ]
      ],
      [
        4,
        12,
        [
          2,
          2,
          -8,
          -2,
          6
        ]
      ],
      [
        5,
        0,
        [
          0,
          0,
          5,
          0,
          5
        ]
      ],
      [
        5,
        4,
        [
          0,
          0,
          -5,
          0,
          5
        ]
      ],
      [
        5,
        8,
        [
          0,
          0,
          5,
          -10,
          5
        ]
      ],
      [
        5,
        12,
        [
          0,
          0,
          -5,
          -10,
          5
        ]
      ],
      [
        6,
        0,
        [
          8,
          8,
          8,
          2,
          4
        ]
      ],
      [
        6,
        4,
        [
          8,
          8,
          -2,
          2,
          4
        ]
      ],
      [
        6,
        8,
        [
          8,
          8,
          8,
          -8,
          4
        ]
      ],
      [
        6,
        12,
        [
          8,
          8,
          -2,
          -8,
          4
        ]
      ],
      [
        7,
        0,
        [
          6,
          6,
          1,
          4,
          3
        ]
      ],
      [
        7,
        4,
        [
          6,
          6,
          -9,
          4,
          3
        ]
      ],
      [
        7,
        8,
        [
          6,
          6,
          1,
          -6,
          3
        ]
      ],
      [
        7,
        12,
        [
          6,
          6,
          -9,
          -6,
          3
        ]
      ],
      [
        8,
        0,
        [
          4,
          4,
          4,
          6,
          2
        ]
      ],
      [
        8,
        4,
        [
          4,
          4,
          -6,
          6,
          2
        ]
      ],
      [
        8,
        8,
        [
          4,
          4,
          4,
          -4,
          2
        ]
      ],
      [
        8,
        12,
        [
          4,
          4,
          -6,
          -4,
          2
        ]
      ],
      [
        9,
        0,
        [
          2,
          2,
          7,
          8,
          1
        ]
      ],
      [
        9,
        4,
        [
          2,
          2,
          -3,
          8,
          1
        ]
      ],
      [
        9,
        8,
        [
          2,
          2,
          7,
          -2,
          1
        ]
      ],
      [
        9,
        12,
        [
          2,
          2,
          -3,
          -2,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            12,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            0,
            12
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 5,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            1,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            0,
            8
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            1,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            4
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            8
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            12,
            12
          ],
          [
            16,
            12
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 229,
      "search_states": 61
    },
    "excluded": true
  },
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "pair": [
      9,
      10
    ],
    "classes": [
      [
        2,
        0,
        [
          6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        1,
        [
          -6,
          4,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        2,
        [
          6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        3,
        0,
        [
          9,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        1,
        [
          -3,
          6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        2,
        [
          9,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        3,
        3,
        [
          -3,
          -6,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        4,
        0,
        [
          0,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        1,
        [
          -12,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        2,
        [
          0,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -4,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        5,
        0,
        [
          3,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        1,
        [
          -9,
          10,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        2,
        [
          3,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        5,
        3,
        [
          -9,
          -2,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        6,
        0,
        [
          6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        1,
        [
          -6,
          0,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        2,
        [
          6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        6,
        3,
        [
          -6,
          -12,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        7,
        0,
        [
          9,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        1,
        [
          -3,
          2,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        2,
        [
          9,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        7,
        3,
        [
          -3,
          -10,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        8,
        0,
        [
          0,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        1,
        [
          -12,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        2,
        [
          0,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        8,
        3,
        [
          -12,
          -8,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        9,
        0,
        [
          3,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        1,
        [
          -9,
          6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        2,
        [
          3,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        9,
        3,
        [
          -9,
          -6,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        10,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        1,
        [
          -6,
          8,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        2,
        [
          6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -4,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        11,
        0,
        [
          9,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        1,
        [
          -3,
          10,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        11,
        3,
        [
          -3,
          -2,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 7,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 8,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 11,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 538,
      "search_states": 88
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "pair": [
      9,
      12
    ],
    "classes": [
      [
        2,
        0,
        [
          10,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -4,
          4,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          10,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -4,
          -10,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          1,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -13,
          6,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          1,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -13,
          -8,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          6,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -8,
          8,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          6,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -8,
          -6,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          11,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -3,
          10,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          11,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -3,
          -4,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          2,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -12,
          12,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          2,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -12,
          -2,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -7,
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -7,
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          12,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -2,
          2,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          12,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -2,
          -12,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          3,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -11,
          4,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          3,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -11,
          -10,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          8,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -6,
          6,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          8,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -6,
          -8,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          13,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -1,
          8,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          13,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -1,
          -6,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          4,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -10,
          10,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          4,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -10,
          -4,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          9,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -5,
          12,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          9,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -5,
          -2,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 10,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 236,
      "search_states": 44
    },
    "excluded": true
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "pair": [
      10,
      11
    ],
    "classes": [
      [
        2,
        0,
        [
          8,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        1,
        [
          -6,
          6,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        2,
        [
          8,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        2,
        3,
        [
          -6,
          -8,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ]
      ],
      [
        3,
        0,
        [
          12,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        1,
        [
          -2,
          9,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        2,
        [
          12,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        3,
        3,
        [
          -2,
          -5,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ]
      ],
      [
        4,
        0,
        [
          2,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        1,
        [
          -12,
          12,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        2,
        [
          2,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        4,
        3,
        [
          -12,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ]
      ],
      [
        5,
        0,
        [
          6,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        1,
        [
          -8,
          1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        2,
        [
          6,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        5,
        3,
        [
          -8,
          -13,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ]
      ],
      [
        6,
        0,
        [
          10,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        1,
        [
          -4,
          4,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        2,
        [
          10,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        6,
        3,
        [
          -4,
          -10,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ]
      ],
      [
        7,
        0,
        [
          0,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        1,
        [
          -14,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        2,
        [
          0,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        7,
        3,
        [
          -14,
          -7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ]
      ],
      [
        8,
        0,
        [
          4,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        1,
        [
          -10,
          10,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        2,
        [
          4,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        8,
        3,
        [
          -10,
          -4,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ]
      ],
      [
        9,
        0,
        [
          8,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        1,
        [
          -6,
          13,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        2,
        [
          8,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        9,
        3,
        [
          -6,
          -1,
          5,
          5,
          5,
          5,
          5,
          5,
          5
        ]
      ],
      [
        10,
        0,
        [
          12,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        1,
        [
          -2,
          2,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        2,
        [
          12,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        10,
        3,
        [
          -2,
          -12,
          4,
          4,
          4,
          4,
          4,
          4,
          4
        ]
      ],
      [
        11,
        0,
        [
          2,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        1,
        [
          -12,
          5,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        2,
        [
          2,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        11,
        3,
        [
          -12,
          -9,
          3,
          3,
          3,
          3,
          3,
          3,
          3
        ]
      ],
      [
        12,
        0,
        [
          6,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        1,
        [
          -8,
          8,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        2,
        [
          6,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        12,
        3,
        [
          -8,
          -6,
          2,
          2,
          2,
          2,
          2,
          2,
          2
        ]
      ],
      [
        13,
        0,
        [
          10,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        1,
        [
          -4,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        2,
        [
          10,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      [
        13,
        3,
        [
          -4,
          -3,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ]
      ]
    ],
    "layouts": [
      {
        "layout": [
          [
            3,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            0,
            3
          ]
        ],
        "states": 2,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            0,
            2
          ]
        ],
        "states": 6,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            1
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            2
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      },
      {
        "layout": [
          [
            3,
            3
          ],
          [
            4,
            3
          ]
        ],
        "states": 3,
        "possible": false,
        "assignment": null
      }
    ],
    "stats": {
      "elimination_pairs": 152,
      "search_states": 35
    },
    "excluded": true
  }
]
```

### `path_base.py` SHA-256 `bfce7153cbaf627ae51b8e1576519fcb9f8e0054a4b4bf8c69e4fe3c7f67ba03`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=F(10**20);ct=0
 for m in range(1,len(special)+1):
  for q in set(itertools.permutations(special,m)):
   for bits in itertools.product((0,1),repeat=m):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,(1,0)) if b else (k,)));r=sum(bits)
    if len(seq)<2 or r>O:continue
    z=math.prod(S[i,k] for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<r<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:return {'reason':'even-cycle','cycle':seq,'slope':str(z),'strong':sorted(strong)}
    mc=min(mc,z)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}

if __name__=='__main__':
 for z in A:
  if z['miss']:continue
  r=solve(z['D'],z['sp']);r.update(D=z['D'],sp=z['sp'],groups=z['groups']);out.append(r);print(r,flush=True)
 (p/'path_base_results.json').write_text(json.dumps(out,indent=2))

```

### `path_fast.py` SHA-256 `b356770078a53f0c60df2228887bb5638ea1dc43b93e9e8b1212f4e2b29744c7`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=None;ct=0
 for first in V:
  fi=V.index(first)
  @functools.lru_cache(None)
  def cyc(rem,last):
   if sum(rem)==1:return F(1) if last==first and rem[fi] else None
   j=V.index(last);q=rem[:j]+(rem[j]-1,)+rem[j+1:];z=[]
   for k,v in enumerate(V):
    if q[k] and (v,last) in S:
     x=cyc(q,v)
     if x is not None:z.append(x*S[v,last])
   return min(z) if z else None
  for rem in itertools.product(*(range(x+1) for x in cnt)):
   if not rem[fi] or sum(rem)<2 or sum(rem)%2:continue
   for j,last in enumerate(V):
    if not rem[j] or (last,first) not in S:continue
    x=cyc(rem,last)
    if x is None:continue
    z=x*S[last,first];ct+=1
    if z<1:return {'reason':'even-cycle','slope':str(z),'strong':sorted(strong)}
    mc=z if mc is None else min(mc,z)
 if mc is None:mc=F(1)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}


```

### `path_marked.py` SHA-256 `9a93882352aa7ac6c751190f8b02a4c189ab953176e84b8f690db06c986b975a`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-isolated');from path_fast import solve
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'path_base_results.json').read_text());out=[]
for r in A:
 if r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));strong=set(r['strong'])
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts={}
 for i,L in J.items():
  Q=[('strict',F(D,i),{k:base(i,k) for k in V})]+[(str(j),F(D,de[i]),{k:F(-de[k],de[i]) for k in V}) for j,de in L];C={}
  for u,v in itertools.combinations(Q,2):
   if h.count(i)>1 and u[0]!='strict':continue
   theta={F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)}
   for k in V:
    if u[2][k]!=v[2][k]:
     t=(1-v[2][k])/(u[2][k]-v[2][k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*u[1]+(1-t)*v[1];c={k:t*u[2][k]+(1-t)*v[2][k] for k in V}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):
     if a==Q[0][1] and c==Q[0][2]:continue
     C[(a,tuple(c.items()))]=(a,c,u[0],v[0],str(t))
  opts[i]=sorted(C.values(),key=lambda z:(z[0],min(q for k,q in z[1].items() if k!=i or h.count(i)>1)),reverse=True)
 # Try one mark, then small combinations; stop on rigorously passing witness.
 best=None;marks0=None;tested=0
 for m in range(1,len(opts)+1):
  if best and best.get('passed') or tested>=1200:break
  for I in itertools.combinations(opts,m):
   if best and best.get('passed') or tested>=1200:break
   for comb in itertools.product(*(opts[i] for i in I)):
    marks={i:(x[0],x[1]) for i,x in zip(I,comb)};z=solve(D,sp,marks);tested+=1
    if z.get('ratio',0)>(best or {}).get('ratio',0):best=z;marks0={i:x for i,x in zip(I,comb)}
    if z.get('passed') or tested>=1200:break
 if best:
  best.update(D=D,sp=sp,groups=r['groups'],tested=tested,marks={str(i):[str(x[0]),{str(k):str(v) for k,v in x[1].items()},x[2],x[3],x[4]] for i,x in marks0.items()})
 else:best={'D':D,'sp':sp,'groups':r['groups'],'tested':tested,'no_paid_mark':True,'class_options':{str(i):len(v) for i,v in opts.items()}}
 out.append(best);print(best,flush=True)
 (p/'path_marked_results.json').write_text(json.dumps(out,indent=2))

```

### `path_all_replay.py` SHA-256 `0fa906c66c4d508a6ad5a0a3f9310fcd8aef1512b3171e2a9d3ec5ded5fc673d`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=[]
for name in ['path_base_results.json','path_marked_results.json']:
 for r in json.loads((p/name).read_text()):
  if r.get('passed'):A.append((name,r))
out=[]
for name,r in A:
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong=set(r['strong']);marks={int(k):v for k,v in r.get('marks',{}).items()};roles=[(i,0) for i in h]
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 for i,x in marks.items():
  roles.remove((i,0));roles.append((i,1));t=F(x[4]);assert 0<=t<=1
  def check(label):
   if label=='strict':return F(D,i),{k:base(i,k) for k in V0}
   j=int(label);de={k:(-j*k)%D-(D-k) for k in V0};pos={k:v for k,v in de.items() if v>0};rej=[]
   for k in V0:
    if de[k]>0 or any(-de[k]*base(k,v)<w for v,w in pos.items() if v!=k or h.count(k)>1):rej.append(k)
   assert rej==[i] and de[i]>0
   return F(D,de[i]),{k:F(-de[k],de[i]) for k in V0}
  if h.count(i)>1:assert 'strict' in x[2:4]
  a,b=check(x[2]);c,d=check(x[3]);assert t*a+(1-t)*c==F(x[0]);assert all(t*b[k]+(1-t)*d[k]==F(x[1][str(k)]) for k in V0)
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);blocks=r['blocks']
 def aff(i,k):
  H,M=V[i];K=V[k][0]
  if M:return F(marks[H][0]),F(marks[H][1][str(K)])
  return F(D,1 if H in strong else H),base(H,K)
 C={(i,k):sum(aff(i,k)) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};S={(i,k):aff(i,k)[1] for i,k in C};L=[F(D,math.gcd(D,v[0])) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(z)*split(tuple(x-y for x,y in zip(q,z)),b-1) for z in itertools.product(*(range(x+1) for x in q)))
 z=split(cnt,blocks);assert z==F(r['path'])
 # Independent actual even-cycle DP, no O-run compression.
 best=None;ct=0
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);vals=[u*S[i,last] for i in range(n) if z[i] and (u:=cyc(z,i)) is not None];return min(vals) if vals else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last] or (last,first) not in S:continue
    v=cyc(q,last)
    if v is not None:v*=S[last,first];best=v if best is None else min(best,v);ct+=1
 assert best is None or best>=1
 weak=[V.index(v) for v in roles if v[0] not in strong];cycopts={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1);cycopts[use]=min(cycopts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in cycopts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 v=mix(cnt,blocks);assert v==F(r['mixed_min']) and v>r['reference'];out.append(dict(D=D,sp=sp,source=name,path=str(z),mixed=str(v),cycle_endpoint_states=ct,min_even_slope=str(best),marks=len(marks)))
 print(out[-1],flush=True)
(p/'path_all_replay_results.json').write_text(json.dumps(out,indent=2))

```

### `path_base_results.json` SHA-256 `042cb2cea704fd3eb40bbc7deab78b150c386d1c955f6162f83de7f03ee6146b`

```json
[
  {
    "strong": [
      1,
      5
    ],
    "blocks": 2,
    "even_cycles": 518,
    "min_even_slope": "32/21",
    "path": "1687675/21",
    "mixed_min": "1563320/21",
    "reference": 53900,
    "ratio": 1.3811467444120504,
    "passed": true,
    "D": 11,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 429,
    "min_even_slope": "36/25",
    "path": "104907",
    "mixed_min": "104907",
    "reference": 53900,
    "ratio": 1.9463265306122448,
    "passed": true,
    "D": 11,
    "sp": [
      2,
      2,
      5,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 2642,
    "min_even_slope": "18/5",
    "path": "263416608/5",
    "mixed_min": "255235968/5",
    "reference": 55957902,
    "ratio": 0.9122428071016673,
    "passed": false,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9
    ],
    "blocks": 2,
    "even_cycles": 1493,
    "min_even_slope": "20/7",
    "path": "982566000/7",
    "mixed_min": "982566000/7",
    "reference": 55957902,
    "ratio": 2.508431631846588,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7
    ],
    "blocks": 2,
    "even_cycles": 16880,
    "min_even_slope": "18/5",
    "path": "870062193/10",
    "mixed_min": "870062193/10",
    "reference": 55957902,
    "ratio": 1.5548513470001073,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 8588,
    "min_even_slope": "18/5",
    "path": "546955318/15",
    "mixed_min": "546955318/15",
    "reference": 55957902,
    "ratio": 0.6516271440388646,
    "passed": false,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7
    ],
    "blocks": 2,
    "even_cycles": 8316,
    "min_even_slope": "64/25",
    "path": "2531090016/25",
    "mixed_min": "2531090016/25",
    "reference": 55957902,
    "ratio": 1.8092815674183067,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9
    ],
    "blocks": 2,
    "even_cycles": 2780,
    "min_even_slope": "20/7",
    "path": "1113574800/7",
    "mixed_min": "1113574800/7",
    "reference": 55957902,
    "ratio": 2.842889182759466,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 16385,
    "min_even_slope": "18/5",
    "path": "373696180/9",
    "mixed_min": "373696180/9",
    "reference": 55957902,
    "ratio": 0.7420184870007774,
    "passed": false,
    "D": 13,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7
    ],
    "blocks": 2,
    "even_cycles": 2780,
    "min_even_slope": "18/5",
    "path": "607662484/5",
    "mixed_min": "607662484/5",
    "reference": 55957902,
    "ratio": 2.171855849777928,
    "passed": true,
    "D": 13,
    "sp": [
      3,
      4,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      11
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "8/3",
    "path": "905975744100",
    "mixed_min": "905975744100",
    "reference": 110716875000,
    "ratio": 8.182815348608782,
    "passed": true,
    "D": 15,
    "sp": [
      2,
      2,
      9,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      11
    ],
    "blocks": 2,
    "even_cycles": 44246,
    "min_even_slope": "24/7",
    "path": "5459610311147520/7",
    "mixed_min": "5459610311147520/7",
    "reference": 282490285676170,
    "ratio": 2.7609598266257307,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      7,
      9
    ],
    "blocks": 2,
    "even_cycles": 44246,
    "min_even_slope": "18",
    "path": "4626247633920000",
    "mixed_min": "4626247633920000",
    "reference": 282490285676170,
    "ratio": 16.37666096321363,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7,
      13
    ],
    "blocks": 2,
    "even_cycles": 3351,
    "min_even_slope": "18",
    "path": "7760705884259328",
    "mixed_min": "7760705884259328",
    "reference": 282490285676170,
    "ratio": 27.472469949482573,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      8,
      11
    ],
    "blocks": 2,
    "even_cycles": 13000,
    "min_even_slope": "18",
    "path": "6243165494691840",
    "mixed_min": "6243165494691840",
    "reference": 282490285676170,
    "ratio": 22.10046083442541,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      2,
      3,
      8,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      11
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "24/7",
    "path": "3525998325949440/7",
    "mixed_min": "3525998325949440/7",
    "reference": 282490285676170,
    "ratio": 1.7831198880291177,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      7,
      9
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "20/3",
    "path": "5035863309840000",
    "mixed_min": "5035863309840000",
    "reference": 282490285676170,
    "ratio": 17.826677819331504,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      5,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7,
      13
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "20/3",
    "path": "8447851717761456",
    "mixed_min": "8447851717761456",
    "reference": 282490285676170,
    "ratio": 29.904928226259678,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      5,
      6,
      9
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "18",
    "path": "10939978914480000",
    "mixed_min": "10939978914480000",
    "reference": 282490285676170,
    "ratio": 38.72692077992706,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      2,
      4,
      5,
      6,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      8,
      11
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "18",
    "path": "4032044381988480",
    "mixed_min": "4032044381988480",
    "reference": 282490285676170,
    "ratio": 14.273214288899743,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      3,
      3,
      8,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      11
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/7",
    "path": "10886564261791350/7",
    "mixed_min": "10886564261791350/7",
    "reference": 282490285676170,
    "ratio": 5.50540512303849,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      3,
      4,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      9
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/7",
    "path": "12299764827487500/7",
    "mixed_min": "12299764827487500/7",
    "reference": 282490285676170,
    "ratio": 6.2200696808522755,
    "passed": true,
    "D": 17,
    "sp": [
      2,
      4,
      5,
      7,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      5,
      6,
      9
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "18",
    "path": "17875469713805550",
    "mixed_min": "17875469713805550",
    "reference": 282490285676170,
    "ratio": 63.27817493270165,
    "passed": true,
    "D": 17,
    "sp": [
      3,
      4,
      5,
      6,
      9
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      8,
      11
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "18",
    "path": "13928937439329000",
    "mixed_min": "13928937439329000",
    "reference": 282490285676170,
    "ratio": 49.30766877872856,
    "passed": true,
    "D": 17,
    "sp": [
      3,
      4,
      8,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 366019,
    "min_even_slope": "20",
    "path": "6282418770042480000",
    "mixed_min": "6282418770042480000",
    "reference": 1596246330084323268,
    "ratio": 3.935745161406639,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 358484,
    "min_even_slope": "20",
    "path": "4129246850021748000",
    "mixed_min": "4129246850021748000",
    "reference": 1596246330084323268,
    "ratio": 2.5868481400383967,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 713617,
    "min_even_slope": "20",
    "path": "18402654366401356800",
    "mixed_min": "18402654366401356800",
    "reference": 1596246330084323268,
    "ratio": 11.528705826643447,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 180641,
    "min_even_slope": "21/2",
    "path": "10918681574576737500",
    "mixed_min": "10918681574576737500",
    "reference": 1596246330084323268,
    "ratio": 6.840223447216914,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 90868,
    "min_even_slope": "20",
    "path": "5501414270347905000",
    "mixed_min": "5501414270347905000",
    "reference": 1596246330084323268,
    "ratio": 3.446469486985312,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 269085,
    "min_even_slope": "20",
    "path": "11365946064579520512",
    "mixed_min": "11365946064579520512",
    "reference": 1596246330084323268,
    "ratio": 7.120421109428081,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      13
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "24/5",
    "path": "5386549576791190500",
    "mixed_min": "5386549576791190500",
    "reference": 1596246330084323268,
    "ratio": 3.3745102339603443,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "112/55",
    "path": "14803515679609572804/5",
    "mixed_min": "14803515679609572804/5",
    "reference": 1596246330084323268,
    "ratio": 1.8547908804059787,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      5,
      9,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      15
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "28/9",
    "path": "19749624680929251744",
    "mixed_min": "19749624680929251744",
    "reference": 1596246330084323268,
    "ratio": 12.372541949641294,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      9,
      15
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      11,
      13
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "20",
    "path": "164333458739366337600",
    "mixed_min": "164333458739366337600",
    "reference": 1596246330084323268,
    "ratio": 102.94993676238258,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      2,
      11,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "21/2",
    "path": "7176524384716658125",
    "mixed_min": "7176524384716658125",
    "reference": 1596246330084323268,
    "ratio": 4.4958752602660965,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 38297,
    "min_even_slope": "225/16",
    "path": "13126432275669283200",
    "mixed_min": "13126432275669283200",
    "reference": 1596246330084323268,
    "ratio": 8.223312422573192,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      4,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      13
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "24/5",
    "path": "31306017383719375500",
    "mixed_min": "31306017383719375500",
    "reference": 1596246330084323268,
    "ratio": 19.612272112203136,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      3,
      10,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      11
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/5",
    "path": "274081560508278289008/35",
    "mixed_min": "274081560508278289008/35",
    "reference": 1596246330084323268,
    "ratio": 4.905822855294693,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      4,
      5,
      7,
      11
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "21/2",
    "path": "40854090100333045536",
    "mixed_min": "40854090100333045536",
    "reference": 1596246330084323268,
    "ratio": 25.593850604608683,
    "passed": true,
    "D": 19,
    "sp": [
      2,
      4,
      6,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 13000,
    "min_even_slope": "20",
    "path": "45428704177871848960/3",
    "mixed_min": "45428704177871848960/3",
    "reference": 1596246330084323268,
    "ratio": 9.486569276449965,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      3,
      3,
      4,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      5,
      13
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "21/2",
    "path": "87143510385845134375/4",
    "mixed_min": "87143510385845134375/4",
    "reference": 1596246330084323268,
    "ratio": 13.648192754379222,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      4,
      4,
      5,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "24/5",
    "path": "51107292200105830080",
    "mixed_min": "51107292200105830080",
    "reference": 1596246330084323268,
    "ratio": 32.01717130801863,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      4,
      5,
      7,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      10
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "27/8",
    "path": "49082077829187618600",
    "mixed_min": "49082077829187618600",
    "reference": 1596246330084323268,
    "ratio": 30.748435817293192,
    "passed": true,
    "D": 19,
    "sp": [
      3,
      7,
      8,
      10
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      11
    ],
    "blocks": 2,
    "even_cycles": 75,
    "min_even_slope": "17/7",
    "path": "26786277570192469477200/7",
    "mixed_min": "26786277570192469477200/7",
    "reference": 94421386718750000000,
    "ratio": 40.52695278511713,
    "passed": true,
    "D": 20,
    "sp": [
      3,
      11,
      14
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      17
    ],
    "blocks": 2,
    "even_cycles": 46136,
    "min_even_slope": "30/7",
    "path": "1865562951415156897921875000/7",
    "mixed_min": "1865562951415156897921875000/7",
    "reference": 60949711685089658393269104,
    "ratio": 4.372604655396675,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      17
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      17
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "30/7",
    "path": "1215442528952299191070312500/7",
    "mixed_min": "1215442528952299191070312500/7",
    "reference": 60949711685089658393269104,
    "ratio": 2.848818184576621,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      17
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      5,
      11,
      13
    ],
    "blocks": 2,
    "even_cycles": 3200,
    "min_even_slope": "24",
    "path": "4893033921239122312500000000",
    "mixed_min": "4893033921239122312500000000",
    "reference": 60949711685089658393269104,
    "ratio": 80.2798534391775,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      5,
      11,
      13
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      9,
      19
    ],
    "blocks": 2,
    "even_cycles": 319,
    "min_even_slope": "24",
    "path": "7072088534312458495781250000",
    "mixed_min": "7072088534312458495781250000",
    "reference": 60949711685089658393269104,
    "ratio": 116.03153384632873,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      2,
      9,
      19
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      17
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "30/7",
    "path": "1064359027972114777880859375/2",
    "mixed_min": "1064359027972114777880859375/2",
    "reference": 60949711685089658393269104,
    "ratio": 8.731452524922219,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      3,
      4,
      7,
      17
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      11,
      15
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "24",
    "path": "8719692693774410003906250000",
    "mixed_min": "8719692693774410003906250000",
    "reference": 60949711685089658393269104,
    "ratio": 143.06372339916317,
    "passed": true,
    "D": 23,
    "sp": [
      2,
      4,
      11,
      15
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      11
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "30/7",
    "path": "1470707681609732343750000000",
    "mixed_min": "1470707681609732343750000000",
    "reference": 60949711685089658393269104,
    "ratio": 24.12985461208534,
    "passed": true,
    "D": 23,
    "sp": [
      3,
      4,
      11,
      14
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      4,
      5,
      7,
      19
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "28",
    "path": "1331883845655193566097827616891837440",
    "mixed_min": "1331883845655193566097827616891837440",
    "reference": 9615085487701864930430215943137740,
    "ratio": 138.52022921259868,
    "passed": true,
    "D": 27,
    "sp": [
      2,
      4,
      5,
      7,
      19
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      23
    ],
    "blocks": 2,
    "even_cycles": 46136,
    "min_even_slope": "30",
    "path": "2590541663353054367692310596368083721600",
    "mixed_min": "2590541663353054367692310596368083721600",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 22.418337553456492,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      23
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      7,
      23
    ],
    "blocks": 2,
    "even_cycles": 19308,
    "min_even_slope": "30",
    "path": "1696187993862118931227108128574340532000",
    "mixed_min": "1696187993862118931227108128574340532000",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 14.678673398096514,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      23
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      7,
      23
    ],
    "blocks": 2,
    "even_cycles": 6325,
    "min_even_slope": "30",
    "path": "5176067928533162998748919516335582368575",
    "mixed_min": "5176067928533162998748919516335582368575",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 44.79327225769552,
    "passed": true,
    "D": 29,
    "sp": [
      2,
      3,
      4,
      7,
      23
    ],
    "groups": [
      "isolated"
    ]
  },
  {
    "strong": [
      1,
      3,
      4,
      14,
      17
    ],
    "blocks": 2,
    "even_cycles": 628,
    "min_even_slope": "30",
    "path": "34845600359828246387910729684099955172280",
    "mixed_min": "34845600359828246387910729684099955172280",
    "reference": 115554583705232891220194129260224505550,
    "ratio": 301.55100076960656,
    "passed": true,
    "D": 29,
    "sp": [
      3,
      4,
      14,
      17
    ],
    "groups": [
      "isolated"
    ]
  }
]
```

### `path_marked_results.json` SHA-256 `22f39570b619a5c488d0100090b00eba67a276ac3222ab42ee9fd76393686ef9`

```json
[
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 164,
    "min_even_slope": "16/3",
    "path": "97349616",
    "mixed_min": "95713488",
    "reference": 55957902,
    "ratio": 1.710455263315626,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ],
    "tested": 1,
    "marks": {
      "5": [
        "13/2",
        {
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        },
        "3",
        "11",
        "0"
      ]
    }
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 364,
    "min_even_slope": "16/3",
    "path": "202135661/3",
    "mixed_min": "202135661/3",
    "reference": 55957902,
    "ratio": 1.2040936357239889,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      7
    ],
    "groups": [
      "isolated"
    ],
    "tested": 1,
    "marks": {
      "5": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "5": "-1",
          "7": "5/2"
        },
        "3",
        "11",
        "0"
      ]
    }
  },
  {
    "strong": [
      1,
      7
    ],
    "blocks": 2,
    "even_cycles": 712,
    "min_even_slope": "1",
    "path": "594516650/9",
    "mixed_min": "594516650/9",
    "reference": 55957902,
    "ratio": 1.1804839565921459,
    "passed": true,
    "D": 13,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      7
    ],
    "groups": [
      "isolated"
    ],
    "tested": 1,
    "marks": {
      "5": [
        "13/2",
        {
          "1": "5",
          "2": "7/2",
          "3": "2",
          "4": "1/2",
          "5": "-1",
          "7": "5/2"
        },
        "3",
        "11",
        "0"
      ]
    }
  }
]
```

### `path_all_replay_results.json` SHA-256 `65eb0177c75a9be9faa0f0c98f758c5847ac0f8b415da4256b928c0feffdec98`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "1687675/21",
    "mixed": "1563320/21",
    "cycle_endpoint_states": 86,
    "min_even_slope": "32/21",
    "marks": 0
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "104907",
    "mixed": "104907",
    "cycle_endpoint_states": 86,
    "min_even_slope": "36/25",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "982566000/7",
    "mixed": "982566000/7",
    "cycle_endpoint_states": 164,
    "min_even_slope": "20/7",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "870062193/10",
    "mixed": "870062193/10",
    "cycle_endpoint_states": 592,
    "min_even_slope": "18/5",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "2531090016/25",
    "mixed": "2531090016/25",
    "cycle_endpoint_states": 442,
    "min_even_slope": "64/25",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "1113574800/7",
    "mixed": "1113574800/7",
    "cycle_endpoint_states": 364,
    "min_even_slope": "20/7",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      3,
      4,
      4,
      5,
      7
    ],
    "source": "path_base_results.json",
    "path": "607662484/5",
    "mixed": "607662484/5",
    "cycle_endpoint_states": 364,
    "min_even_slope": "18/5",
    "marks": 0
  },
  {
    "D": 15,
    "sp": [
      2,
      2,
      9,
      11
    ],
    "source": "path_base_results.json",
    "path": "905975744100",
    "mixed": "905975744100",
    "cycle_endpoint_states": 242,
    "min_even_slope": "8/3",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "5459610311147520/7",
    "mixed": "5459610311147520/7",
    "cycle_endpoint_states": 1080,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "4626247633920000",
    "mixed": "4626247633920000",
    "cycle_endpoint_states": 1080,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      2,
      7,
      13
    ],
    "source": "path_base_results.json",
    "path": "7760705884259328",
    "mixed": "7760705884259328",
    "cycle_endpoint_states": 456,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      2,
      3,
      8,
      11
    ],
    "source": "path_base_results.json",
    "path": "6243165494691840",
    "mixed": "6243165494691840",
    "cycle_endpoint_states": 988,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "3525998325949440/7",
    "mixed": "3525998325949440/7",
    "cycle_endpoint_states": 1190,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      5,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "5035863309840000",
    "mixed": "5035863309840000",
    "cycle_endpoint_states": 1896,
    "min_even_slope": "20/3",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      3,
      7,
      13
    ],
    "source": "path_base_results.json",
    "path": "8447851717761456",
    "mixed": "8447851717761456",
    "cycle_endpoint_states": 804,
    "min_even_slope": "20/3",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      2,
      4,
      5,
      6,
      9
    ],
    "source": "path_base_results.json",
    "path": "10939978914480000",
    "mixed": "10939978914480000",
    "cycle_endpoint_states": 1896,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      3,
      8,
      11
    ],
    "source": "path_base_results.json",
    "path": "4032044381988480",
    "mixed": "4032044381988480",
    "cycle_endpoint_states": 804,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      4,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "10886564261791350/7",
    "mixed": "10886564261791350/7",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      2,
      4,
      5,
      7,
      9
    ],
    "source": "path_base_results.json",
    "path": "12299764827487500/7",
    "mixed": "12299764827487500/7",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "24/7",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      3,
      4,
      5,
      6,
      9
    ],
    "source": "path_base_results.json",
    "path": "17875469713805550",
    "mixed": "17875469713805550",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 17,
    "sp": [
      3,
      4,
      8,
      11
    ],
    "source": "path_base_results.json",
    "path": "13928937439329000",
    "mixed": "13928937439329000",
    "cycle_endpoint_states": 528,
    "min_even_slope": "18",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "6282418770042480000",
    "mixed": "6282418770042480000",
    "cycle_endpoint_states": 1576,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "4129246850021748000",
    "mixed": "4129246850021748000",
    "cycle_endpoint_states": 2180,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "18402654366401356800",
    "mixed": "18402654366401356800",
    "cycle_endpoint_states": 3448,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "10918681574576737500",
    "mixed": "10918681574576737500",
    "cycle_endpoint_states": 3088,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "5501414270347905000",
    "mixed": "5501414270347905000",
    "cycle_endpoint_states": 1948,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      3,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "11365946064579520512",
    "mixed": "11365946064579520512",
    "cycle_endpoint_states": 3676,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      3,
      5,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "5386549576791190500",
    "mixed": "5386549576791190500",
    "cycle_endpoint_states": 1564,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      5,
      9,
      11
    ],
    "source": "path_base_results.json",
    "path": "14803515679609572804/5",
    "mixed": "14803515679609572804/5",
    "cycle_endpoint_states": 1024,
    "min_even_slope": "112/55",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      9,
      15
    ],
    "source": "path_base_results.json",
    "path": "19749624680929251744",
    "mixed": "19749624680929251744",
    "cycle_endpoint_states": 398,
    "min_even_slope": "28/9",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      11,
      13
    ],
    "source": "path_base_results.json",
    "path": "164333458739366337600",
    "mixed": "164333458739366337600",
    "cycle_endpoint_states": 398,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "7176524384716658125",
    "mixed": "7176524384716658125",
    "cycle_endpoint_states": 2488,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "13126432275669283200",
    "mixed": "13126432275669283200",
    "cycle_endpoint_states": 2488,
    "min_even_slope": "225/16",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      10,
      13
    ],
    "source": "path_base_results.json",
    "path": "31306017383719375500",
    "mixed": "31306017383719375500",
    "cycle_endpoint_states": 656,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      4,
      5,
      7,
      11
    ],
    "source": "path_base_results.json",
    "path": "274081560508278289008/35",
    "mixed": "274081560508278289008/35",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      2,
      4,
      6,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "40854090100333045536",
    "mixed": "40854090100333045536",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      3,
      3,
      4,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "45428704177871848960/3",
    "mixed": "45428704177871848960/3",
    "cycle_endpoint_states": 1300,
    "min_even_slope": "20",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      4,
      5,
      13
    ],
    "source": "path_base_results.json",
    "path": "87143510385845134375/4",
    "mixed": "87143510385845134375/4",
    "cycle_endpoint_states": 1024,
    "min_even_slope": "21/2",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      5,
      7,
      10
    ],
    "source": "path_base_results.json",
    "path": "51107292200105830080",
    "mixed": "51107292200105830080",
    "cycle_endpoint_states": 1648,
    "min_even_slope": "24/5",
    "marks": 0
  },
  {
    "D": 19,
    "sp": [
      3,
      7,
      8,
      10
    ],
    "source": "path_base_results.json",
    "path": "49082077829187618600",
    "mixed": "49082077829187618600",
    "cycle_endpoint_states": 656,
    "min_even_slope": "27/8",
    "marks": 0
  },
  {
    "D": 20,
    "sp": [
      3,
      11,
      14
    ],
    "source": "path_base_results.json",
    "path": "26786277570192469477200/7",
    "mixed": "26786277570192469477200/7",
    "cycle_endpoint_states": 266,
    "min_even_slope": "17/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      17
    ],
    "source": "path_base_results.json",
    "path": "1865562951415156897921875000/7",
    "mixed": "1865562951415156897921875000/7",
    "cycle_endpoint_states": 2292,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      17
    ],
    "source": "path_base_results.json",
    "path": "1215442528952299191070312500/7",
    "mixed": "1215442528952299191070312500/7",
    "cycle_endpoint_states": 2312,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      5,
      11,
      13
    ],
    "source": "path_base_results.json",
    "path": "4893033921239122312500000000",
    "mixed": "4893033921239122312500000000",
    "cycle_endpoint_states": 1464,
    "min_even_slope": "24",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      2,
      9,
      19
    ],
    "source": "path_base_results.json",
    "path": "7072088534312458495781250000",
    "mixed": "7072088534312458495781250000",
    "cycle_endpoint_states": 554,
    "min_even_slope": "24",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      4,
      7,
      17
    ],
    "source": "path_base_results.json",
    "path": "1064359027972114777880859375/2",
    "mixed": "1064359027972114777880859375/2",
    "cycle_endpoint_states": 2352,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      2,
      4,
      11,
      15
    ],
    "source": "path_base_results.json",
    "path": "8719692693774410003906250000",
    "mixed": "8719692693774410003906250000",
    "cycle_endpoint_states": 912,
    "min_even_slope": "24",
    "marks": 0
  },
  {
    "D": 23,
    "sp": [
      3,
      4,
      11,
      14
    ],
    "source": "path_base_results.json",
    "path": "1470707681609732343750000000",
    "mixed": "1470707681609732343750000000",
    "cycle_endpoint_states": 912,
    "min_even_slope": "30/7",
    "marks": 0
  },
  {
    "D": 27,
    "sp": [
      2,
      4,
      5,
      7,
      19
    ],
    "source": "path_base_results.json",
    "path": "1331883845655193566097827616891837440",
    "mixed": "1331883845655193566097827616891837440",
    "cycle_endpoint_states": 3056,
    "min_even_slope": "28",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7,
      23
    ],
    "source": "path_base_results.json",
    "path": "2590541663353054367692310596368083721600",
    "mixed": "2590541663353054367692310596368083721600",
    "cycle_endpoint_states": 3504,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      2,
      3,
      3,
      7,
      23
    ],
    "source": "path_base_results.json",
    "path": "1696187993862118931227108128574340532000",
    "mixed": "1696187993862118931227108128574340532000",
    "cycle_endpoint_states": 3434,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      4,
      7,
      23
    ],
    "source": "path_base_results.json",
    "path": "5176067928533162998748919516335582368575",
    "mixed": "5176067928533162998748919516335582368575",
    "cycle_endpoint_states": 3408,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 29,
    "sp": [
      3,
      4,
      14,
      17
    ],
    "source": "path_base_results.json",
    "path": "34845600359828246387910729684099955172280",
    "mixed": "34845600359828246387910729684099955172280",
    "cycle_endpoint_states": 1296,
    "min_even_slope": "30",
    "marks": 0
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      3,
      5,
      7
    ],
    "source": "path_marked_results.json",
    "path": "97349616",
    "mixed": "95713488",
    "cycle_endpoint_states": 164,
    "min_even_slope": "16/3",
    "marks": 1
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      3,
      3,
      5,
      7
    ],
    "source": "path_marked_results.json",
    "path": "202135661/3",
    "mixed": "202135661/3",
    "cycle_endpoint_states": 364,
    "min_even_slope": "16/3",
    "marks": 1
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      3,
      4,
      5,
      7
    ],
    "source": "path_marked_results.json",
    "path": "594516650/9",
    "mixed": "594516650/9",
    "cycle_endpoint_states": 712,
    "min_even_slope": "1",
    "marks": 1
  }
]
```

### `path_conditional.py` SHA-256 `31b3c35a3229c4065ecf191f0ad36b57f5820ae39da545d67d2e0ed4b8efb748`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None):
 h=list(sp)+[1]*(D-5-len(sp));V0=sorted(set(h));strong={1};d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=F(10**20);ct=0
 for m in range(1,len(special)+1):
  for q in set(itertools.permutations(special,m)):
   for bits in itertools.product((0,1),repeat=m):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,(1,0)) if b else (k,)));r=sum(bits)
    if len(seq)<2 or r>O:continue
    z=math.prod(S[i,k] for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<r<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:return {'reason':'even-cycle','cycle':seq,'slope':str(z),'strong':sorted(strong)}
    mc=min(mc,z)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}

if __name__=='__main__':
 for z in A:
  if not z['miss']:continue
  r=solve(z['D'],z['sp']);r.update(D=z['D'],sp=z['sp'],groups=z['groups']);out.append(r);print(r,flush=True)
 (p/'path_conditional_results.json').write_text(json.dumps(out,indent=2))

```

### `path_conditional_marked.py` SHA-256 `a74c7e82080c6e886d67bbb34266204c010116891f2230aad6396927c937fd04`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-seven-slack-isolated');from path_fast import solve
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'path_conditional_results.json').read_text());out=[]
for r in A:
 if r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));strong=set(r['strong'])
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts={}
 for i,L in J.items():
  Q=[('strict',F(D,i),{k:base(i,k) for k in V})]+[(str(j),F(D,de[i]),{k:F(-de[k],de[i]) for k in V}) for j,de in L];C={}
  for u,v in itertools.combinations(Q,2):
   if h.count(i)>1 and u[0]!='strict':continue
   theta={F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1)}
   for k in V:
    if u[2][k]!=v[2][k]:
     t=(1-v[2][k])/(u[2][k]-v[2][k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*u[1]+(1-t)*v[1];c={k:t*u[2][k]+(1-t)*v[2][k] for k in V}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):
     if a==Q[0][1] and c==Q[0][2]:continue
     C[(a,tuple(c.items()))]=(a,c,u[0],v[0],str(t))
  opts[i]=sorted(C.values(),key=lambda z:(z[0],min(q for k,q in z[1].items() if k!=i or h.count(i)>1)),reverse=True)
 # Try one mark, then small combinations; stop on rigorously passing witness.
 best=None;marks0=None;tested=0
 for m in range(1,len(opts)+1):
  if best and best.get('passed') or tested>=1200:break
  for I in itertools.combinations(opts,m):
   if best and best.get('passed') or tested>=1200:break
   for comb in itertools.product(*(opts[i] for i in I)):
    marks={i:(x[0],x[1]) for i,x in zip(I,comb)};z=solve(D,sp,marks);tested+=1
    if z.get('ratio',0)>(best or {}).get('ratio',0):best=z;marks0={i:x for i,x in zip(I,comb)}
    if z.get('passed') or tested>=1200:break
 if best:
  best.update(D=D,sp=sp,groups=r['groups'],tested=tested,marks={str(i):[str(x[0]),{str(k):str(v) for k,v in x[1].items()},x[2],x[3],x[4]] for i,x in marks0.items()})
 else:best={'D':D,'sp':sp,'groups':r['groups'],'tested':tested,'no_paid_mark':True,'class_options':{str(i):len(v) for i,v in opts.items()}}
 out.append(best);print(best,flush=True)
 (p/'path_conditional_marked_results.json').write_text(json.dumps(out,indent=2))

```

### `highpair_general.py` SHA-256 `372561a727b022e3ad7d22dfa13bf4b3fd79b27791a44337637d83a16e950853`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'path_conditional_results.json').read_text());M={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_conditional_marked_results.json').read_text())};out=[]
for r in A:
 D,sp=r['D'],r['sp'];key=(D,tuple(sp))
 if M[key].get('passed'):continue
 h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(v) for v in V);strong=set(r['strong']);O=h.count(1);d=D-7;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,1 if i in strong else i)
 bad=set();long=[];ct=0
 for n in range(1,len(sp)+1):
  for q in set(itertools.permutations(sp,n)):
   for bits in itertools.product((0,1),repeat=n):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)));o=sum(bits)
    if len(seq)<2 or o>O:continue
    z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<o<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:
     if len(seq)==2:bad.add(tuple(sorted(seq)))
     else:long.append((seq,str(z)))
 if long:out.append(dict(D=D,sp=sp,long_cycle=long[0],bad_pairs=sorted(bad)));continue
 if any(all(h.count(v)>=list(a+b).count(v) for v in a+b) for a,b in itertools.combinations_with_replacement(sorted(bad),2)):out.append(dict(D=D,sp=sp,disjoint_bad_pairs=sorted(bad)));continue
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 @functools.lru_cache(None)
 def dp(rem,last,b):
  if not any(rem):return c(last,None) if last is not None else F(1)
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,b)*(c(last,v) if last is not None else 1))
   if last is not None and b>1:z.append(c(last,None)*dp(q,v,b-1))
  return min(z)
 weak=[k for k in sp if k not in strong];cycopts={}
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   if n==2 and tuple(sorted(cyc)) in bad:continue
   use=tuple(cyc.count(v) for v in V);z=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);cycopts[use]=min(cycopts.get(use,z),z)
 @functools.lru_cache(None)
 def mix(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[dp(rem,None,b)]
  for use,z in cycopts.items():
   if all(x>=y for x,y in zip(rem,use)):
    q=tuple(x-y for x,y in zip(rem,use));v=mix(q,b-1)
    if v is not None:vals.append(z*v)
  return min(vals)
 no=mix(cnt,blocks);P=[]
 for i,k in sorted(bad):
  rem=list(cnt);rem[V.index(i)]-=1;rem[V.index(k)]-=1
  factor=max(2,math.ceil(F(2*D-k,i)))+max(2,math.ceil(F(2*D-i,k)))-1
  z=factor*mix(tuple(rem),blocks);P.append((i,k,factor,str(z)))
 v=min([no,*[F(q[-1]) for q in P]]);out.append(dict(D=D,sp=sp,blocks=blocks,checked_cycles=ct,bad_pairs=P,no_bad_pair=str(no),reference=ref,ratio=float(v/ref),passed=v>ref));print(out[-1],flush=True)
(p/'highpair_general_results.json').write_text(json.dumps(out,indent=2))

```

### `highpair_replay.py` SHA-256 `9946bd0faddb24618bc37f6675e91c7b21c547e9b8a7a808af51c32e6bcf9433`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-seven-slack-isolated');A=json.loads((p/'highpair_general_results.json').read_text());base={(x['D'],tuple(x['sp'])):x for x in json.loads((p/'path_conditional_results.json').read_text())};out=[]
for r in A:
 if not r.get('passed'):continue
 D,sp=r['D'],r['sp'];h=list(sp)+[1]*(D-5-len(sp));V=sorted(set(h));cnt=tuple(h.count(i) for i in V);n=len(V);strong=set(base[D,tuple(sp)]['strong']);blocks=r['blocks'];bad={tuple(sorted((i,k))) for i,k,_,__ in r['bad_pairs']}
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 C={(i,k):sl(V[i],V[k])+F(D,1 if V[i] in strong else V[i]) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};L=[F(D,math.gcd(D,v)) for v in V]
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(t)*split(tuple(x-y for x,y in zip(q,t)),b-1) for t in itertools.product(*(range(v+1) for v in q)))
 # Exact independent count-cycle DP, every even length/ordinary multiplicity.
 ct=0;minsl=None;seen_bad=set()
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   z=sub(q,last);a=[v*sl(V[i],V[last]) for i in range(n) if z[i] and (v:=cyc(z,i)) is not None];return min(a) if a else None
  for q in itertools.product(*(range(x+1) for x in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last]:continue
    v=cyc(q,last)
    if v is None:continue
    v*=sl(V[last],V[first]);ct+=1
    if v<1:assert sum(q)==2 and tuple(sorted((V[first],V[last]))) in bad;seen_bad.add(tuple(sorted((V[first],V[last]))))
    else:minsl=v if minsl is None else min(minsl,v)
 assert seen_bad==bad
 weak=[V.index(v) for v in sp if v not in strong];opts={}
 for m in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,m)):
   if m==2 and tuple(sorted(V[i] for i in q)) in bad:continue
   use=tuple(q.count(i) for i in range(n));v=math.prod(C[i,k] for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1);opts[use]=min(opts.get(use,v),v)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 no=mix(cnt,blocks);assert no==F(r['no_bad_pair']);B=[]
 for i,k,f,v in r['bad_pairs']:
  q=sub(sub(cnt,V.index(i)),V.index(k));x=f*mix(q,blocks);assert x==F(v);B.append(str(x))
 assert min(no,*map(F,B))>r['reference'];out.append(dict(D=D,sp=sp,no_bad=str(no),bad_bounds=B,even_cycle_endpoint_states=ct,min_nonbad_slope=str(minsl)))
print(json.dumps(out,indent=2))

```

### `highpair_general_results.json` SHA-256 `15ba1f6211cdbcb4415ac10017a997fb04cf4a37331b1b08670fcbd38e47462f`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "blocks": 2,
    "checked_cycles": 132,
    "bad_pairs": [
      [
        7,
        8,
        3,
        "1350"
      ]
    ],
    "no_bad_pair": "8775/7",
    "reference": 2400,
    "ratio": 0.5223214285714286,
    "passed": false
  },
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "blocks": 2,
    "checked_cycles": 10,
    "bad_pairs": [
      [
        9,
        10,
        3,
        "5256144"
      ]
    ],
    "no_bad_pair": "4088112",
    "reference": 1428840,
    "ratio": 2.86114050558495,
    "passed": true
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "blocks": 2,
    "checked_cycles": 10,
    "bad_pairs": [
      [
        9,
        12,
        3,
        "8437157316"
      ]
    ],
    "no_bad_pair": "7916345136",
    "reference": 2015264160,
    "ratio": 3.9281922901859176,
    "passed": true
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "blocks": 2,
    "checked_cycles": 10,
    "bad_pairs": [
      [
        10,
        11,
        3,
        "8437157316"
      ]
    ],
    "no_bad_pair": "430295023116/55",
    "reference": 2015264160,
    "ratio": 3.8821441030521595,
    "passed": true
  }
]
```

### `highpair_replay_log.json` SHA-256 `2e1525c916b0f7b47fc5a0383cdcd2234e426880a14891793bb6d1271d1c5ba1`

```json
[
  {
    "D": 12,
    "sp": [
      9,
      10
    ],
    "no_bad": "4088112",
    "bad_bounds": [
      "5256144"
    ],
    "even_cycle_endpoint_states": 34,
    "min_nonbad_slope": "11/5"
  },
  {
    "D": 14,
    "sp": [
      9,
      12
    ],
    "no_bad": "7916345136",
    "bad_bounds": [
      "8437157316"
    ],
    "even_cycle_endpoint_states": 48,
    "min_nonbad_slope": "13/6"
  },
  {
    "D": 14,
    "sp": [
      10,
      11
    ],
    "no_bad": "430295023116/55",
    "bad_bounds": [
      "8437157316"
    ],
    "even_cycle_endpoint_states": 48,
    "min_nonbad_slope": "39/11"
  }
]

```

### `graph_gate.py` SHA-256 `29cb545974ebc5f1ff8c520501dbd30bf4f315329099ebcf1c71ad43d1e4ce25`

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
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-5;seen=set()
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
 for D,sp in ((10,[2,2,7,8]),):
  out.append(run(D,sp));open('math-radio-seven-slack-isolated/graph_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `graph_replay_gate.py` SHA-256 `e0cb396285cee60baf9f5962f10b4fbfcb107091f00dd65cd24df83c3c6c6daf`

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
 d=D-7;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-5;seen=set()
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
 for D,sp in ((10,[2,2,7,8]),):
  out.append(run(D,sp));open('math-radio-seven-slack-isolated/graph_replay_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `graph_gate_results.json` SHA-256 `26810f933a8565d0cf97972a1ad6e0982fee391a7fedee1264af4a9baa998498`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 64,
      "continuous_gate_rejected": 42,
      "shape_rows_processed": 22
    },
    "found": []
  }
]
```

### `graph_replay_gate_results.json` SHA-256 `26810f933a8565d0cf97972a1ad6e0982fee391a7fedee1264af4a9baa998498`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 64,
      "continuous_gate_rejected": 42,
      "shape_rows_processed": 22
    },
    "found": []
  }
]
```

### Compact exact Hall certificates

[D,sp,certificates,miss], certificate [S mask,j,negative shift mask,allowed count].

```json
[10,[2,2,7,8],[],[[12,[7,8]]]]
[11,[2,2,3,3,5,7],[[48,3,0,6]],[]]
[11,[2,2,5,5,7],[[20,4,0,6],[24,4,0,6],[28,4,0,6]],[]]
[12,[9,10],[],[[3,[9,10]]]]
[13,[2,2,2,2,3,3,5,7],[],[]]
[13,[2,2,2,2,7,9],[[48,3,32,8]],[]]
[13,[2,2,2,3,4,5,7],[],[]]
[13,[2,2,3,3,3,5,7],[],[]]
[13,[2,2,3,5,5,7],[],[]]
[13,[2,2,3,7,9],[[24,3,16,8]],[]]
[13,[2,3,3,4,5,7],[],[]]
[13,[3,4,4,5,7],[],[]]
[14,[9,12],[],[[3,[9,12]]]]
[14,[10,11],[],[[3,[10,11]]]]
[15,[2,2,9,11],[[12,5,0,10]],[]]
[17,[2,2,2,2,3,7,11],[[96,4,0,12]],[]]
[17,[2,2,2,2,5,7,9],[],[]]
[17,[2,2,2,2,7,13],[[48,4,32,12]],[]]
[17,[2,2,2,3,8,11],[[48,3,0,12]],[]]
[17,[2,2,3,3,7,11],[[48,4,0,12]],[]]
[17,[2,2,3,5,7,9],[],[]]
[17,[2,2,3,7,13],[[24,4,16,12]],[]]
[17,[2,2,4,5,6,9],[],[]]
[17,[2,3,3,8,11],[[24,3,0,12]],[]]
[17,[2,3,4,7,11],[[24,4,0,12]],[]]
[17,[2,4,5,7,9],[],[]]
[17,[3,4,5,6,9],[],[]]
[17,[3,4,8,11],[[12,3,0,12]],[]]
[19,[2,2,2,2,2,2,3,5,13],[],[]]
[19,[2,2,2,2,3,3,5,13],[],[]]
[19,[2,2,2,2,3,4,7,10],[],[]]
[19,[2,2,2,3,4,5,13],[],[]]
[19,[2,2,3,3,3,5,13],[],[]]
[19,[2,2,3,3,4,7,10],[],[]]
[19,[2,2,3,5,5,13],[],[]]
[19,[2,2,5,9,11],[[24,3,0,14]],[]]
[19,[2,2,9,15],[[12,5,0,14]],[]]
[19,[2,2,11,13],[[12,3,8,14]],[]]
[19,[2,3,3,4,5,13],[],[]]
[19,[2,3,4,4,7,10],[],[]]
[19,[2,3,10,13],[[12,3,8,14]],[]]
[19,[2,4,5,7,11],[],[]]
[19,[2,4,6,7,10],[],[]]
[19,[3,3,3,4,7,10],[],[]]
[19,[3,4,4,5,13],[],[]]
[19,[3,4,5,7,10],[],[]]
[19,[3,7,8,10],[],[]]
[20,[3,11,14],[[6,3,4,15]],[]]
[23,[2,2,2,2,3,7,17],[[96,5,0,18]],[]]
[23,[2,2,3,3,7,17],[[48,5,0,18]],[]]
[23,[2,2,5,11,13],[[24,3,0,18]],[]]
[23,[2,2,9,19],[[12,6,0,18]],[]]
[23,[2,3,4,7,17],[[24,5,0,18]],[]]
[23,[2,4,11,15],[[12,3,0,18]],[]]
[23,[3,4,11,14],[[12,3,0,18]],[]]
[27,[2,4,5,7,19],[],[]]
[29,[2,2,2,2,3,7,23],[[96,5,0,24]],[]]
[29,[2,2,3,3,7,23],[[48,5,0,24]],[]]
[29,[2,3,4,7,23],[[24,5,0,24]],[]]
[29,[3,4,14,17],[[12,3,0,24]],[]]
```

## Next falsifiable question

Can the same support-aware Hall matching plus exact weighted path/high-pair/graph gates close all338 remaining tiny, inverse and parametric residual lists? Required: independently replay every unresolved Hall mask and every weighted case, including genuine relaxed-bound failures. Next executable action: finish pair support replay and graph checks currently running, then combine disjoint residual inventories.
