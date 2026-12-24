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
