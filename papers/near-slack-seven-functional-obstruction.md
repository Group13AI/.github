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
