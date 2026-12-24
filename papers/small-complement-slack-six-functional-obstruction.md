# Small-complement slack-six broad weighted obstruction

**Reproduction note:** Run embedded verifiers with assertions enabled (not `python -O`). The independent replay scope is the one described in the manuscript; no universal support or peer-review claim.

**Group 13 mathematical research grid.** Scope D=d+6,s=D−4, top H=2D, complementary units a,B=D−a with a≤max extra and one of eleven extras lists from classification; D≥15 except 33 finite inverse failures. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation columns supported on at most two rows. All such weighted functional graphs exceed earlier sparse reference in declared scope. Smaller D and finite inverse failures separate. No arbitrary support/private target claim.

## Inverse class and weak compensated cycles

Treat a as O if a=1, otherwise as weak alongside extras. All weak roles≤7, so D≥15 strict witness sets disjoint. Only B can share strict witness with weak h>a. Signed inverse B numerator λ_B=−1 and g_k=k a^−1 modD; check g_k≤D−k, a g_k≥k, max((D−k)/g_k)≤D−a. Then shared positivity and negative alternate B row W≥D+ΣgW_k gives x≤aW/D+(D−a)(W−D)/D<W, alternative strict B exclusive of weak/O. For D≥100 inverse conditions automatic since D≥(a+1)k (≤56), g=1 iff k=a, else≥2. B/O strong; weak h strict `[D+Σ(D−k)W]/h`; leaf D/gcd(D,h). At most one subunit slope in cycle (weak h receives B, slope a/h). Next parent pays h/a for D≥57 from D≥h(1+k/a) (≤56), B by g_h≥h/a, O trivial. At D15…56 finite exact immediate or third-factor compensation tested, no failures. Cut attached/strong cycles and branches, pure weak-only cycles unit lower monotone. Rank budget≤2 for D≥100 since lcm extras≤15, a/B units; finite general `2+min_p #{h_i:p^v_p(D)|h_i}` permits safe extra path budget when needed (only D15 with extras3+5 can require3, ≤3 weak roles ⇒ at most one pure weak cycle).

## Exact universal corner arithmetic

s0=1/D,H(B)=1−a s0,H(O)=s0,H(h)=h s0. B→k=1+(u_k+k s0)/a, u_k=−k(D mod a)^−1 mod a, trivial a1; weak (2−H(k))/h, O 2−H(k). Relax weak leaves1/h, except copies of unit a exactly1. Positive affine factors ⇒ endpoints0,1/100. Ordinary-run scaled `2^(4−K−R) M` across all 46 combinations and all unit residue branches. Pure weak cycles decreasing unary factors at s0=1/100 less s0^length even sign times single-path remainder.
Exact path minimum 1358443412364538009201418199/204800000000000000000000000000≈0.0066330245; pure 2102637933/160000000000≈0.0131414871. All K+R≥4 for large D (including a1, one extra K2 has ordinary-run count possibly1, requiring Q/D positive exponent correction at most199/200; use this conservative factor). Ratio to parameter1 earlier reference at least `1358443412364538009201418199/204800000000000000000000000000*(199/200)*[1+12/(2D−13)]^(D−8)`. At D100 degree-eight binomial lower >1.808599, monotone. All D≥100 closed.

## Finite checks

Primary exact count-state DP through D100 covers 2,659 admissible profiles. All strict; min ratio 1.4339179595. Independent complementary multiset partition path DP reproduces the exact closest profile in each of 46 combinations (not an independent replay of every finite profile). Thirty-three inverse-inadmissible profiles skipped by this theorem:
- D15, a2, extras (7,)
- D17, a2, extras (7,)
- D19, a2, extras (7,)
- D16, a3, extras (7,)
- D19, a3, extras (7,)
- D22, a3, extras (7,)
- D25, a3, extras (7,)
- D15, a4, extras (7,)
- D19, a4, extras (7,)
- D23, a4, extras (7,)
- D27, a4, extras (7,)
- D31, a4, extras (7,)
- D16, a5, extras (7,)
- D17, a5, extras (7,)
- D22, a5, extras (7,)
- D27, a5, extras (7,)
- D32, a5, extras (7,)
- D37, a5, extras (7,)
- D19, a6, extras (7,)
- D25, a6, extras (7,)
- D31, a6, extras (7,)
- D37, a6, extras (7,)
- D43, a6, extras (7,)
- D16, a5, extras (2, 6)
- D21, a5, extras (2, 6)
- D26, a5, extras (2, 6)
- D31, a5, extras (2, 6)
- D17, a3, extras (3, 5)
- D17, a4, extras (3, 5)
- D21, a4, extras (3, 5)
- D17, a3, extras (2, 2, 5)
- D17, a4, extras (2, 2, 5)
- D21, a4, extras (2, 2, 5)

No claimed exclusion for these 33 by this method, nor D<15.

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

### `math-radio-six-slack-small/probe.py`

```python
import sys,math,itertools,functools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs as _motifs
motifs=functools.lru_cache(None)(_motifs)
for ext in ((7,), (2, 6), (3, 5), (2, 2, 5), (4, 4), (2, 3, 4), (2, 2, 2, 4), (3, 3, 3), (2, 2, 3, 3), (2, 2, 2, 2, 3), (2, 2, 2, 2, 2, 2)):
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

### `math-radio-six-slack-small/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];resid=[]
for ext in ((7,), (2, 6), (3, 5), (2, 2, 5), (4, 4), (2, 3, 4), (2, 2, 2, 4), (3, 3, 3), (2, 2, 3, 3), (2, 2, 2, 2, 3), (2, 2, 2, 2, 2, 2)):
 for a in range(1,max(ext)+1):
  rows=[];w=ext if a==1 else ext+(a,)
  for D in range(max(15,2*a+1),101):
   if math.gcd(a,D)!=1:continue
   B=D-a;d=D-6;h=[B,*w]+[1]*(D-5-len(w));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
   assert all(i+j<=D for i,j in itertools.combinations(w,2))
   g={k:(k*pow(a,-1,D))%D for k in vals if k!=B};assert all(a*v>=k for k,v in g.items());R=max(F(D-k,v) for k,v in g.items());assert R<=D-a
   if any(v>D-k for k,v in g.items()):resid.append((ext,a,D,'inverse',g));continue
   def sl(i,k):return F(D-k) if i==1 else F(g[k]) if i==B else F(D-k,i)
   # Every simple even cycle slope product >=1; only weak edge below1 receives B, so test cycles using B plus weak roles and up to two ordinary nodes.
   # Any cycle with three or more ordinary rows can compress an O-O edge of slope D-1>=1, or has only compensated pairs.
   # At D>=31 immediate next-parent compensation by analytical bound; smaller verify directly all cycles (n<=D-2, but roles duplicates).
   if D<57:
    # If every parent receiving weak h has sufficient slope, no need longer check; otherwise enumerate special sequence and O runs, all cycles with sole B.
    bad=False
    for k in w:
     q=sl(k,B)
     if q>=1:continue
     if all(sl(i,k)*q>=1 for i in vals if i!=k or h.count(k)>1):continue
     # For each possible parent p after k if insufficient, require grandparent compensation (all remaining slopes>=1).
     for p in vals:
      if p==k and h.count(k)<2:continue
      if sl(p,k)*q>=1:continue
      if p==B:bad=True;continue
      # at least three-cycle B,k,p; if closes with B, third factor test too.
      for z in vals:
       if z==k and h.count(k)<(3 if p==k else 2):continue
       if z==p and h.count(p)<(3 if p==k else 2):continue
       if q*sl(p,k)*sl(z,p)<1:bad=True
    if bad:resid.append((ext,a,D,'compensation',g));continue
   ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
   def c(i,k):
    if k is None:return F(D,math.gcd(i,D))
    return sl(i,k)+F(D,i if i in w else 1)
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
   primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
   def pe(p):
    q=p
    while D%(q*p)==0:q*=p
    return q
   blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
   z=dp(cnt,None,0,blocks);pure=[]
   for n in range(2,len(w)+1):
    for cyc in set(itertools.permutations(w,n)):
     rem=list(cnt)
     for i in cyc:rem[vals.index(i)]-=1
     C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append(C*dp(tuple(rem),None,0,blocks-1))
   v=min(z,*pure) if pure else z
   rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
  bad=[r for r in rows if r[0]<=1];out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows),'bad':bad});print(out[-1],flush=True)
print('residual',resid);print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-small/closest_replay.py`

```python
import math,itertools,functools,json,ast
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-small');s=(p/'finite_log.txt').read_text();A=json.loads(s[s.index('[\n'):]);res=ast.literal_eval(next(q[9:] for q in s.splitlines() if q.startswith('residual ')));skip={(D,a,tuple(e)) for e,a,D,*k in res};out=[]
for r in A:
 a=r['a'];ext=tuple(r['ext']);rows=[]
 for D in [r['min'][1]]:
  B=D-a;d=D-6;w=ext if a==1 else (*ext,a);O=D-5-len(w)
  if math.gcd(a,D)!=1 or 2*a>=D or max(ext)>=D or O<0 or (D,a,ext) in skip:continue
  h=[B,*w]+[1]*O;V=sorted(set(h));cnt=tuple(h.count(v) for v in V);n=len(V)
  g={k:k*pow(a,-1,D)%D for k in V if k!=B};assert all(v<=D-k and a*v>=k and F(D-k,v)<=B for k,v in g.items());assert B not in w and all(x+y<=D for x,y in itertools.combinations(w,2))
  def sl(i,k):return F(D-k,i) if i in w else F(D-k) if i==1 else F(g[k])
  C={(i,k):sl(V[i],V[k])+F(D,V[i] if V[i] in w else 1) for i in range(n) for k in range(n) if not(i==k and cnt[i]==1)};L=[F(D,math.gcd(D,v)) for v in V]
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
  for m in range(2,len(w)+1):
   for cyc in set(itertools.permutations(w,m)):
    I=[V.index(v) for v in cyc];q=tuple(cnt[i]-I.count(i) for i in range(n));pure.append((math.prod(C[i,k] for i,k in zip(I,I[1:]+I[:1]))+(-1)**(m-1))*split(q,blocks-1))
  v=min(z,*pure) if pure else z;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);assert v>ref;rows.append((v/F(ref),D,v,ref))
 q=min(rows);assert q[1]==r['min'][1] and q[2]==F(r['min'][2]);out.append(dict(a=a,ext=ext,count=len(rows),minimum_D=q[1],minimum=str(q[2]),reference=q[3],ratio=str(q[0])))
 print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-small/probe_log.txt`

```text
(7,) 1 (Fraction(391789807, 2800000000), 1, Fraction(1, 100), 4, (('O',), ('O', '7', 'O', 'B', 'O'))) 0.13992493107142856 pure None None
(7,) 2 (Fraction(39369056943, 560000000000), 1, Fraction(1, 100), 4, (('O', '7', 'O'), ('O', 'B', '2', 'O'))) 0.07030188739821429 pure (Fraction(573, 2800), 1, ('2', '7'), 'B') 0.20464285714285715
(7,) 3 (Fraction(79510056179, 1680000000000), 1, Fraction(1, 100), 4, (('O', '7', 'O'), ('O', 'B', '3', 'O'))) 0.0473274143922619 pure (Fraction(38, 315), 2, ('7', '3'), 'B') 0.12063492063492064
(7,) 4 (Fraction(1, 28), 1, Fraction(0, 1), 4, (('O', '7', 'O', 'B', '4', 'O'), ('O',))) 0.03571428571428571 pure (Fraction(27, 320), 3, ('4', '7'), 'B') 0.084375
(7,) 5 (Fraction(1, 35), 1, Fraction(0, 1), 3, (('O',), ('O', '7', 'B', '5', 'O'))) 0.02857142857142857 pure (Fraction(282, 4375), 4, ('7', '5'), 'B') 0.06445714285714285
(7,) 6 (Fraction(1, 42), 1, Fraction(0, 1), 3, (('O', 'B', '6', 'O', '7'), ('O',))) 0.023809523809523808 pure (Fraction(187, 3600), 5, ('7', '6'), 'B') 0.051944444444444446
(7,) 7 (Fraction(1, 49), 1, Fraction(0, 1), 3, (('O', 'B', '7', '7', 'O'), ('O',))) 0.02040816326530612 pure (Fraction(372, 8575), 6, ('7', '7'), 'B') 0.04338192419825073
(2, 6) 1 (Fraction(1293107333001, 16000000000000), 1, Fraction(1, 100), 5, (('O', '2', 'O'), ('O', 'B', 'O', '6', 'O'))) 0.0808192083125625 pure (Fraction(4, 25), 1, ('6', '2'), 'B') 0.16
(2, 6) 2 (Fraction(129938082402249, 3200000000000000), 1, Fraction(1, 100), 5, (('O', '2', 'O', 'B', '2', 'O', '6', 'O'), ('O',))) 0.04060565075070281 pure (Fraction(2, 25), 1, ('6', '2'), 'B2') 0.08
(2, 6) 3 (Fraction(87474656780599, 3200000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '2', 'O', '6', 'O', 'B', '3', 'O'))) 0.02733583024393719 pure (Fraction(4, 75), 1, ('6', '2'), 'B3') 0.05333333333333334
(2, 6) 4 (Fraction(33121471984887, 1600000000000000), 1, Fraction(1, 100), 5, (('O', '6', 'O'), ('O', '2', 'O', 'B', '4', 'O'))) 0.020700919990554376 pure (Fraction(1, 25), 1, ('2', '6'), 'B4') 0.04
(2, 6) 5 (Fraction(1, 60), 1, Fraction(0, 1), 2, (('2', 'B', '5', '6', 'O'), ('O',))) 0.016666666666666666 pure (Fraction(4, 125), 1, ('6', '2'), 'B5') 0.032
(2, 6) 6 (Fraction(1, 72), 1, Fraction(0, 1), 2, (('O',), ('6', 'B', '6', 'O', '2'))) 0.013888888888888888 pure (Fraction(2, 75), 1, ('6', '2'), 'B6') 0.02666666666666667
(3, 5) 1 (Fraction(1034566660361, 16000000000000), 1, Fraction(1, 100), 5, (('O', '3', 'O', 'B', 'O'), ('O', '5', 'O'))) 0.0646604162725625 pure (Fraction(16, 125), 1, ('5', '3'), 'B') 0.128
(3, 5) 2 (Fraction(103958584514889, 3200000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '3', 'O', 'B', '2', 'O', '5', 'O'))) 0.03248705766090281 pure (Fraction(8, 125), 1, ('5', '3'), 'B2') 0.064
(3, 5) 3 (Fraction(209955572647717, 9600000000000000), 1, Fraction(1, 100), 5, (('O', '5', 'O'), ('O', 'B', '3', 'O', '3', 'O'))) 0.021870372150803855 pure (Fraction(16, 375), 1, ('5', '3'), 'B3') 0.042666666666666665
(3, 5) 4 (Fraction(26499247033207, 1600000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', 'B', '4', 'O', '5', 'O', '3', 'O'))) 0.016562029395754376 pure (Fraction(4, 125), 1, ('5', '3'), 'B4') 0.032
(3, 5) 5 (Fraction(1, 75), 1, Fraction(0, 1), 3, (('O', 'B', '5', '5', 'O', '3'), ('O',))) 0.013333333333333334 pure (Fraction(16, 625), 1, ('5', '3'), 'B5') 0.0256
(2, 2, 5) 1 (Fraction(30728189540123361, 640000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '5', 'O', 'B', 'O', '2', 'O', '2', 'O'))) 0.04801279615644275 pure (Fraction(382239, 4000000), 1, ('2', '2', '5'), 'B') 0.09555975
(2, 2, 5) 2 (Fraction(3087726689531801889, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '2', 'O', 'B', '2', 'O', '2', 'O', '5', 'O'))) 0.024122864761967202 pure (Fraction(382239, 8000000), 1, ('2', '2', '5'), 'B2') 0.047779875
(2, 2, 5) 3 (Fraction(2078665679880886239, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '2', 'O', 'B', '3', 'O', '5', 'O', '2', 'O'))) 0.016239575624069424 pure (Fraction(127413, 4000000), 1, ('2', '5', '2'), 'B3') 0.03185325
(2, 2, 5) 4 (Fraction(787067587527714207, 64000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '5', 'O', '2', 'O', '2', 'O', 'B', '4', 'O'))) 0.012297931055120535 pure (Fraction(382239, 16000000), 1, ('2', '5', '2'), 'B4') 0.0238899375
(2, 2, 5) 5 (Fraction(1271416872160153719, 128000000000000000000), 1, Fraction(1, 100), 6, (('O', 'B', '5', 'O', '2', 'O', '2', 'O', '5', 'O'), ('O',))) 0.009932944313751201 pure (Fraction(382239, 20000000), 1, ('2', '5', '2'), 'B5') 0.01911195
(4, 4) 1 (Fraction(969931492201, 16000000000000), 1, Fraction(1, 100), 5, (('O', '4', 'O'), ('O', '4', 'O', 'B', 'O'))) 0.0606207182625625 pure (Fraction(3, 25), 1, ('4', '4'), 'B') 0.12
(4, 4) 2 (Fraction(97463710043049, 3200000000000000), 1, Fraction(1, 100), 5, (('O', '4', 'O', 'B', '2', 'O', '4', 'O'), ('O',))) 0.030457409388452813 pure (Fraction(3, 50), 1, ('4', '4'), 'B2') 0.06
(4, 4) 3 (Fraction(196838473224197, 9600000000000000), 1, Fraction(1, 100), 5, (('O',), ('O', '4', 'O', '4', 'O', 'B', '3', 'O'))) 0.02050400762752052 pure (Fraction(1, 25), 1, ('4', '4'), 'B3') 0.04
(4, 4) 4 (Fraction(24843690795287, 1600000000000000), 1, Fraction(1, 100), 5, (('O', '4', 'O', '4', 'O', 'B', '4', 'O'), ('O',))) 0.015527306747054374 pure (Fraction(3, 100), 1, ('4', '4'), 'B4') 0.03
(2, 3, 4) 1 (Fraction(25608151051611051, 640000000000000000), 1, Fraction(1, 100), 6, (('O', '2', 'O', '4', 'O', 'B', 'O'), ('O', '3', 'O'))) 0.040012736018142266 pure (Fraction(318549, 4000000), 1, ('3', '2', '4'), 'B') 0.07963725
(2, 3, 4) 2 (Fraction(2573238861611886699, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '3', 'O', '4', 'O', '2', 'O', 'B', '2', 'O'))) 0.020103428606342864 pure (Fraction(318549, 8000000), 1, ('3', '2', '4'), 'B2') 0.039818625
(2, 3, 4) 3 (Fraction(1732311129058982549, 128000000000000000000), 1, Fraction(1, 100), 6, (('O',), ('O', '4', 'O', 'B', '3', 'O', '2', 'O', '3', 'O'))) 0.013533680695773301 pure (Fraction(106183, 4000000), 1, ('3', '2', '4'), 'B3') 0.02654575
(2, 3, 4) 4 (Fraction(655923631391265237, 64000000000000000000), 1, Fraction(1, 100), 6, (('O', '3', 'O', 'B', '4', 'O'), ('O', '4', 'O', '2', 'O'))) 0.010248806740488519 pure (Fraction(318549, 16000000), 1, ('3', '2', '4'), 'B4') 0.0199093125
(2, 2, 2, 4) 1 (Fraction(760600693445347344051, 25600000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '4', 'O', '2', 'O', '2', 'O', '2', 'O', 'B', 'O'))) 0.02971096458770888 pure (Fraction(950893, 16000000), 1, ('2', '4', '2', '2'), 'B') 0.0594308125
(2, 2, 2, 4) 2 (Fraction(76429073641354754403699, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', '2', 'O', '2', 'O', '4', 'O', '2', 'O', 'B', '2', 'O'))) 0.014927553445577101 pure (Fraction(950893, 32000000), 1, ('2', '2', '4', '2'), 'B2') 0.02971540625
(2, 2, 2, 4) 3 (Fraction(51452252189931632049549, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O',), ('O', 'B', '3', 'O', '4', 'O', '2', 'O', '2', 'O', '2', 'O'))) 0.010049268005846022 pure (Fraction(950893, 48000000), 1, ('2', '2', '2', '4'), 'B3') 0.019810270833333334
(2, 2, 2, 4) 4 (Fraction(19481920732110035436237, 2560000000000000000000000), 1, Fraction(1, 100), 7, (('O', '2', 'O', '2', 'O', '4', 'O'), ('O', '2', 'O', 'B', '4', 'O'))) 0.007610125285980483 pure (Fraction(950893, 64000000), 1, ('2', '2', '4', '2'), 'B4') 0.014857703125
(3, 3, 3) 1 (Fraction(614611462066773827, 17280000000000000000), 1, Fraction(1, 100), 6, (('O', '3', 'O', 'B', 'O', '3', 'O', '3', 'O'), ('O',))) 0.03556779294367904 pure (Fraction(7645373, 108000000), 1, ('3', '3', '3'), 'B') 0.07079049074074074
(3, 3, 3) 2 (Fraction(20586441348236592641, 1152000000000000000000), 1, Fraction(1, 100), 6, (('O', 'B', '2', 'O', '3', 'O', '3', 'O'), ('O', '3', 'O'))) 0.017870174781455375 pure (Fraction(7645373, 216000000), 1, ('3', '3', '3'), 'B2') 0.03539524537037037
(3, 3, 3) 3 (Fraction(124729615227551120119, 10368000000000000000000), 1, Fraction(1, 100), 6, (('O', '3', 'O', 'B', '3', 'O', '3', 'O', '3', 'O'), ('O',))) 0.012030248382286952 pure (Fraction(7645373, 324000000), 1, ('3', '3', '3'), 'B3') 0.02359683024691358
(2, 2, 3, 3) 1 (Fraction(676106926679962552401, 25600000000000000000000), 1, Fraction(1, 100), 7, (('O', '3', 'O', '2', 'O', 'B', 'O', '2', 'O'), ('O', '3', 'O'))) 0.02641042682343604 pure (Fraction(42263, 800000), 1, ('2', '3', '2', '3'), 'B') 0.05282875
(2, 2, 3, 3) 2 (Fraction(67938704939355841032849, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O', '2', 'O', '3', 'O'), ('O', '3', 'O', 'B', '2', 'O', '2', 'O'))) 0.013269278308467938 pure (Fraction(42263, 1600000), 1, ('2', '3', '2', '3'), 'B2') 0.026414375
(2, 2, 3, 3) 3 (Fraction(45736513782703605401199, 5120000000000000000000000), 1, Fraction(1, 100), 7, (('O', 'B', '3', 'O', '3', 'O'), ('O', '2', 'O', '2', 'O', '3', 'O'))) 0.008932912848184298 pure (Fraction(42263, 2400000), 1, ('2', '3', '2', '3'), 'B3') 0.017609583333333335
(2, 2, 2, 2, 3) 1 (Fraction(20081395030807192115335401, 1024000000000000000000000000), 1, Fraction(1, 100), 8, (('O', '2', 'O'), ('O', '2', 'O', '3', 'O', '2', 'O', '2', 'O', 'B', 'O'))) 0.01961073733477265 pure (Fraction(6307913799, 160000000000), 1, ('2', '2', '2', '3', '2'), 'B') 0.03942446124375
(2, 2, 2, 2, 3) 2 (Fraction(2017881962056061314638999849, 204800000000000000000000000000), 1, Fraction(1, 100), 8, (('O', '2', 'O', '2', 'O'), ('O', '2', 'O', 'B', '2', 'O', '3', 'O', '2', 'O'))) 0.009852939267851862 pure (Fraction(6307913799, 320000000000), 1, ('2', '2', '2', '3', '2'), 'B2') 0.019712230621875
(2, 2, 2, 2, 3) 3 (Fraction(1358443412364538009201418199, 204800000000000000000000000000), 1, Fraction(1, 100), 8, (('O', '2', 'O', '3', 'O'), ('O', '2', 'O', '2', 'O', 'B', '3', 'O', '2', 'O'))) 0.006633024474436221 pure (Fraction(2102637933, 160000000000), 1, ('2', '2', '2', '3', '2'), 'B3') 0.01314148708125
(2, 2, 2, 2, 2, 2) 1 (Fraction(596447707411542893825757118401, 40960000000000000000000000000000), 1, Fraction(1, 100), 9, (('O', '2', 'O'), ('O', '2', 'O', '2', 'O', '2', 'O', '2', 'O', '2', 'O', 'B', 'O'))) 0.014561711606727121 pure (Fraction(75299468651089387061049, 2560000000000000000000000), 1, ('2', '2'), 'B2222') 0.029413854941831793
(2, 2, 2, 2, 2, 2) 2 (Fraction(59934136460591572568689197966849, 8192000000000000000000000000000000), 1, Fraction(1, 100), 9, (('O', 'B', '2', 'O', '2', 'O', '2', 'O'), ('O', '2', 'O', '2', 'O', '2', 'O', '2', 'O'))) 0.007316178767162057 pure (Fraction(4707400747, 320000000000), 1, ('2', '2', '2', '2', '2', '2'), 'B2') 0.014710627334375

```

### `math-radio-six-slack-small/finite_log.txt`

```text
{'a': 1, 'ext': (7,), 'profiles': 86, 'min': (24.158887563441354, 15, '788021935660800/7', 4659757695450, 24.158887563441354, None), 'bad': []}
{'a': 2, 'ext': (7,), 'profiles': 40, 'min': (18.873710194661204, 21, '12587381516413782398077065', 666926713750980923523360, 18.873710194661204, 51.767890819642155), 'bad': []}
{'a': 3, 'ext': (7,), 'profiles': 53, 'min': (10.55808103532442, 20, '96385664211102632480400', 9129089262397479870600, 10.55808103532442, 24.681228394264878), 'bad': []}
{'a': 4, 'ext': (7,), 'profiles': 38, 'min': (8.392016885289141, 17, '296303574099632121/2', 17653895252465472, 8.392016885289141, 23.829183748351884), 'bad': []}
{'a': 5, 'ext': (7,), 'profiles': 62, 'min': (6.1143456184284615, 18, '9246317451426562500', 1512233365343043096, 6.1143456184284615, 15.446767878135061), 'bad': []}
{'a': 6, 'ext': (7,), 'profiles': 23, 'min': (5.776771817782275, 17, '101982524568522840', 17653895252465472, 5.776771817782275, 10.590748332600837), 'bad': []}
{'a': 7, 'ext': (7,), 'profiles': 74, 'min': (4.7454957713902655, 15, '1083530161533600/49', 4659757695450, 4.7454957713902655, 11.554250573819777), 'bad': []}
{'a': 1, 'ext': (2, 6), 'profiles': 86, 'min': (14.198326723941545, 15, '66160762214400', 4659757695450, 14.198326723941545, 26.959918005579482), 'bad': []}
{'a': 2, 'ext': (2, 6), 'profiles': 43, 'min': (7.542861072093945, 15, '35147904926400', 4659757695450, 7.542861072093945, 14.3224564404641), 'bad': []}
{'a': 3, 'ext': (2, 6), 'profiles': 57, 'min': (5.980399182853953, 16, '4770083784344320/3', 265873210048160, 5.980399182853953, 11.408761518059848), 'bad': []}
{'a': 4, 'ext': (2, 6), 'profiles': 43, 'min': (4.2151282461701465, 15, '19641476282400', 4659757695450, 4.2151282461701465, 8.003725657906408), 'bad': []}
{'a': 5, 'ext': (2, 6), 'profiles': 64, 'min': (3.584271569423581, 18, '5420255057732812500', 1512233365343043096, 3.584271569423581, 6.8874238000688415), 'bad': []}
{'a': 6, 'ext': (2, 6), 'profiles': 28, 'min': (3.3886936813627413, 17, '59823643293469440', 17653895252465472, 3.3886936813627413, 6.275999011911607), 'bad': []}
{'a': 1, 'ext': (3, 5), 'profiles': 86, 'min': (5.9013981149387575, 15, '27499085280000', 4659757695450, 5.9013981149387575, 11.155828140239786), 'bad': []}
{'a': 2, 'ext': (3, 5), 'profiles': 43, 'min': (3.135117748561215, 15, '14608889055000', 4659757695450, 3.135117748561215, 5.926533699502386), 'bad': []}
{'a': 3, 'ext': (3, 5), 'profiles': 56, 'min': (4.802720574538097, 16, '6384573680583936/5', 265873210048160, 4.802720574538097, 9.127009214447877), 'bad': []}
{'a': 4, 'ext': (3, 5), 'profiles': 41, 'min': (1.7519775653724436, 15, '8163790942500', 4659757695450, 1.7519775653724436, 3.3118864791336864), 'bad': []}
{'a': 5, 'ext': (3, 5), 'profiles': 68, 'min': (2.8758508357022143, 18, '4348957587498562500', 1512233365343043096, 2.8758508357022143, 5.509939040055073), 'bad': []}
{'a': 1, 'ext': (2, 2, 5), 'profiles': 86, 'min': (8.567955781688863, 15, '39924597888000', 4659757695450, 8.567955781688863, 16.328075732532778), 'bad': []}
{'a': 2, 'ext': (2, 2, 5), 'profiles': 43, 'min': (4.551726509022209, 15, '21209942628000', 4659757695450, 4.551726509022209, 8.674290232908037), 'bad': []}
{'a': 3, 'ext': (2, 2, 5), 'profiles': 56, 'min': (3.606047149959083, 16, '958751331344640', 265873210048160, 3.606047149959083, 6.900460595600714), 'bad': []}
{'a': 4, 'ext': (2, 2, 5), 'profiles': 41, 'min': (2.5436118726888814, 15, '11852614998000', 4659757695450, 2.5436118726888814, 4.847397483095668), 'bad': []}
{'a': 5, 'ext': (2, 2, 5), 'profiles': 68, 'min': (2.15875556238426, 18, '3264542189057362500', 1512233365343043096, 2.15875556238426, 4.157755020531354), 'bad': []}
{'a': 1, 'ext': (4, 4), 'profiles': 86, 'min': (10.712130430116611, 15, '49915932206400', 4659757695450, 10.712130430116611, 20.21993850418461), 'bad': []}
{'a': 2, 'ext': (4, 4), 'profiles': 43, 'min': (5.69081929099945, 15, '26517838984650', 4659757695450, 5.69081929099945, 10.741842330348074), 'bad': []}
{'a': 3, 'ext': (4, 4), 'profiles': 57, 'min': (4.508300922459133, 16, '3595909314351872/3', 265873210048160, 4.508300922459133, 8.556571138544886), 'bad': []}
{'a': 4, 'ext': (4, 4), 'profiles': 43, 'min': (3.180163721440869, 15, '14818792373775', 4659757695450, 3.180163721440869, 6.002794243429806), 'bad': []}
{'a': 1, 'ext': (2, 3, 4), 'profiles': 86, 'min': (7.160363046125693, 15, '33365556806400', 4659757695450, 7.160363046125693, 13.606729777110647), 'bad': []}
{'a': 2, 'ext': (2, 3, 4), 'profiles': 43, 'min': (3.8039428682542744, 15, '17725452053400', 4659757695450, 3.8039428682542744, 7.228575194090031), 'bad': []}
{'a': 3, 'ext': (2, 3, 4), 'profiles': 57, 'min': (3.0124591417353654, 16, '2402796546456320/3', 265873210048160, 3.0124591417353654, 5.750383829667262), 'bad': []}
{'a': 4, 'ext': (2, 3, 4), 'profiles': 43, 'min': (2.125732779318565, 15, '9905399676900', 4659757695450, 2.125732779318565, 4.039497902579723), 'bad': []}
{'a': 1, 'ext': (2, 2, 2, 4), 'profiles': 86, 'min': (5.377130869887494, 15, '25056126950400', 4659757695450, 5.377130869887494, 10.281546938026636), 'bad': []}
{'a': 2, 'ext': (2, 2, 2, 4), 'profiles': 43, 'min': (2.8566007746277307, 15, '13311067442400', 4659757695450, 2.8566007746277307, 5.46207181082665), 'bad': []}
{'a': 3, 'ext': (2, 2, 2, 4), 'profiles': 57, 'min': (2.2618575313363425, 16, '601367322528000', 265873210048160, 2.2618575313363425, 4.340612310135933), 'bad': []}
{'a': 4, 'ext': (2, 2, 2, 4), 'profiles': 43, 'min': (1.5963357269978495, 15, '7438537688400', 4659757695450, 1.5963357269978495, 3.0523342472266575), 'bad': []}
{'a': 1, 'ext': (3, 3, 3), 'profiles': 86, 'min': (6.373509964133858, 15, '29699012102400', 4659757695450, 6.373509964133858, 12.169994334807038), 'bad': []}
{'a': 2, 'ext': (3, 3, 3), 'profiles': 43, 'min': (3.3859271684461123, 15, '15777600179400', 4659757695450, 3.3859271684461123, 6.465309490366239), 'bad': []}
{'a': 3, 'ext': (3, 3, 3), 'profiles': 57, 'min': (2.680929246771897, 16, '57735768444850432/81', 265873210048160, 2.680929246771897, 5.1387133719337665), 'bad': []}
{'a': 1, 'ext': (2, 2, 3, 3), 'profiles': 86, 'min': (4.786237367702054, 15, '22302706406400', 4659757695450, 4.786237367702054, 9.139152833801454), 'bad': []}
{'a': 2, 'ext': (2, 2, 3, 3), 'profiles': 43, 'min': (2.5426886015917165, 15, '11848312778400', 4659757695450, 2.5426886015917165, 4.855174942957023), 'bad': []}
{'a': 3, 'ext': (2, 2, 3, 3), 'profiles': 57, 'min': (2.0129335278876868, 16, '1605555296019200/3', 265873210048160, 2.0129335278876868, 3.8583220534541627), 'bad': []}
{'a': 1, 'ext': (2, 2, 2, 2, 3), 'profiles': 86, 'min': (3.5942625443279796, 15, '16748392550400', 4659757695450, 3.5942625443279796, 6.893757525496786), 'bad': []}
{'a': 2, 'ext': (2, 2, 2, 2, 3), 'profiles': 43, 'min': (1.9094519766742393, 15, '8897583542400', 4659757695450, 1.9094519766742393, 3.6623086854201676), 'bad': []}
{'a': 3, 'ext': (2, 2, 2, 2, 3), 'profiles': 57, 'min': (1.5113794564229015, 16, '401835307680000', 265873210048160, 1.5113794564229015, 2.9081025402895833), 'bad': []}
{'a': 1, 'ext': (2, 2, 2, 2, 2, 2), 'profiles': 86, 'min': (2.6991396884608583, 15, '12577336934400', 4659757695450, 2.6991396884608583, 5.191712564029304), 'bad': []}
{'a': 2, 'ext': (2, 2, 2, 2, 2, 2), 'profiles': 43, 'min': (1.433917959494831, 15, '6681710246400', 4659757695450, 1.433917959494831, 2.7580972996405677), 'bad': []}
residual [((7,), 2, 15, 'inverse', {1: 8, 2: 1, 7: 11}), ((7,), 2, 17, 'inverse', {1: 9, 2: 1, 7: 12}), ((7,), 2, 19, 'inverse', {1: 10, 2: 1, 7: 13}), ((7,), 3, 16, 'inverse', {1: 11, 3: 1, 7: 13}), ((7,), 3, 19, 'inverse', {1: 13, 3: 1, 7: 15}), ((7,), 3, 22, 'inverse', {1: 15, 3: 1, 7: 17}), ((7,), 3, 25, 'inverse', {1: 17, 3: 1, 7: 19}), ((7,), 4, 15, 'inverse', {1: 4, 4: 1, 7: 13}), ((7,), 4, 19, 'inverse', {1: 5, 4: 1, 7: 16}), ((7,), 4, 23, 'inverse', {1: 6, 4: 1, 7: 19}), ((7,), 4, 27, 'inverse', {1: 7, 4: 1, 7: 22}), ((7,), 4, 31, 'inverse', {1: 8, 4: 1, 7: 25}), ((7,), 5, 16, 'inverse', {1: 13, 5: 1, 7: 11}), ((7,), 5, 17, 'inverse', {1: 7, 5: 1, 7: 15}), ((7,), 5, 22, 'inverse', {1: 9, 5: 1, 7: 19}), ((7,), 5, 27, 'inverse', {1: 11, 5: 1, 7: 23}), ((7,), 5, 32, 'inverse', {1: 13, 5: 1, 7: 27}), ((7,), 5, 37, 'inverse', {1: 15, 5: 1, 7: 31}), ((7,), 6, 19, 'inverse', {1: 16, 6: 1, 7: 17}), ((7,), 6, 25, 'inverse', {1: 21, 6: 1, 7: 22}), ((7,), 6, 31, 'inverse', {1: 26, 6: 1, 7: 27}), ((7,), 6, 37, 'inverse', {1: 31, 6: 1, 7: 32}), ((7,), 6, 43, 'inverse', {1: 36, 6: 1, 7: 37}), ((2, 6), 5, 16, 'inverse', {1: 13, 2: 10, 5: 1, 6: 14}), ((2, 6), 5, 21, 'inverse', {1: 17, 2: 13, 5: 1, 6: 18}), ((2, 6), 5, 26, 'inverse', {1: 21, 2: 16, 5: 1, 6: 22}), ((2, 6), 5, 31, 'inverse', {1: 25, 2: 19, 5: 1, 6: 26}), ((3, 5), 3, 17, 'inverse', {1: 6, 3: 1, 5: 13}), ((3, 5), 4, 17, 'inverse', {1: 13, 3: 5, 4: 1, 5: 14}), ((3, 5), 4, 21, 'inverse', {1: 16, 3: 6, 4: 1, 5: 17}), ((2, 2, 5), 3, 17, 'inverse', {1: 6, 2: 12, 3: 1, 5: 13}), ((2, 2, 5), 4, 17, 'inverse', {1: 13, 2: 9, 4: 1, 5: 14}), ((2, 2, 5), 4, 21, 'inverse', {1: 16, 2: 11, 4: 1, 5: 17})]
[
  {
    "a": 1,
    "ext": [
      7
    ],
    "profiles": 86,
    "min": [
      24.158887563441354,
      15,
      "788021935660800/7",
      4659757695450,
      24.158887563441354,
      null
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      7
    ],
    "profiles": 40,
    "min": [
      18.873710194661204,
      21,
      "12587381516413782398077065",
      666926713750980923523360,
      18.873710194661204,
      51.767890819642155
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      7
    ],
    "profiles": 53,
    "min": [
      10.55808103532442,
      20,
      "96385664211102632480400",
      9129089262397479870600,
      10.55808103532442,
      24.681228394264878
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      7
    ],
    "profiles": 38,
    "min": [
      8.392016885289141,
      17,
      "296303574099632121/2",
      17653895252465472,
      8.392016885289141,
      23.829183748351884
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      7
    ],
    "profiles": 62,
    "min": [
      6.1143456184284615,
      18,
      "9246317451426562500",
      1512233365343043096,
      6.1143456184284615,
      15.446767878135061
    ],
    "bad": []
  },
  {
    "a": 6,
    "ext": [
      7
    ],
    "profiles": 23,
    "min": [
      5.776771817782275,
      17,
      "101982524568522840",
      17653895252465472,
      5.776771817782275,
      10.590748332600837
    ],
    "bad": []
  },
  {
    "a": 7,
    "ext": [
      7
    ],
    "profiles": 74,
    "min": [
      4.7454957713902655,
      15,
      "1083530161533600/49",
      4659757695450,
      4.7454957713902655,
      11.554250573819777
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      6
    ],
    "profiles": 86,
    "min": [
      14.198326723941545,
      15,
      "66160762214400",
      4659757695450,
      14.198326723941545,
      26.959918005579482
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      6
    ],
    "profiles": 43,
    "min": [
      7.542861072093945,
      15,
      "35147904926400",
      4659757695450,
      7.542861072093945,
      14.3224564404641
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      6
    ],
    "profiles": 57,
    "min": [
      5.980399182853953,
      16,
      "4770083784344320/3",
      265873210048160,
      5.980399182853953,
      11.408761518059848
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      6
    ],
    "profiles": 43,
    "min": [
      4.2151282461701465,
      15,
      "19641476282400",
      4659757695450,
      4.2151282461701465,
      8.003725657906408
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      2,
      6
    ],
    "profiles": 64,
    "min": [
      3.584271569423581,
      18,
      "5420255057732812500",
      1512233365343043096,
      3.584271569423581,
      6.8874238000688415
    ],
    "bad": []
  },
  {
    "a": 6,
    "ext": [
      2,
      6
    ],
    "profiles": 28,
    "min": [
      3.3886936813627413,
      17,
      "59823643293469440",
      17653895252465472,
      3.3886936813627413,
      6.275999011911607
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      3,
      5
    ],
    "profiles": 86,
    "min": [
      5.9013981149387575,
      15,
      "27499085280000",
      4659757695450,
      5.9013981149387575,
      11.155828140239786
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      3,
      5
    ],
    "profiles": 43,
    "min": [
      3.135117748561215,
      15,
      "14608889055000",
      4659757695450,
      3.135117748561215,
      5.926533699502386
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      3,
      5
    ],
    "profiles": 56,
    "min": [
      4.802720574538097,
      16,
      "6384573680583936/5",
      265873210048160,
      4.802720574538097,
      9.127009214447877
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      3,
      5
    ],
    "profiles": 41,
    "min": [
      1.7519775653724436,
      15,
      "8163790942500",
      4659757695450,
      1.7519775653724436,
      3.3118864791336864
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      3,
      5
    ],
    "profiles": 68,
    "min": [
      2.8758508357022143,
      18,
      "4348957587498562500",
      1512233365343043096,
      2.8758508357022143,
      5.509939040055073
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      5
    ],
    "profiles": 86,
    "min": [
      8.567955781688863,
      15,
      "39924597888000",
      4659757695450,
      8.567955781688863,
      16.328075732532778
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      5
    ],
    "profiles": 43,
    "min": [
      4.551726509022209,
      15,
      "21209942628000",
      4659757695450,
      4.551726509022209,
      8.674290232908037
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      5
    ],
    "profiles": 56,
    "min": [
      3.606047149959083,
      16,
      "958751331344640",
      265873210048160,
      3.606047149959083,
      6.900460595600714
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      5
    ],
    "profiles": 41,
    "min": [
      2.5436118726888814,
      15,
      "11852614998000",
      4659757695450,
      2.5436118726888814,
      4.847397483095668
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      2,
      2,
      5
    ],
    "profiles": 68,
    "min": [
      2.15875556238426,
      18,
      "3264542189057362500",
      1512233365343043096,
      2.15875556238426,
      4.157755020531354
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      4,
      4
    ],
    "profiles": 86,
    "min": [
      10.712130430116611,
      15,
      "49915932206400",
      4659757695450,
      10.712130430116611,
      20.21993850418461
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      4,
      4
    ],
    "profiles": 43,
    "min": [
      5.69081929099945,
      15,
      "26517838984650",
      4659757695450,
      5.69081929099945,
      10.741842330348074
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      4,
      4
    ],
    "profiles": 57,
    "min": [
      4.508300922459133,
      16,
      "3595909314351872/3",
      265873210048160,
      4.508300922459133,
      8.556571138544886
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      4,
      4
    ],
    "profiles": 43,
    "min": [
      3.180163721440869,
      15,
      "14818792373775",
      4659757695450,
      3.180163721440869,
      6.002794243429806
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      3,
      4
    ],
    "profiles": 86,
    "min": [
      7.160363046125693,
      15,
      "33365556806400",
      4659757695450,
      7.160363046125693,
      13.606729777110647
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      3,
      4
    ],
    "profiles": 43,
    "min": [
      3.8039428682542744,
      15,
      "17725452053400",
      4659757695450,
      3.8039428682542744,
      7.228575194090031
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      3,
      4
    ],
    "profiles": 57,
    "min": [
      3.0124591417353654,
      16,
      "2402796546456320/3",
      265873210048160,
      3.0124591417353654,
      5.750383829667262
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      3,
      4
    ],
    "profiles": 43,
    "min": [
      2.125732779318565,
      15,
      "9905399676900",
      4659757695450,
      2.125732779318565,
      4.039497902579723
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "profiles": 86,
    "min": [
      5.377130869887494,
      15,
      "25056126950400",
      4659757695450,
      5.377130869887494,
      10.281546938026636
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "profiles": 43,
    "min": [
      2.8566007746277307,
      15,
      "13311067442400",
      4659757695450,
      2.8566007746277307,
      5.46207181082665
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "profiles": 57,
    "min": [
      2.2618575313363425,
      16,
      "601367322528000",
      265873210048160,
      2.2618575313363425,
      4.340612310135933
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "profiles": 43,
    "min": [
      1.5963357269978495,
      15,
      "7438537688400",
      4659757695450,
      1.5963357269978495,
      3.0523342472266575
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      3,
      3,
      3
    ],
    "profiles": 86,
    "min": [
      6.373509964133858,
      15,
      "29699012102400",
      4659757695450,
      6.373509964133858,
      12.169994334807038
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      3,
      3,
      3
    ],
    "profiles": 43,
    "min": [
      3.3859271684461123,
      15,
      "15777600179400",
      4659757695450,
      3.3859271684461123,
      6.465309490366239
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      3,
      3,
      3
    ],
    "profiles": 57,
    "min": [
      2.680929246771897,
      16,
      "57735768444850432/81",
      265873210048160,
      2.680929246771897,
      5.1387133719337665
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      3,
      3
    ],
    "profiles": 86,
    "min": [
      4.786237367702054,
      15,
      "22302706406400",
      4659757695450,
      4.786237367702054,
      9.139152833801454
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      3,
      3
    ],
    "profiles": 43,
    "min": [
      2.5426886015917165,
      15,
      "11848312778400",
      4659757695450,
      2.5426886015917165,
      4.855174942957023
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      3,
      3
    ],
    "profiles": 57,
    "min": [
      2.0129335278876868,
      16,
      "1605555296019200/3",
      265873210048160,
      2.0129335278876868,
      3.8583220534541627
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      2,
      2,
      3
    ],
    "profiles": 86,
    "min": [
      3.5942625443279796,
      15,
      "16748392550400",
      4659757695450,
      3.5942625443279796,
      6.893757525496786
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      2,
      2,
      3
    ],
    "profiles": 43,
    "min": [
      1.9094519766742393,
      15,
      "8897583542400",
      4659757695450,
      1.9094519766742393,
      3.6623086854201676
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
      3
    ],
    "profiles": 57,
    "min": [
      1.5113794564229015,
      16,
      "401835307680000",
      265873210048160,
      1.5113794564229015,
      2.9081025402895833
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "profiles": 86,
    "min": [
      2.6991396884608583,
      15,
      "12577336934400",
      4659757695450,
      2.6991396884608583,
      5.191712564029304
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "profiles": 43,
    "min": [
      1.433917959494831,
      15,
      "6681710246400",
      4659757695450,
      1.433917959494831,
      2.7580972996405677
    ],
    "bad": []
  }
]

```

### `math-radio-six-slack-small/closest_replay_log.txt`

```text
{'a': 1, 'ext': (7,), 'count': 1, 'minimum_D': 15, 'minimum': '788021935660800/7', 'reference': 4659757695450, 'ratio': '1751159857024/72485119707'}
{'a': 2, 'ext': (7,), 'count': 1, 'minimum_D': 21, 'minimum': '12587381516413782398077065', 'reference': 666926713750980923523360, 'ratio': '3632721938358955959041/192475242063775158304'}
{'a': 3, 'ext': (7,), 'count': 1, 'minimum_D': 20, 'minimum': '96385664211102632480400', 'reference': 9129089262397479870600, 'ratio': '39427528668814/3734346093471'}
{'a': 4, 'ext': (7,), 'count': 1, 'minimum_D': 17, 'minimum': '296303574099632121/2', 'reference': 17653895252465472, 'ratio': '80501503401/9592628864'}
{'a': 5, 'ext': (7,), 'count': 1, 'minimum_D': 18, 'minimum': '9246317451426562500', 'reference': 1512233365343043096, 'ratio': '3722350020703125/608789599574494'}
{'a': 6, 'ext': (7,), 'count': 1, 'minimum_D': 17, 'minimum': '101982524568522840', 'reference': 17653895252465472, 'ratio': '3463401755/599539304'}
{'a': 7, 'ext': (7,), 'count': 1, 'minimum_D': 15, 'minimum': '1083530161533600/49', 'reference': 4659757695450, 'ratio': '218894982128/46126894359'}
{'a': 1, 'ext': (2, 6), 'count': 1, 'minimum_D': 15, 'minimum': '66160762214400', 'reference': 4659757695450, 'ratio': '147023916032/10355017101'}
{'a': 2, 'ext': (2, 6), 'count': 1, 'minimum_D': 15, 'minimum': '35147904926400', 'reference': 4659757695450, 'ratio': '4594497376/609118653'}
{'a': 3, 'ext': (2, 6), 'count': 1, 'minimum_D': 16, 'minimum': '4770083784344320/3', 'reference': 265873210048160, 'ratio': '120700500616/20182682949'}
{'a': 4, 'ext': (2, 6), 'count': 1, 'minimum_D': 15, 'minimum': '19641476282400', 'reference': 4659757695450, 'ratio': '43647725072/10355017101'}
{'a': 5, 'ext': (2, 6), 'count': 1, 'minimum_D': 18, 'minimum': '5420255057732812500', 'reference': 1512233365343043096, 'ratio': '2182067253515625/608789599574494'}
{'a': 6, 'ext': (2, 6), 'count': 1, 'minimum_D': 17, 'minimum': '59823643293469440', 'reference': 17653895252465472, 'ratio': '1259418820/371653191'}
{'a': 1, 'ext': (3, 5), 'count': 1, 'minimum_D': 15, 'minimum': '27499085280000', 'reference': 4659757695450, 'ratio': '20369692800/3451672367'}
{'a': 2, 'ext': (3, 5), 'count': 1, 'minimum_D': 15, 'minimum': '14608889055000', 'reference': 4659757695450, 'ratio': '636552900/203039551'}
{'a': 3, 'ext': (3, 5), 'count': 1, 'minimum_D': 16, 'minimum': '6384573680583936/5', 'reference': 265873210048160, 'ratio': '10500943553592/2186457319475'}
{'a': 4, 'ext': (3, 5), 'count': 1, 'minimum_D': 15, 'minimum': '8163790942500', 'reference': 4659757695450, 'ratio': '6047252550/3451672367'}
{'a': 5, 'ext': (3, 5), 'count': 1, 'minimum_D': 18, 'minimum': '4348957587498562500', 'reference': 1512233365343043096, 'ratio': '1750788078703125/608789599574494'}
{'a': 1, 'ext': (2, 2, 5), 'count': 1, 'minimum_D': 15, 'minimum': '39924597888000', 'reference': 4659757695450, 'ratio': '88721328640/10355017101'}
{'a': 2, 'ext': (2, 2, 5), 'count': 1, 'minimum_D': 15, 'minimum': '21209942628000', 'reference': 4659757695450, 'ratio': '2772541520/609118653'}
{'a': 3, 'ext': (2, 2, 5), 'count': 1, 'minimum_D': 16, 'minimum': '958751331344640', 'reference': 265873210048160, 'ratio': '315378727416/87458292779'}
{'a': 4, 'ext': (2, 2, 5), 'count': 1, 'minimum_D': 15, 'minimum': '11852614998000', 'reference': 4659757695450, 'ratio': '26339144440/10355017101'}
{'a': 5, 'ext': (2, 2, 5), 'count': 1, 'minimum_D': 18, 'minimum': '3264542189057362500', 'reference': 1512233365343043096, 'ratio': '1314227934403125/608789599574494'}
{'a': 1, 'ext': (4, 4), 'count': 1, 'minimum_D': 15, 'minimum': '49915932206400', 'reference': 4659757695450, 'ratio': '8532637984/796539777'}
{'a': 2, 'ext': (4, 4), 'count': 1, 'minimum_D': 15, 'minimum': '26517838984650', 'reference': 4659757695450, 'ratio': '266644937/46855281'}
{'a': 3, 'ext': (4, 4), 'count': 1, 'minimum_D': 16, 'minimum': '3595909314351872/3', 'reference': 265873210048160, 'ratio': '5914324530184/1311874391685'}
{'a': 4, 'ext': (4, 4), 'count': 1, 'minimum_D': 15, 'minimum': '14818792373775', 'reference': 4659757695450, 'ratio': '5066253803/1593079554'}
{'a': 1, 'ext': (2, 3, 4), 'count': 1, 'minimum_D': 15, 'minimum': '33365556806400', 'reference': 4659757695450, 'ratio': '1901171328/265513259'}
{'a': 2, 'ext': (2, 3, 4), 'count': 1, 'minimum_D': 15, 'minimum': '17725452053400', 'reference': 4659757695450, 'ratio': '59411604/15618427'}
{'a': 3, 'ext': (2, 3, 4), 'count': 1, 'minimum_D': 16, 'minimum': '2402796546456320/3', 'reference': 265873210048160, 'ratio': '790393600808/262374878337'}
{'a': 4, 'ext': (2, 3, 4), 'count': 1, 'minimum_D': 15, 'minimum': '9905399676900', 'reference': 4659757695450, 'ratio': '564410238/265513259'}
{'a': 1, 'ext': (2, 2, 2, 4), 'count': 1, 'minimum_D': 15, 'minimum': '25056126950400', 'reference': 4659757695450, 'ratio': '4283098624/796539777'}
{'a': 2, 'ext': (2, 2, 2, 4), 'count': 1, 'minimum_D': 15, 'minimum': '13311067442400', 'reference': 4659757695450, 'ratio': '133846832/46855281'}
{'a': 3, 'ext': (2, 2, 2, 4), 'count': 1, 'minimum_D': 16, 'minimum': '601367322528000', 'reference': 265873210048160, 'ratio': '197818198200/87458292779'}
{'a': 4, 'ext': (2, 2, 2, 4), 'count': 1, 'minimum_D': 15, 'minimum': '7438537688400', 'reference': 4659757695450, 'ratio': '1271544904/796539777'}
{'a': 1, 'ext': (3, 3, 3), 'count': 1, 'minimum_D': 15, 'minimum': '29699012102400', 'reference': 4659757695450, 'ratio': '21999268224/3451672367'}
{'a': 2, 'ext': (3, 3, 3), 'count': 1, 'minimum_D': 15, 'minimum': '15777600179400', 'reference': 4659757695450, 'ratio': '687477132/203039551'}
{'a': 3, 'ext': (3, 3, 3), 'count': 1, 'minimum_D': 16, 'minimum': '57735768444850432/81', 'reference': 265873210048160, 'ratio': '94960145468504/35420608575495'}
{'a': 1, 'ext': (2, 2, 3, 3), 'count': 1, 'minimum_D': 15, 'minimum': '22302706406400', 'reference': 4659757695450, 'ratio': '16520523264/3451672367'}
{'a': 2, 'ext': (2, 2, 3, 3), 'count': 1, 'minimum_D': 15, 'minimum': '11848312778400', 'reference': 4659757695450, 'ratio': '516266352/203039551'}
{'a': 3, 'ext': (2, 2, 3, 3), 'count': 1, 'minimum_D': 16, 'minimum': '1605555296019200/3', 'reference': 265873210048160, 'ratio': '528143189480/262374878337'}
{'a': 1, 'ext': (2, 2, 2, 2, 3), 'count': 1, 'minimum_D': 15, 'minimum': '16748392550400', 'reference': 4659757695450, 'ratio': '12406216704/3451672367'}
{'a': 2, 'ext': (2, 2, 2, 2, 3), 'count': 1, 'minimum_D': 15, 'minimum': '8897583542400', 'reference': 4659757695450, 'ratio': '387694272/203039551'}
{'a': 3, 'ext': (2, 2, 2, 2, 3), 'count': 1, 'minimum_D': 16, 'minimum': '401835307680000', 'reference': 265873210048160, 'ratio': '132182667000/87458292779'}
{'a': 1, 'ext': (2, 2, 2, 2, 2, 2), 'count': 1, 'minimum_D': 15, 'minimum': '12577336934400', 'reference': 4659757695450, 'ratio': '27949637632/10355017101'}
{'a': 2, 'ext': (2, 2, 2, 2, 2, 2), 'count': 1, 'minimum_D': 15, 'minimum': '6681710246400', 'reference': 4659757695450, 'ratio': '873426176/609118653'}
[
  {
    "a": 1,
    "ext": [
      7
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "788021935660800/7",
    "reference": 4659757695450,
    "ratio": "1751159857024/72485119707"
  },
  {
    "a": 2,
    "ext": [
      7
    ],
    "count": 1,
    "minimum_D": 21,
    "minimum": "12587381516413782398077065",
    "reference": 666926713750980923523360,
    "ratio": "3632721938358955959041/192475242063775158304"
  },
  {
    "a": 3,
    "ext": [
      7
    ],
    "count": 1,
    "minimum_D": 20,
    "minimum": "96385664211102632480400",
    "reference": 9129089262397479870600,
    "ratio": "39427528668814/3734346093471"
  },
  {
    "a": 4,
    "ext": [
      7
    ],
    "count": 1,
    "minimum_D": 17,
    "minimum": "296303574099632121/2",
    "reference": 17653895252465472,
    "ratio": "80501503401/9592628864"
  },
  {
    "a": 5,
    "ext": [
      7
    ],
    "count": 1,
    "minimum_D": 18,
    "minimum": "9246317451426562500",
    "reference": 1512233365343043096,
    "ratio": "3722350020703125/608789599574494"
  },
  {
    "a": 6,
    "ext": [
      7
    ],
    "count": 1,
    "minimum_D": 17,
    "minimum": "101982524568522840",
    "reference": 17653895252465472,
    "ratio": "3463401755/599539304"
  },
  {
    "a": 7,
    "ext": [
      7
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "1083530161533600/49",
    "reference": 4659757695450,
    "ratio": "218894982128/46126894359"
  },
  {
    "a": 1,
    "ext": [
      2,
      6
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "66160762214400",
    "reference": 4659757695450,
    "ratio": "147023916032/10355017101"
  },
  {
    "a": 2,
    "ext": [
      2,
      6
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "35147904926400",
    "reference": 4659757695450,
    "ratio": "4594497376/609118653"
  },
  {
    "a": 3,
    "ext": [
      2,
      6
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "4770083784344320/3",
    "reference": 265873210048160,
    "ratio": "120700500616/20182682949"
  },
  {
    "a": 4,
    "ext": [
      2,
      6
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "19641476282400",
    "reference": 4659757695450,
    "ratio": "43647725072/10355017101"
  },
  {
    "a": 5,
    "ext": [
      2,
      6
    ],
    "count": 1,
    "minimum_D": 18,
    "minimum": "5420255057732812500",
    "reference": 1512233365343043096,
    "ratio": "2182067253515625/608789599574494"
  },
  {
    "a": 6,
    "ext": [
      2,
      6
    ],
    "count": 1,
    "minimum_D": 17,
    "minimum": "59823643293469440",
    "reference": 17653895252465472,
    "ratio": "1259418820/371653191"
  },
  {
    "a": 1,
    "ext": [
      3,
      5
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "27499085280000",
    "reference": 4659757695450,
    "ratio": "20369692800/3451672367"
  },
  {
    "a": 2,
    "ext": [
      3,
      5
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "14608889055000",
    "reference": 4659757695450,
    "ratio": "636552900/203039551"
  },
  {
    "a": 3,
    "ext": [
      3,
      5
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "6384573680583936/5",
    "reference": 265873210048160,
    "ratio": "10500943553592/2186457319475"
  },
  {
    "a": 4,
    "ext": [
      3,
      5
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "8163790942500",
    "reference": 4659757695450,
    "ratio": "6047252550/3451672367"
  },
  {
    "a": 5,
    "ext": [
      3,
      5
    ],
    "count": 1,
    "minimum_D": 18,
    "minimum": "4348957587498562500",
    "reference": 1512233365343043096,
    "ratio": "1750788078703125/608789599574494"
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      5
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "39924597888000",
    "reference": 4659757695450,
    "ratio": "88721328640/10355017101"
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      5
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "21209942628000",
    "reference": 4659757695450,
    "ratio": "2772541520/609118653"
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      5
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "958751331344640",
    "reference": 265873210048160,
    "ratio": "315378727416/87458292779"
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      5
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "11852614998000",
    "reference": 4659757695450,
    "ratio": "26339144440/10355017101"
  },
  {
    "a": 5,
    "ext": [
      2,
      2,
      5
    ],
    "count": 1,
    "minimum_D": 18,
    "minimum": "3264542189057362500",
    "reference": 1512233365343043096,
    "ratio": "1314227934403125/608789599574494"
  },
  {
    "a": 1,
    "ext": [
      4,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "49915932206400",
    "reference": 4659757695450,
    "ratio": "8532637984/796539777"
  },
  {
    "a": 2,
    "ext": [
      4,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "26517838984650",
    "reference": 4659757695450,
    "ratio": "266644937/46855281"
  },
  {
    "a": 3,
    "ext": [
      4,
      4
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "3595909314351872/3",
    "reference": 265873210048160,
    "ratio": "5914324530184/1311874391685"
  },
  {
    "a": 4,
    "ext": [
      4,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "14818792373775",
    "reference": 4659757695450,
    "ratio": "5066253803/1593079554"
  },
  {
    "a": 1,
    "ext": [
      2,
      3,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "33365556806400",
    "reference": 4659757695450,
    "ratio": "1901171328/265513259"
  },
  {
    "a": 2,
    "ext": [
      2,
      3,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "17725452053400",
    "reference": 4659757695450,
    "ratio": "59411604/15618427"
  },
  {
    "a": 3,
    "ext": [
      2,
      3,
      4
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "2402796546456320/3",
    "reference": 265873210048160,
    "ratio": "790393600808/262374878337"
  },
  {
    "a": 4,
    "ext": [
      2,
      3,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "9905399676900",
    "reference": 4659757695450,
    "ratio": "564410238/265513259"
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "25056126950400",
    "reference": 4659757695450,
    "ratio": "4283098624/796539777"
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "13311067442400",
    "reference": 4659757695450,
    "ratio": "133846832/46855281"
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "601367322528000",
    "reference": 265873210048160,
    "ratio": "197818198200/87458292779"
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      2,
      4
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "7438537688400",
    "reference": 4659757695450,
    "ratio": "1271544904/796539777"
  },
  {
    "a": 1,
    "ext": [
      3,
      3,
      3
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "29699012102400",
    "reference": 4659757695450,
    "ratio": "21999268224/3451672367"
  },
  {
    "a": 2,
    "ext": [
      3,
      3,
      3
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "15777600179400",
    "reference": 4659757695450,
    "ratio": "687477132/203039551"
  },
  {
    "a": 3,
    "ext": [
      3,
      3,
      3
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "57735768444850432/81",
    "reference": 265873210048160,
    "ratio": "94960145468504/35420608575495"
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      3,
      3
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "22302706406400",
    "reference": 4659757695450,
    "ratio": "16520523264/3451672367"
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      3,
      3
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "11848312778400",
    "reference": 4659757695450,
    "ratio": "516266352/203039551"
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      3,
      3
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "1605555296019200/3",
    "reference": 265873210048160,
    "ratio": "528143189480/262374878337"
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      2,
      2,
      3
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "16748392550400",
    "reference": 4659757695450,
    "ratio": "12406216704/3451672367"
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      2,
      2,
      3
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "8897583542400",
    "reference": 4659757695450,
    "ratio": "387694272/203039551"
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      2,
      2,
      3
    ],
    "count": 1,
    "minimum_D": 16,
    "minimum": "401835307680000",
    "reference": 265873210048160,
    "ratio": "132182667000/87458292779"
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "12577336934400",
    "reference": 4659757695450,
    "ratio": "27949637632/10355017101"
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      2,
      2,
      2,
      2
    ],
    "count": 1,
    "minimum_D": 15,
    "minimum": "6681710246400",
    "reference": 4659757695450,
    "ratio": "873426176/609118653"
  }
]

```
