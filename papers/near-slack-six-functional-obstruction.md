# Slack-six generic-complement inverse failures: universal weighted obstruction

**Reproduction note:** Run embedded Python verification with assertions enabled (not `python -O`). Exact research-lane replays are not external peer review. The stated scope does not imply an unrestricted theorem.

**Group 13 mathematical research grid.** Scope D=d+6,s=D−4, H=Σh=2D, complementary units H,K exceeding every extra in one of the eleven top complementary families, at least one direct inverse class inadmissible. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integer relation atoms supported on at most two rows. No strict improvement over earlier sparse reference. Small complements and noncomplementary/isolated profiles remain separate. No arbitrary-support or private target claim.

## Unified large-D signed class

Strict matching automatic since pair sums≤D. Pick a failing extra m: r=mH^−1 modD∈{2,…,m−1}, so rH=pD+m,1≤p<r; write m j0=tD+r,j0=H^−1,1≤t<m. Let l=ceil(m/r), except l=3 for m3 and l=2 for m4. Thus lr≥m. Class j=1−l j0, upper differences δ_H=l,δ_K=−l. For k=1 or extra, u=lt k modm, δ_k/D=(u+lrk/D)/m−1; K inverse g_k/D=((tk modm)+rk/D)/m, g_H=1. At D≥100 these expressions have no wrap and δ_k≤−l, g_k≤D−k. Indeed for k=m the residues u and tk modm vanish, lr≤12; for distinct mixed extras, m7 occurs alone, m6 mixes only k2, m5 mixes k2 or3, m4 mixes k2 or3, m3 has l3 and u=0 (may mix k5), and m2 has no failing r. In all mixed cases ml+lrk≤100 (also k1). Thus negative δ and upper-safe inverse. K/O strong by parent-safe complement. Weak k strict slope K/k>1 when receiving H. All other rows pay positive δ_H, so only H can reject; `l B_H≥D+Σ(-δ_k)W_k`. All slopes≥1. Retained H→K cost min(D+1,[D+min(-δ_other)]/l): if no other child use row congruence D+1, otherwise delete other weights after paying at least one other slope. H→other unary (D−δ_k)/l, H leaf D. Cut and cycle product arguments as in generic theorem. The only rank3 exceptions D12 and D15 with larger complements have both inverse classes safe, so no near case uses rank3 incorrectly.

## Exact universal corners

Normalize s0=1/D,H=(p+m s0)/r,K its complement, weak extras m s0. K paid inverse row; H paid signed-class row and concave min retention. Each positive affine factor (or positive min of affine retention costs) is log-concave on interval, so endpoints0,1/100 suffice. Include every t and p even if infeasible to safely relax. Weak leaves1/h. Ordinary-run scaled `2^(4−Kcount−R) M` across 26 failure modes.
Exact minimum 7566478290494120685966201/1024000000000000000000000000≈0.0073891390; pure weak cycle minimum 4706920449/320000000000≈0.0147091264, using s0=1/100 decreasing weak unary factors and subtraction s0^length for even sign, dropping positive odd term. The ratio to explicit preceding parameter1 R1 at least `7566478290494120685966201/1024000000000000000000000000·[1+12/(2D−13)]^(D−8)`. At D100 degree-eight increasing binomial lower >2.024890; all D≥100 excluded.

## Finite follow-through

Exact finite near checks through D100: 779 in-scope orientation cases, all strict; finite main class tests explicitly check actual upper differences, inverse residues, slope compensation, and pure weak cycles. Thirteen missed orientations simplify to eleven distinct profiles (including two symmetric both-inverse failures). For these, compute all safe strong inverse roles, then optional unique-rejection positive-class bounds (one marked copy if repeated), valid convex mixtures with strict row affine bounds. Even-cycle slopes checked exactly, including compressed odd cycles that can extend to even with true O→O slope D−1 (not the diagonal Q). Count-state path and pure weak-cycle comparisons all pass. Independent replay uses complementary multiset partitions into one-path factors, and a separate count-state cycle search over all actual ordinary counts, not compressed motifs; exact path and pure products match all eleven, 8,730 even-cycle endpoint states, all min slope≥1. Minimum ratio 1.0188401607 at D17,a7,extras2+3+4. Full source/receipts below. Thus all generic-complement inverse failures closed, complement>max extra entirely covered in conjunction with generic theorem.

## Appendix: exact primary and independent source/receipts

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

### `math-radio-six-slack-near/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
out=[]
# family labels, extras, failed maximum or lower m, r, l, admissible inverse residue branches t
modes=[]
for lab,ext in [('HKF', {'F': 7}), ('HKEF', {'E': 2, 'F': 6}), ('HKEF', {'E': 3, 'F': 5}), ('HKEEF', {'E': 2, 'F': 5}), ('HKFF', {'F': 4}), ('HKEFG', {'E': 2, 'F': 3, 'G': 4}), ('HKEEEF', {'E': 2, 'F': 4}), ('HKFFF', {'F': 3}), ('HKEEFF', {'E': 2, 'F': 3}), ('HKEEEEF', {'E': 2, 'F': 3})]:
 for m in set(ext.values()):
  for r in range(2,m):
   l=3 if m==3 else 2 if m==4 else (m+r-1)//r
   modes.append((lab,ext,m,r,l,range(1,m)))
for lab,ext,m,r,l,ts in modes:
 best=None;pure=None
 SIG={}
 def sig(rem,blocks):
  key=(rem,blocks)
  if key not in SIG:SIG[key]={(R,tuple(sorted((i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0'))))):bs for R,bs in motifs(rem,blocks)}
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

### `math-radio-six-slack-near/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];res=[]
for ext in ((7,),(2,6),(3,5),(2,2,5),(4,4),(2,3,4),(2,2,2,4),(3,3,3),(2,2,3,3),(2,2,2,2,3)):
 rows=[];mmax=max(ext)
 for D in range(2*(mmax+1),101):
  d=D-6;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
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
    h=[H,K,*ext]+[1]*(D-6-len(ext));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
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

### `math-radio-six-slack-near/residual.py`

```python
import math,itertools,functools,json,ast
from fractions import Fraction as F
from pathlib import Path
s=Path('math-radio-six-slack-near/finite_log.txt').read_text();raw=ast.literal_eval(next(l[9:] for l in s.splitlines() if l.startswith('residual ')))
profiles=sorted({(D,min(H,D-H),tuple(ext)) for D,H,ext,k in raw});out=[]
for D,a,ext in profiles:
 d=D-6;B=D-a;h=[a,B,*ext]+[1]*(D-6-len(ext));V0=sorted(set(h));ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);strong={1}
 for i in V0:
  if math.gcd(i,D)>1:continue
  oth=h[:];oth.remove(i);g={k:(-k*pow(i,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-i)>=k for k,v in g.items()):strong.add(i)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V0};pos={k:v for k,v in de.items() if v>0};rej=[]
  for i in V0:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):rej.append(i)
  if len(rej)==1 and de[rej[0]]>0 and rej[0] not in strong:J.setdefault(rej[0],[]).append((j,de))
 opts=[]
 for i,L in J.items():
  vs=[None]
  for j,de in L:
   b=F(D,de[i]);G={k:F(-de[k],de[i]) for k in V0};f=F(D,i);g={k:base(i,k) for k in V0}
   theta={F(0),F(1,2),F(1)}
   for k in V0:
    if g[k]!=G[k]:
     t=(1-G[k])/(g[k]-G[k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    z=t*f+(1-t)*b;c={k:t*g[k]+(1-t)*G[k] for k in V0}
    if all(v>0 for k,v in c.items() if k!=i or h.count(i)>1):vs.append((i,j,str(t),z,c))
  opts.append(vs)
 candidates=[];tested=0
 for choices in itertools.product(*opts):
  marks={x[0]:x for x in choices if x};roles=[(i,0) for i in h]
  for i in marks:roles.remove((i,0));roles.append((i,1))
  V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);O=roles.count((1,0));sp=[v for v in roles if v[0]!=1]
  def affine(I):
   i,t=I
   if t:return marks[i][3],marks[i][4]
   return F(D,1 if i in strong else i),{k:base(i,k) for k in V0}
  A={i:affine(i) for i in V};bad=False;ct=0;low=None
  for n in range(1,len(sp)+1):
   if bad:break
   for q in set(itertools.permutations(sp,n)):
    if bad:break
    for bits in itertools.product((0,1),repeat=n):
     seq=tuple(v for k,b in zip(q,bits) for v in ((k,(1,0)) if b else (k,)))
     r=sum(bits)
     if len(seq)<2 or r>O:continue
     p=math.prod(A[i][1][k[0]] for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
     if len(seq)%2==0:bound=p
     elif 0<r<O:bound=p*(D-1)
     else:continue
     low=bound if low is None else min(low,bound)
     if bound<1:bad=True;break
  if bad:continue
  def c(i,k):return F(D,math.gcd(D,i[0])) if k is None else A[i][0]+A[i][1][k[0]]
  @functools.lru_cache(None)
  def dp(rem,last,n,blocks):
   if not any(rem):return c(last,None)
   v=[]
   for i,k in enumerate(V):
    if rem[i]:
     q=rem[:i]+(rem[i]-1,)+rem[i+1:];v.append(dp(q,k,1 if last is None else n,blocks)*(c(last,k) if last is not None else 1))
     if last is not None and n<blocks:v.append(c(last,None)*dp(q,k,n+1,blocks))
   return min(v)
  z=dp(cnt,None,0,2);pure=[];weak=[v for v in roles if v[0] not in strong]
  for n in range(2,len(weak)+1):
   for cyc in set(itertools.permutations(weak,n)):
    rem=list(cnt)
    for k in cyc:rem[V.index(k)]-=1
    pure.append((math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1))*dp(tuple(rem),None,0,1))
  v=min(z,*pure) if pure else z;tested+=1;candidates.append((v,z,min(pure) if pure else None,marks,ct,low))
  if v>ref:break
 if candidates:
  v,z,p,m,ct,low=max(candidates,key=lambda r:r[0]);out.append({'D':D,'a':a,'ext':ext,'strong':sorted(strong),'path':str(z),'pure':str(p),'ref':ref,'ratio':float(v/ref),'marked_options_checked':tested,'compressed_cycles':ct,'min_paid_even_slope':str(low),'marks':{str(i):[x[1],x[2],str(x[3]),{str(k):str(q) for k,q in x[4].items()}] for i,x in m.items()}})
 else:out.append({'D':D,'a':a,'ext':ext,'no_compensated_bound':True,'classes':J})
 print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-near/residual_replay.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
from pathlib import Path
s=Path('math-radio-six-slack-near/residual_log.txt').read_text();rows=json.loads(s[s.index('[\n'):]);out=[]
for r in rows:
 D,a,ext=r['D'],r['a'],r['ext'];B=D-a;h=[a,B,*ext]+[1]*(D-6-len(ext));strong=set(r['strong']);marks={int(k):v for k,v in r['marks'].items()};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V)
 def affine(i,k):
  H,marked=V[i];K=V[k][0]
  if marked:return F(marks[H][2]),F(marks[H][3][str(K)])
  return F(D,1 if H in strong else H),F((-K*pow(H,-1,D))%D) if H in strong else F(D-K,H)
 C={(i,k):sum(affine(i,k)) for i in range(n) for k in range(n)};S={(i,k):affine(i,k)[1] for i in range(n) for k in range(n)};L=[F(D,math.gcd(D,v[0])) for v in V]
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def chain(rem,last):
  if sum(rem)==1:return F(1)
  q=sub(rem,last);return min(chain(q,i)*C[i,last] for i in range(n) if q[i])
 @functools.lru_cache(None)
 def one(rem):return min(chain(rem,i)*L[i] for i in range(n) if rem[i]) if any(rem) else F(1)
 path=min(one(q)*one(tuple(a-b for a,b in zip(cnt,q))) for q in itertools.product(*(range(v+1) for v in cnt)))
 assert path==F(r['path'])
 # Independent exact cycle DP over every possible bounded count multiset and actual O run lengths (no compression).
 best=None;states=0
 for first in range(n):
  @functools.lru_cache(None)
  def cycle(rem,last):
   if sum(rem)==1:return F(1) if rem[first]==1 and first==last else None
   q=sub(rem,last);vals=[v*S[i,last] for i in range(n) if q[i] and (v:=cycle(q,i)) is not None];return min(vals) if vals else None
  for rem in itertools.product(*(range(v+1) for v in cnt)):
   if not rem[first] or sum(rem)<2 or sum(rem)%2:continue
   for last in range(n):
    if not rem[last]:continue
    p=cycle(rem,last)
    if p is not None:
     p*=S[last,first];best=p if best is None else min(best,p);states+=1
 assert best>=1
 weak=[v for v in roles if v[0] not in strong];pure=[]
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   I=[V.index(v) for v in cyc];q=tuple(cnt[i]-I.count(i) for i in range(n));pure.append((math.prod(C[i,k] for i,k in zip(I,I[1:]+I[:1]))+(-1)**(m-1))*one(q))
 p=min(pure) if pure else None;assert p==F(r['pure'])
 out.append(dict(D=D,a=a,ext=ext,path=str(path),pure=str(p),even_cycle_endpoint_states=states,min_even_slope=str(best)))
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-near/probe_log.txt`

```text
HKF {'F': 7} 7 2 4 (Fraction(9, 392), 1, 5, (4, (('O', 'H', 'O', 'K', 'F', 'O'), ('O',)), Fraction(0, 1))) 0.02295918367346939 pure (Fraction(843, 9800), 1, 1, ('F', 'H'), 'K') 0.08602040816326531
HKF {'F': 7} 7 3 3 (Fraction(40, 1323), 1, 2, (4, (('O', 'H', 'O', 'K', 'F', 'O'), ('O',)), Fraction(0, 1))) 0.030234315948601664 pure (Fraction(50, 441), 2, 1, ('F', 'H'), 'K') 0.11337868480725624
HKF {'F': 7} 7 4 2 (Fraction(5, 112), 1, 3, (4, (('O', 'H', 'O', 'K', 'F', 'O'), ('O',)), Fraction(0, 1))) 0.044642857142857144 pure (Fraction(473, 2800), 3, 1, ('F', 'H'), 'K') 0.16892857142857143
HKF {'F': 7} 7 5 2 (Fraction(54, 1225), 1, 3, (4, (('O', 'H', 'O', 'K', 'F', 'O'), ('O',)), Fraction(0, 1))) 0.044081632653061226 pure (Fraction(5067, 30625), 4, 1, ('F', 'H'), 'K') 0.1654530612244898
HKF {'F': 7} 7 6 2 (Fraction(11, 252), 1, 3, (4, (('O', 'H', 'O', 'K', 'F', 'O'), ('O',)), Fraction(0, 1))) 0.04365079365079365 pure (Fraction(341, 2100), 5, 1, ('F', 'H'), 'K') 0.16238095238095238
HKEF {'E': 2, 'F': 6} 6 2 3 (Fraction(71992309222099, 3200000000000000), 1, 3, (5, (('O', 'H', 'O', 'K', 'E', 'O', 'F', 'O'), ('O',)), Fraction(1, 100))) 0.02249759663190594 pure (Fraction(130695201, 2500000000), 1, 1, ('F', 'E'), 'HK') 0.0522780804
HKEF {'E': 2, 'F': 6} 6 3 2 (Fraction(887796271515241, 28800000000000000), 2, 2, (5, (('O', 'E', 'O', 'H', 'O'), ('O', 'K', 'F', 'O')), Fraction(1, 100))) 0.030826259427612534 pure (Fraction(97, 1620), 2, 1, ('H', 'E'), 'KF') 0.059876543209876544
HKEF {'E': 2, 'F': 6} 6 4 2 (Fraction(35, 1152), 1, 1, (3, (('O',), ('O', 'H', 'E', 'O', 'K', 'F')), Fraction(0, 1))) 0.030381944444444444 pure (Fraction(847, 14400), 3, 1, ('H', 'E'), 'KF') 0.058819444444444445
HKEF {'E': 2, 'F': 6} 6 5 2 (Fraction(3, 100), 1, 1, (3, (('O',), ('O', 'H', 'E', 'O', 'K', 'F')), Fraction(0, 1))) 0.03 pure (Fraction(579, 10000), 4, 1, ('H', 'E'), 'KF') 0.0579
HKEF {'E': 3, 'F': 5} 3 2 3 (Fraction(383695316631, 16000000000000), 1, 1, (4, (('O', 'K', 'E', 'O', 'H', 'F', 'O'), ('O',)), Fraction(1, 100))) 0.0239809572894375 pure (Fraction(47, 1000), 1, 1, ('F', 'H'), 'KE') 0.047
HKEF {'E': 3, 'F': 5} 5 2 3 (Fraction(235022074351, 16000000000000), 1, 1, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.0146888796469375 pure (Fraction(143, 5000), 1, 1, ('H', 'E'), 'KF') 0.0286
HKEF {'E': 3, 'F': 5} 5 3 2 (Fraction(3156920002589, 144000000000000), 2, 4, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.021923055573534724 pure (Fraction(383, 9000), 2, 4, ('H', 'E'), 'KF') 0.042555555555555555
HKEF {'E': 3, 'F': 5} 5 4 2 (Fraction(21558824001, 1000000000000), 3, 4, (4, (('O',), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 100))) 0.021558824001 pure (Fraction(133, 3200), 3, 4, ('H', 'E'), 'KF') 0.0415625
HKEEF {'E': 2, 'F': 5} 5 2 3 (Fraction(7016855395443201, 640000000000000000), 1, 4, (5, (('O', 'K', 'F', 'O', 'H', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 100))) 0.010963836555380002 pure (Fraction(858627, 40000000), 1, 4, ('E', 'H', 'E'), 'KF') 0.021465675
HKEEF {'E': 2, 'F': 5} 5 3 2 (Fraction(10472610197866971, 640000000000000000), 2, 1, (5, (('O', 'K', 'F', 'O', 'H', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 100))) 0.016363453434167143 pure (Fraction(127743, 4000000), 2, 1, ('E', 'H', 'E'), 'KF') 0.03193575
HKEEF {'E': 2, 'F': 5} 5 4 2 (Fraction(10335106196663391, 640000000000000000), 3, 1, (5, (('O', 'K', 'F', 'O', 'H', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 100))) 0.016148603432286548 pure (Fraction(5008311, 160000000), 3, 1, ('E', 'H', 'E'), 'KF') 0.03130194375
HKFF {'F': 4} 4 2 2 (Fraction(10366066781553, 400000000000000), 1, 1, (5, (('O', 'K', 'F', 'O', 'F', 'O', 'H', 'O'), ('O',)), Fraction(1, 100))) 0.0259151669538825 pure (Fraction(78874491, 1250000000), 1, 1, ('F', 'F'), 'HK') 0.0630995928
HKFF {'F': 4} 4 3 2 (Fraction(41136670823787, 1600000000000000), 2, 1, (5, (('O', 'K', 'F', 'O', 'F', 'O', 'H', 'O'), ('O',)), Fraction(1, 100))) 0.025710419264866877 pure (Fraction(3, 50), 1, 1, ('F', 'F'), 'HK') 0.06
HKEFG {'E': 2, 'F': 3, 'G': 4} 3 2 3 (Fraction(1193554963096947, 80000000000000000), 1, 1, (5, (('O', 'K', 'F', 'O'), ('O', 'E', 'O', 'H', 'G', 'O')), Fraction(1, 100))) 0.014919437038711838 pure (Fraction(29403, 1000000), 1, 1, ('E', 'H', 'G'), 'KF') 0.029403
HKEFG {'E': 2, 'F': 3, 'G': 4} 4 2 2 (Fraction(273685106718945603, 16000000000000000000), 1, 1, (6, (('O', 'H', 'O'), ('O', 'K', 'G', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 100))) 0.0171053191699341 pure (Fraction(538461, 16000000), 1, 1, ('F', 'E', 'H'), 'KG') 0.0336538125
HKEFG {'E': 2, 'F': 3, 'G': 4} 4 3 2 (Fraction(5401776577629663, 320000000000000000), 2, 1, (5, (('O', 'E', 'O'), ('O', 'K', 'G', 'O', 'H', 'F', 'O')), Fraction(1, 100))) 0.016880551805092698 pure (Fraction(105633, 3200000), 2, 1, ('F', 'E', 'H'), 'KG') 0.0330103125
HKEEEF {'E': 2, 'F': 4} 4 2 2 (Fraction(8128860281109514494603, 640000000000000000000000), 1, 1, (7, (('O',), ('O', 'H', 'O', 'E', 'O', 'E', 'O', 'E', 'O', 'K', 'F', 'O')), Fraction(1, 100))) 0.012701344189233616 pure (Fraction(26198073, 1024000000), 1, 1, ('E', 'E', 'E'), 'HKF') 0.0255840556640625
HKEEEF {'E': 2, 'F': 4} 4 3 2 (Fraction(32258546718185548189737, 2560000000000000000000000), 2, 1, (7, (('O',), ('O', 'H', 'O', 'E', 'O', 'E', 'O', 'E', 'O', 'K', 'F', 'O')), Fraction(1, 100))) 0.01260099481179123 pure (Fraction(323433, 12800000), 1, 1, ('E', 'E', 'E'), 'HKF') 0.025268203125
HKFFF {'F': 3} 3 2 3 (Fraction(8532600744414351, 640000000000000000), 1, 1, (5, (('O', 'K', 'F', 'O'), ('O', 'H', 'F', 'O', 'F', 'O')), Fraction(1, 100))) 0.013332188663147424 pure (Fraction(210199, 8000000), 1, 1, ('F', 'F', 'H'), 'KF') 0.026274875
HKEEFF {'E': 2, 'F': 3} 3 2 3 (Fraction(253431105979264047351, 25600000000000000000000), 1, 1, (6, (('O', 'H', 'F', 'O', 'K', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 100))) 0.009899652577315001 pure (Fraction(31373, 1600000), 1, 1, ('E', 'E', 'H', 'F'), 'KF') 0.019608125
HKEEEEF {'E': 2, 'F': 3} 3 2 3 (Fraction(7566478290494120685966201, 1024000000000000000000000000), 1, 1, (7, (('O', 'E', 'O', 'E', 'O', 'H', 'E', 'O'), ('O', 'K', 'F', 'O', 'E', 'O')), Fraction(1, 100))) 0.007389138955560664 pure (Fraction(4706920449, 320000000000), 1, 1, ('E', 'E', 'E', 'H', 'E'), 'KF') 0.014709126403125

```

### `math-radio-six-slack-near/finite_log.txt`

```text
{'ext': (7,), 'profiles': 174, 'min': (9.106207418786674, 25, 16, '1174035999361309442287540443826875/2', 64463499751784694242882909225000, (7, 2, 4, 7, {1: -6, 16: 4, 9: -4, 7: -17}, '1174035999361309442287540443826875/2', '2037669058980033592433277025845000', True)), 'bad': []}
{'ext': (2, 6), 'profiles': 94, 'min': (5.487739401003457, 20, 13, '50098062840536236640400', 9129089262397479870600, (6, 2, 3, 10, {1: -9, 13: 3, 7: -3, 2: -18, 6: -14}, '50098062840536236640400', '116336171444690208211200', True)), 'bad': []}
{'ext': (3, 5), 'profiles': 132, 'min': (4.1866545631958, 21, 13, '13960958847213616378004592/5', 666926713750980923523360, (5, 2, 3, 4, {1: -3, 13: 3, 8: -3, 3: -9, 5: -15}, '13960958847213616378004592/5', '32918516582197146586756224/5', True)), 'bad': []}
{'ext': (2, 2, 5), 'profiles': 110, 'min': (3.0873918980427857, 13, 6, '5777488080', 1871316720, (5, 3, 2, 5, {1: -4, 6: 2, 7: -2, 2: -8, 5: -7}, '5777488080', '10890106500', True)), 'bad': []}
{'ext': (4, 4), 'profiles': 51, 'min': (2.693877551020408, 11, 5, '3528360', 1309770, (4, 3, 2, 5, {1: -4, 5: 2, 6: -2, 4: -5}, '3528360', '6403320', True)), 'bad': []}
{'ext': (2, 3, 4), 'profiles': 77, 'min': (1.9202321347291762, 13, 8, '3593362500', 1871316720, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7, 4: -5}, '3593362500', '6654375000', True)), 'bad': []}
{'ext': (2, 2, 2, 4), 'profiles': 51, 'min': (1.9667118061271147, 14, 9, '203231639520', 103335750000, (4, 2, 2, 7, {1: -6, 9: 2, 5: -2, 2: -12, 4: -10}, '203231639520', '389627521920', True)), 'bad': []}
{'ext': (3, 3, 3), 'profiles': 30, 'min': (1.3450911228689006, 11, 7, '1761760', 1309770, (3, 2, 3, 10, {1: -9, 7: 3, 4: -3, 3: -5}, '1761760', '2928926', True)), 'bad': []}
{'ext': (2, 2, 3, 3), 'profiles': 30, 'min': (1.3654984069185252, 13, 8, '2555280000', 1871316720, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7}, '2555280000', '4791150000', True)), 'bad': []}
{'ext': (2, 2, 2, 2, 3), 'profiles': 30, 'min': (1.1265361857077834, 13, 8, '2108106000', 1871316720, (3, 2, 3, 12, {1: -11, 8: 3, 5: -3, 2: -9, 3: -7}, '2108106000', '3832920000', True)), 'bad': []}
residual [(23, 10, (7,), 'class'), (29, 18, (7,), 'class'), (13, 6, (3, 5), 'class'), (19, 6, (3, 5), 'class'), (19, 8, (3, 5), 'bothinverse'), (19, 11, (3, 5), 'bothinverse'), (23, 14, (3, 5), 'class'), (23, 17, (3, 5), 'class'), (29, 23, (3, 5), 'class'), (17, 11, (2, 2, 5), 'class'), (11, 5, (2, 3, 4), 'class'), (17, 7, (2, 3, 4), 'bothinverse'), (17, 10, (2, 3, 4), 'bothinverse')]
[
  {
    "ext": [
      7
    ],
    "profiles": 174,
    "min": [
      9.106207418786674,
      25,
      16,
      "1174035999361309442287540443826875/2",
      64463499751784694242882909225000,
      [
        7,
        2,
        4,
        7,
        {
          "1": -6,
          "16": 4,
          "9": -4,
          "7": -17
        },
        "1174035999361309442287540443826875/2",
        "2037669058980033592433277025845000",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      6
    ],
    "profiles": 94,
    "min": [
      5.487739401003457,
      20,
      13,
      "50098062840536236640400",
      9129089262397479870600,
      [
        6,
        2,
        3,
        10,
        {
          "1": -9,
          "13": 3,
          "7": -3,
          "2": -18,
          "6": -14
        },
        "50098062840536236640400",
        "116336171444690208211200",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      5
    ],
    "profiles": 132,
    "min": [
      4.1866545631958,
      21,
      13,
      "13960958847213616378004592/5",
      666926713750980923523360,
      [
        5,
        2,
        3,
        4,
        {
          "1": -3,
          "13": 3,
          "8": -3,
          "3": -9,
          "5": -15
        },
        "13960958847213616378004592/5",
        "32918516582197146586756224/5",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      5
    ],
    "profiles": 110,
    "min": [
      3.0873918980427857,
      13,
      6,
      "5777488080",
      1871316720,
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
        "5777488080",
        "10890106500",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      4,
      4
    ],
    "profiles": 51,
    "min": [
      2.693877551020408,
      11,
      5,
      "3528360",
      1309770,
      [
        4,
        3,
        2,
        5,
        {
          "1": -4,
          "5": 2,
          "6": -2,
          "4": -5
        },
        "3528360",
        "6403320",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      3,
      4
    ],
    "profiles": 77,
    "min": [
      1.9202321347291762,
      13,
      8,
      "3593362500",
      1871316720,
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
        "3593362500",
        "6654375000",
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
      4
    ],
    "profiles": 51,
    "min": [
      1.9667118061271147,
      14,
      9,
      "203231639520",
      103335750000,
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
        "203231639520",
        "389627521920",
        true
      ]
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      3,
      3
    ],
    "profiles": 30,
    "min": [
      1.3450911228689006,
      11,
      7,
      "1761760",
      1309770,
      [
        3,
        2,
        3,
        10,
        {
          "1": -9,
          "7": 3,
          "4": -3,
          "3": -5
        },
        "1761760",
        "2928926",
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
      3
    ],
    "profiles": 30,
    "min": [
      1.3654984069185252,
      13,
      8,
      "2555280000",
      1871316720,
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
        "2555280000",
        "4791150000",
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
      3
    ],
    "profiles": 30,
    "min": [
      1.1265361857077834,
      13,
      8,
      "2108106000",
      1871316720,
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
        "2108106000",
        "3832920000",
        true
      ]
    ],
    "bad": []
  }
]

```

### `math-radio-six-slack-near/residual_log.txt`

```text
{'D': 11, 'a': 5, 'ext': (2, 3, 4), 'strong': [1, 6], 'path': '6952176/5', 'pure': '2439360', 'ref': 1309770, 'ratio': 1.0615873015873016, 'marked_options_checked': 1, 'compressed_cycles': 3745, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 13, 'a': 6, 'ext': (3, 5), 'strong': [1, 7], 'path': '11308740625/3', 'pure': '7024062500', 'ref': 1871316720, 'ratio': 2.0143998971661694, 'marked_options_checked': 1, 'compressed_cycles': 628, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 17, 'a': 6, 'ext': (2, 2, 5), 'strong': [1, 6], 'path': '106284083149956096/5', 'pure': '200149102236194496/5', 'ref': 17653895252465472, 'ratio': 1.2040864821049948, 'marked_options_checked': 1, 'compressed_cycles': 3200, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 17, 'a': 7, 'ext': (2, 3, 4), 'strong': [1], 'path': '17986497476003100', 'pure': '34464450002405940', 'ref': 17653895252465472, 'ratio': 1.018840160700012, 'marked_options_checked': 173, 'compressed_cycles': 6325, 'min_paid_even_slope': '1', 'marks': {'10': [11, '0', '17/2', {'1': '5', '2': '3/2', '3': '13/2', '4': '3', '7': '1', '10': '-1'}], '7': [3, '0', '17/3', {'1': '2/3', '2': '4/3', '3': '2', '4': '8/3', '7': '-1', '10': '1'}]}}
{'D': 19, 'a': 6, 'ext': (3, 5), 'strong': [1, 13], 'path': '903136620270938842250/3', 'pure': '1735898958442843489000/3', 'ref': 89700317382812500000, 'ratio': 3.356125695804911, 'marked_options_checked': 1, 'compressed_cycles': 628, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 19, 'a': 8, 'ext': (3, 5), 'strong': [1], 'path': '118628215527480074955', 'pure': '221678988611957715825', 'ref': 89700317382812500000, 'ratio': 1.322494936346908, 'marked_options_checked': 96, 'compressed_cycles': 628, 'min_paid_even_slope': '1', 'marks': {'11': [6, '0', '19/2', {'1': '5/2', '3': '15/2', '5': '3', '8': '1', '11': '-1'}]}}
{'D': 23, 'a': 6, 'ext': (3, 5), 'strong': [1, 6], 'path': '141914537062948637050781250000/17', 'pure': '266303140920047963671875000000/17', 'ref': 5637453987989925452579363982, 'ratio': 1.480795047314584, 'marked_options_checked': 1, 'compressed_cycles': 628, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 23, 'a': 9, 'ext': (3, 5), 'strong': [1, 9], 'path': '69639759566698933300781250000/7', 'pure': '18802735083008711991210937500', 'ref': 5637453987989925452579363982, 'ratio': 1.7647216460039281, 'marked_options_checked': 1, 'compressed_cycles': 628, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 23, 'a': 10, 'ext': (7,), 'strong': [1, 13], 'path': '228150094769002630415039062500/7', 'pure': '424125176173145915515136718750/7', 'ref': 5637453987989925452579363982, 'ratio': 5.781487662821229, 'marked_options_checked': 1, 'compressed_cycles': 75, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 29, 'a': 6, 'ext': (3, 5), 'strong': [1, 6], 'path': '425868003675678472996027595398472777908860/23', 'pure': '4035237603659415764907814722113321282627328/115', 'ref': 15776340710477430230087928771972656250000, 'ratio': 1.1736562045414756, 'marked_options_checked': 1, 'compressed_cycles': 628, 'min_paid_even_slope': '1', 'marks': {}}
{'D': 29, 'a': 11, 'ext': (7,), 'strong': [1, 11], 'path': '356894739979832505916781155917292462411860/7', 'pure': '949800517688263927036595011715375101579950/7', 'ref': 15776340710477430230087928771972656250000, 'ratio': 3.2317356597402527, 'marked_options_checked': 1, 'compressed_cycles': 75, 'min_paid_even_slope': '1', 'marks': {}}
[
  {
    "D": 11,
    "a": 5,
    "ext": [
      2,
      3,
      4
    ],
    "strong": [
      1,
      6
    ],
    "path": "6952176/5",
    "pure": "2439360",
    "ref": 1309770,
    "ratio": 1.0615873015873016,
    "marked_options_checked": 1,
    "compressed_cycles": 3745,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 13,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "strong": [
      1,
      7
    ],
    "path": "11308740625/3",
    "pure": "7024062500",
    "ref": 1871316720,
    "ratio": 2.0143998971661694,
    "marked_options_checked": 1,
    "compressed_cycles": 628,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 17,
    "a": 6,
    "ext": [
      2,
      2,
      5
    ],
    "strong": [
      1,
      6
    ],
    "path": "106284083149956096/5",
    "pure": "200149102236194496/5",
    "ref": 17653895252465472,
    "ratio": 1.2040864821049948,
    "marked_options_checked": 1,
    "compressed_cycles": 3200,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 17,
    "a": 7,
    "ext": [
      2,
      3,
      4
    ],
    "strong": [
      1
    ],
    "path": "17986497476003100",
    "pure": "34464450002405940",
    "ref": 17653895252465472,
    "ratio": 1.018840160700012,
    "marked_options_checked": 173,
    "compressed_cycles": 6325,
    "min_paid_even_slope": "1",
    "marks": {
      "10": [
        11,
        "0",
        "17/2",
        {
          "1": "5",
          "2": "3/2",
          "3": "13/2",
          "4": "3",
          "7": "1",
          "10": "-1"
        }
      ],
      "7": [
        3,
        "0",
        "17/3",
        {
          "1": "2/3",
          "2": "4/3",
          "3": "2",
          "4": "8/3",
          "7": "-1",
          "10": "1"
        }
      ]
    }
  },
  {
    "D": 19,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "strong": [
      1,
      13
    ],
    "path": "903136620270938842250/3",
    "pure": "1735898958442843489000/3",
    "ref": 89700317382812500000,
    "ratio": 3.356125695804911,
    "marked_options_checked": 1,
    "compressed_cycles": 628,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 19,
    "a": 8,
    "ext": [
      3,
      5
    ],
    "strong": [
      1
    ],
    "path": "118628215527480074955",
    "pure": "221678988611957715825",
    "ref": 89700317382812500000,
    "ratio": 1.322494936346908,
    "marked_options_checked": 96,
    "compressed_cycles": 628,
    "min_paid_even_slope": "1",
    "marks": {
      "11": [
        6,
        "0",
        "19/2",
        {
          "1": "5/2",
          "3": "15/2",
          "5": "3",
          "8": "1",
          "11": "-1"
        }
      ]
    }
  },
  {
    "D": 23,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "strong": [
      1,
      6
    ],
    "path": "141914537062948637050781250000/17",
    "pure": "266303140920047963671875000000/17",
    "ref": 5637453987989925452579363982,
    "ratio": 1.480795047314584,
    "marked_options_checked": 1,
    "compressed_cycles": 628,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 23,
    "a": 9,
    "ext": [
      3,
      5
    ],
    "strong": [
      1,
      9
    ],
    "path": "69639759566698933300781250000/7",
    "pure": "18802735083008711991210937500",
    "ref": 5637453987989925452579363982,
    "ratio": 1.7647216460039281,
    "marked_options_checked": 1,
    "compressed_cycles": 628,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 23,
    "a": 10,
    "ext": [
      7
    ],
    "strong": [
      1,
      13
    ],
    "path": "228150094769002630415039062500/7",
    "pure": "424125176173145915515136718750/7",
    "ref": 5637453987989925452579363982,
    "ratio": 5.781487662821229,
    "marked_options_checked": 1,
    "compressed_cycles": 75,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 29,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "strong": [
      1,
      6
    ],
    "path": "425868003675678472996027595398472777908860/23",
    "pure": "4035237603659415764907814722113321282627328/115",
    "ref": 15776340710477430230087928771972656250000,
    "ratio": 1.1736562045414756,
    "marked_options_checked": 1,
    "compressed_cycles": 628,
    "min_paid_even_slope": "1",
    "marks": {}
  },
  {
    "D": 29,
    "a": 11,
    "ext": [
      7
    ],
    "strong": [
      1,
      11
    ],
    "path": "356894739979832505916781155917292462411860/7",
    "pure": "949800517688263927036595011715375101579950/7",
    "ref": 15776340710477430230087928771972656250000,
    "ratio": 3.2317356597402527,
    "marked_options_checked": 1,
    "compressed_cycles": 75,
    "min_paid_even_slope": "1",
    "marks": {}
  }
]

```

### `math-radio-six-slack-near/residual_replay_log.json`

```text
[
  {
    "D": 11,
    "a": 5,
    "ext": [
      2,
      3,
      4
    ],
    "path": "6952176/5",
    "pure": "2439360",
    "even_cycle_endpoint_states": 416,
    "min_even_slope": "1"
  },
  {
    "D": 13,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "path": "11308740625/3",
    "pure": "7024062500",
    "even_cycle_endpoint_states": 336,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "a": 6,
    "ext": [
      2,
      2,
      5
    ],
    "path": "106284083149956096/5",
    "pure": "200149102236194496/5",
    "even_cycle_endpoint_states": 914,
    "min_even_slope": "1"
  },
  {
    "D": 17,
    "a": 7,
    "ext": [
      2,
      3,
      4
    ],
    "path": "17986497476003100",
    "pure": "34464450002405940",
    "even_cycle_endpoint_states": 1472,
    "min_even_slope": "1"
  },
  {
    "D": 19,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "path": "903136620270938842250/3",
    "pure": "1735898958442843489000/3",
    "even_cycle_endpoint_states": 720,
    "min_even_slope": "1"
  },
  {
    "D": 19,
    "a": 8,
    "ext": [
      3,
      5
    ],
    "path": "118628215527480074955",
    "pure": "221678988611957715825",
    "even_cycle_endpoint_states": 720,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "path": "141914537062948637050781250000/17",
    "pure": "266303140920047963671875000000/17",
    "even_cycle_endpoint_states": 976,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "a": 9,
    "ext": [
      3,
      5
    ],
    "path": "69639759566698933300781250000/7",
    "pure": "18802735083008711991210937500",
    "even_cycle_endpoint_states": 976,
    "min_even_slope": "1"
  },
  {
    "D": 23,
    "a": 10,
    "ext": [
      7
    ],
    "path": "228150094769002630415039062500/7",
    "pure": "424125176173145915515136718750/7",
    "even_cycle_endpoint_states": 354,
    "min_even_slope": "1"
  },
  {
    "D": 29,
    "a": 6,
    "ext": [
      3,
      5
    ],
    "path": "425868003675678472996027595398472777908860/23",
    "pure": "4035237603659415764907814722113321282627328/115",
    "even_cycle_endpoint_states": 1360,
    "min_even_slope": "1"
  },
  {
    "D": 29,
    "a": 11,
    "ext": [
      7
    ],
    "path": "356894739979832505916781155917292462411860/7",
    "pure": "949800517688263927036595011715375101579950/7",
    "even_cycle_endpoint_states": 486,
    "min_even_slope": "1"
  }
]

```
