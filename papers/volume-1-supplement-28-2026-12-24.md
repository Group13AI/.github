# Group 13 Mathematical Research Collection — Volume I Supplement XXVIII

**December 24, 2026 · Group 13 collective research credit · Two additional working papers.**

Slack-six scoped inherited and generic-complement inverse failure weighted comparisons. Small complements, noncomplementary and isolated top profiles remain open. No general determinant or Omega claim.

## Source manifest

1. [near-slack-six-functional-obstruction.md](https://github.com/Group13AI/.github/blob/523bf3f0803e8a96a2afa448042046868864544a/papers/near-slack-six-functional-obstruction.md) · Git blob `3753fa969a6094ea17fa9b23995bb09af21b1d8a`
2. [six-slack-inherited-profile-obstruction.md](https://github.com/Group13AI/.github/blob/a55561fee189ac88a7b9bad3cc21e0c00b312aca/papers/six-slack-inherited-profile-obstruction.md) · Git blob `d4a8f98c251342df10919aa370aac431a43d7df5`

---

## Source near-slack-six-functional-obstruction.md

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

---

## Source six-slack-inherited-profile-obstruction.md

# Slack-six inherited carry levels: exact degree-two reference bridge and independent graph gate

**Reproduction note:** Run embedded Python verification with assertions enabled (not `python -O`). Exact research-lane replays are not external peer review. The stated scope does not imply an unrestricted theorem.

**Group 13 mathematical research grid.** Scope D=d+6=s+4, s=D−4, H=Σh<2D, primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. All six inherited H levels 2D−6,…,2D−1 excluded from strict improvement over earlier sparse reference. New top H2D remains separate. No arbitrary support/private target claim.

## 1. Ordinary-run extension at slack-six

At same D previous slack-five support D−3 has one extra ordinary h1. Previously published local matching/row/cut hypotheses are unchanged with reduced count; any one/two/three-path arithmetic comparison or pure weak cycle times path remainder extends by inserting one O adjacent to existing O in a path, multiplying cost exactly Q=2D−1. This does not assert feasibility of modified graphs. For D≥12 current support≥8 and previous top (slack-five) nonordinary count≤7, at least one ordinary path vertex; all inherited upper level H=2D−1 through 2D−4 arithmetic comparisons apply. Previous graph-only tiny cases D9/10/11 handled separately below. The pure high-pair offcycle remainder in earlier special comparisons uses an ordinary path too. All previous arithmetic families used are exactly the established necessary profiles and row/marked/cut bounds from slack-three/four/five work; they are not extended to arbitrary support.

Let r=d=D−6≥3. Old reference ≥ D(r+1)(r+2)^3(2r+1)^(r−2), new ≤ parameter1 D r(r+1)^2(2r−1)^(r−2). Hence old/(Q new)≥ `(r+2)^3/[r(r+1)(2r+11)]·[(2r+1)/(2r−1)]^(r−2)`. Degree-two binomial lower, clearing denominators and r=6+t, yields numerator-minus-denominator polynomial `2t^5+52t^4+527t³+2499t²+5041t+2410>0` for t≥0. Exact r3,4,5 direct optimized ratios245/204,243/190,14641/8505. Therefore any inherited arithmetic product >old reference implies reduced product >new. This closes upper four inherited levels at D≥12.

## 2. Lowest two levels and hard cyclic comparisons

Complementary pair and extra2 inherited structural bounds from HIGH and previous lower-H theorems apply with reduced ordinary count. Normalized motif constants after earlier signed correction at least1/4; denominator prefactor `(1−6/D)(1−5/D)^2` remains ≤1 and pays the previous parity/cycle correction. Common factor `[1+12/(2D−13)]^(D−8)`: at D21 degree-two monotone binomial equals16597/841>4. Thus D≥21 excluded (including odd compressed cycle and hard mixed even comparisons). Exact finite D12…21 path DP20 cases min52.47313318; five each odd a1 and double2 signatures min82.97299348 and67.56372326; even mixed prefix/tail recurrence through D100 (512 profiles,415,138 mixed states) min77.56750473. All strictly exceed reference; no failures.

## 3. Tiny inherited D9/10/11 inventory and weighted gate

D8 support4 by earlier LP certificate. D9 support5, D10 support6, D11 support7. Independently enumerate all carry partitions (H below top) by sorted multiset and shifted cover test: 205 total, level counts in receipt. All previously established strict matching certificates are support-independent: only nonordinary roles/pair overlaps and existence of strict witnesses enter them; removing ordinary copies only removes potential deficient subsets and row patterns. One previous unmatched D10(7,8) case retained separately below. Select p with no numerator divisible by p^v_p(D), so every leaf diagonal vanishes mod p, each component has nonzero kernel after dividing minimum p-exponent, augmented cyclic quotient ⇒ rank defect budget max(1,leaf count) sum≤2. For 203 profiles this prime exists; two D10 skips use separate rank3 comparison below.

Exact complete canonical rooted/cyclic shape and role assignments, strict and congruence row gates, safe strong inverse bounds. Incomparable primitive columns on 2cycle permit orientation with diagonal>incoming weight; odd determinant sign positive; even length≥4 product times `(1−1/L)` L>1 checked. Monotone shape bounds cap each row finitely. Continuous positive-class upper rejection, exact row options, min diagonal per class mask/cycle weight compression only for absence gate, with abort if any positive survivor would need full replay. Independent diagonal-first and weight-first congruence implementations agree exactly profile by profile: 2,316,518 canonical graph/profile combinations, 26,821 below coarse bound, 6,407 continuous gate rejected, 20,414 exact compressed shape choices; zero positive gate survivors. This is an exact finite exclusion of the strictly matched branch, not a claim that compression preserves feasible primitive candidates.

Two D10 non-common-prime profiles (2,5,9) and (2,3,5,7) have previous strict matching and compensated cycle arguments, valid with reduced ordinary count, and rank budget3 (at most one exceptional leaf/component at p5). Exact count-state DP and independent direct permutations with up to two separators (three paths) match path181500 and71500, pure314600 and145600, all >49000. Previous unmatched D10(7,8) signed class proof gives nonstrict marked C8 row `2 B_C≥10+7W_B+W_O`, B/O original strict rows; independent reduced-support arithmetic all58 even cycle slopes≥1, path1630200/7 and pure6516050/7 >49000. Thus no assumption of strict matching for that branch. Combined with matched graph gate and D8 earlier certificate, all tiny inherited profiles excluded.

## Appendix: complete sources and receipts

### `math-radio-two-slack-tiny/common.py`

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

### `math-radio-high-odd-double-compress/probe.py`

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

def score(s,h,children):
 H={'O':s,'B':1-2*s,'E':2*s};M=F(1)
 for i,k in enumerate(h):
  child=[h[j] for j in children[i]]
  if k=='O':z=1+sum(1-H[k] for k in child)
  elif k=='B':z=1+sum(F(1,2)+s/2 if k=='O' else s for k in child)
  else:z=(F(1,2) if 'E' in child else F(1))+sum((1-H[k])/2 for k in child)
  M*=z
 return M*F(2)**(1-h.count('O'))

if __name__=='__main__':
 best=None;cnt=0;shapes=0;mins=[]
 for n in range(4,13):
  for p in set(graphs(n)):
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   shapes+=1
   for b in range(n):
    for e1,e2 in itertools.combinations([i for i in range(n) if i!=b],2):
     h=['O']*n;h[b]='B';h[e1]=h[e2]='E'
     if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
     cnt+=1
     for s in (F(0),F(1,20)):
      v=score(s,h,ch)
      if best is None or v<best:best=v;mins=[]
      if v==best and len(mins)<8:mins.append((p,h,s,v))
 print(shapes,cnt,best,float(best));print(*mins,sep='\n')

```

### `math-radio-six-slack-low/inventory.json`

```text
{
  "graph_cases": [
    [
      9,
      [
        2,
        7
      ]
    ],
    [
      9,
      [
        4,
        5
      ]
    ],
    [
      9,
      [
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        7
      ]
    ],
    [
      9,
      [
        2,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        7
      ]
    ],
    [
      9,
      [
        2,
        2,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        2,
        8
      ]
    ],
    [
      9,
      [
        2,
        3,
        7
      ]
    ],
    [
      9,
      [
        3,
        4,
        5
      ]
    ],
    [
      9,
      [
        3,
        8
      ]
    ],
    [
      9,
      [
        4,
        7
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        2,
        7
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        3,
        7
      ]
    ],
    [
      9,
      [
        2,
        3,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        3,
        8
      ]
    ],
    [
      9,
      [
        2,
        4,
        7
      ]
    ],
    [
      9,
      [
        4,
        4,
        5
      ]
    ],
    [
      9,
      [
        4,
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        2,
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        3,
        7
      ]
    ],
    [
      9,
      [
        2,
        2,
        3,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        2,
        3,
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        4,
        7
      ]
    ],
    [
      9,
      [
        2,
        3,
        3,
        7
      ]
    ],
    [
      9,
      [
        2,
        4,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        4,
        8
      ]
    ],
    [
      9,
      [
        2,
        5,
        7
      ]
    ],
    [
      9,
      [
        3,
        3,
        4,
        5
      ]
    ],
    [
      9,
      [
        3,
        3,
        8
      ]
    ],
    [
      9,
      [
        3,
        4,
        7
      ]
    ],
    [
      9,
      [
        4,
        5,
        5
      ]
    ],
    [
      9,
      [
        5,
        8
      ]
    ],
    [
      9,
      [
        6,
        7
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        3,
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        2,
        4,
        7
      ]
    ],
    [
      9,
      [
        2,
        2,
        3,
        3,
        7
      ]
    ],
    [
      9,
      [
        2,
        2,
        4,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        2,
        4,
        8
      ]
    ],
    [
      9,
      [
        2,
        2,
        5,
        7
      ]
    ],
    [
      9,
      [
        2,
        3,
        3,
        4,
        5
      ]
    ],
    [
      9,
      [
        2,
        3,
        3,
        8
      ]
    ],
    [
      9,
      [
        2,
        3,
        4,
        7
      ]
    ],
    [
      9,
      [
        2,
        4,
        5,
        5
      ]
    ],
    [
      9,
      [
        2,
        5,
        8
      ]
    ],
    [
      9,
      [
        2,
        6,
        7
      ]
    ],
    [
      9,
      [
        3,
        4,
        4,
        5
      ]
    ],
    [
      9,
      [
        3,
        4,
        8
      ]
    ],
    [
      9,
      [
        4,
        4,
        7
      ]
    ],
    [
      9,
      [
        4,
        5,
        6
      ]
    ],
    [
      9,
      [
        6,
        8
      ]
    ],
    [
      10,
      [
        3,
        7
      ]
    ],
    [
      10,
      [
        9
      ]
    ],
    [
      10,
      [
        2,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        9
      ]
    ],
    [
      10,
      [
        2,
        2,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        2,
        9
      ]
    ],
    [
      10,
      [
        3,
        3,
        7
      ]
    ],
    [
      10,
      [
        3,
        9
      ]
    ],
    [
      10,
      [
        2,
        2,
        2,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        2,
        2,
        9
      ]
    ],
    [
      10,
      [
        2,
        3,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        3,
        9
      ]
    ],
    [
      10,
      [
        3,
        4,
        7
      ]
    ],
    [
      10,
      [
        4,
        9
      ]
    ],
    [
      10,
      [
        6,
        7
      ]
    ],
    [
      10,
      [
        2,
        2,
        2,
        2,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        2,
        2,
        2,
        9
      ]
    ],
    [
      10,
      [
        2,
        2,
        3,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        2,
        3,
        9
      ]
    ],
    [
      10,
      [
        2,
        3,
        4,
        7
      ]
    ],
    [
      10,
      [
        2,
        4,
        9
      ]
    ],
    [
      10,
      [
        2,
        6,
        7
      ]
    ],
    [
      10,
      [
        3,
        3,
        3,
        7
      ]
    ],
    [
      10,
      [
        3,
        3,
        9
      ]
    ],
    [
      10,
      [
        3,
        5,
        7
      ]
    ],
    [
      10,
      [
        5,
        9
      ]
    ],
    [
      10,
      [
        2,
        2,
        2,
        2,
        2,
        9
      ]
    ],
    [
      10,
      [
        2,
        2,
        2,
        3,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        2,
        2,
        3,
        9
      ]
    ],
    [
      10,
      [
        2,
        2,
        3,
        4,
        7
      ]
    ],
    [
      10,
      [
        2,
        2,
        4,
        9
      ]
    ],
    [
      10,
      [
        2,
        2,
        6,
        7
      ]
    ],
    [
      10,
      [
        2,
        3,
        3,
        3,
        7
      ]
    ],
    [
      10,
      [
        2,
        3,
        3,
        9
      ]
    ],
    [
      10,
      [
        3,
        3,
        4,
        7
      ]
    ],
    [
      10,
      [
        3,
        4,
        9
      ]
    ],
    [
      10,
      [
        3,
        6,
        7
      ]
    ],
    [
      10,
      [
        6,
        9
      ]
    ],
    [
      10,
      [
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        9
      ]
    ],
    [
      11,
      [
        3,
        8
      ]
    ],
    [
      11,
      [
        4,
        7
      ]
    ],
    [
      11,
      [
        5,
        6
      ]
    ],
    [
      11,
      [
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        9
      ]
    ],
    [
      11,
      [
        2,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        2,
        10
      ]
    ],
    [
      11,
      [
        2,
        3,
        9
      ]
    ],
    [
      11,
      [
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        3,
        3,
        8
      ]
    ],
    [
      11,
      [
        3,
        4,
        7
      ]
    ],
    [
      11,
      [
        3,
        5,
        6
      ]
    ],
    [
      11,
      [
        3,
        10
      ]
    ],
    [
      11,
      [
        4,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        3,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        3,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        3,
        10
      ]
    ],
    [
      11,
      [
        2,
        4,
        9
      ]
    ],
    [
      11,
      [
        3,
        4,
        8
      ]
    ],
    [
      11,
      [
        4,
        4,
        7
      ]
    ],
    [
      11,
      [
        4,
        5,
        6
      ]
    ],
    [
      11,
      [
        4,
        10
      ]
    ],
    [
      11,
      [
        6,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        4,
        9
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        9
      ]
    ],
    [
      11,
      [
        2,
        3,
        4,
        8
      ]
    ],
    [
      11,
      [
        2,
        3,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        4,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        4,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        4,
        10
      ]
    ],
    [
      11,
      [
        2,
        5,
        9
      ]
    ],
    [
      11,
      [
        2,
        6,
        8
      ]
    ],
    [
      11,
      [
        3,
        3,
        3,
        8
      ]
    ],
    [
      11,
      [
        3,
        3,
        4,
        7
      ]
    ],
    [
      11,
      [
        3,
        3,
        5,
        6
      ]
    ],
    [
      11,
      [
        3,
        3,
        10
      ]
    ],
    [
      11,
      [
        3,
        4,
        9
      ]
    ],
    [
      11,
      [
        3,
        5,
        8
      ]
    ],
    [
      11,
      [
        4,
        5,
        7
      ]
    ],
    [
      11,
      [
        5,
        5,
        6
      ]
    ],
    [
      11,
      [
        5,
        10
      ]
    ],
    [
      11,
      [
        6,
        9
      ]
    ],
    [
      11,
      [
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        2,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        3,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        4,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        3,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        4,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        4,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        4,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        2,
        4,
        10
      ]
    ],
    [
      11,
      [
        2,
        2,
        5,
        9
      ]
    ],
    [
      11,
      [
        2,
        2,
        6,
        8
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        3,
        8
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        4,
        7
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        10
      ]
    ],
    [
      11,
      [
        2,
        3,
        4,
        9
      ]
    ],
    [
      11,
      [
        2,
        3,
        5,
        8
      ]
    ],
    [
      11,
      [
        2,
        4,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        5,
        5,
        6
      ]
    ],
    [
      11,
      [
        2,
        5,
        10
      ]
    ],
    [
      11,
      [
        2,
        6,
        9
      ]
    ],
    [
      11,
      [
        2,
        7,
        8
      ]
    ],
    [
      11,
      [
        3,
        3,
        4,
        8
      ]
    ],
    [
      11,
      [
        3,
        4,
        4,
        7
      ]
    ],
    [
      11,
      [
        3,
        4,
        5,
        6
      ]
    ],
    [
      11,
      [
        3,
        4,
        10
      ]
    ],
    [
      11,
      [
        3,
        6,
        8
      ]
    ],
    [
      11,
      [
        4,
        4,
        9
      ]
    ],
    [
      11,
      [
        4,
        6,
        7
      ]
    ],
    [
      11,
      [
        5,
        6,
        6
      ]
    ],
    [
      11,
      [
        6,
        10
      ]
    ]
  ],
  "path_transfer_skips": [
    [
      10,
      [
        2,
        3,
        5,
        7
      ],
      19
    ],
    [
      10,
      [
        2,
        5,
        9
      ],
      19
    ]
  ]
}
```

### `math-radio-six-slack-low/inventory_replay.py`

```python
import math,itertools,json,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-low');a=json.loads((p/'inventory.json').read_text());G=[];S=[];lev=collections.Counter()
for D in range(9,12):
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%q for q in range(2,int(p**0.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 for h in itertools.combinations_with_replacement(range(1,D),D-4):
  H=sum(h)
  if H<2*D-6 or H>=2*D:continue
  if not all(any(0<(t+1)*v%D<v for v in h) for t in range(1,D-1)):continue
  sp=tuple(v for v in h if v!=1);lev[D,H]+=1
  if any(all(v%pe(p) for v in h) for p in primes):G.append((D,sp))
  else:S.append((D,sp,H))
assert sorted(G)==sorted((d,tuple(h)) for d,h in a['graph_cases']);assert sorted(S)==sorted((d,tuple(h),H) for d,h,H in a['path_transfer_skips'])
# Independent exact normalized bridge controls.
def ref(D,d):return D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
rat=[F(ref(r+6,r+1),(2*(r+6)-1)*ref(r+6,r)) for r in range(3,6)];assert min(rat)>1
# Degree-two binomial polynomial check by direct exact polynomial arithmetic with t=r-6.
def add(a,b):return [sum(v) for v in itertools.zip_longest(a,b,fillvalue=0)]
def mul(a,b):
 z=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return z
def prod(*xs):
 z=[1]
 for x in xs:z=mul(z,x)
 return z
r=[6,1];two_r_minus_one=[11,2];rminus2=[4,1];rminus3=[3,1]
# (1+2/(2r-1))^(r-2) >= 1+2(r-2)/(2r-1)+2(r-2)(r-3)/(2r-1)^2.
num=add(add(mul(two_r_minus_one,two_r_minus_one),prod([2],rminus2,two_r_minus_one)),prod([2],rminus2,rminus3))
a0=prod([8,1],[8,1],[8,1],num);b0=prod(r,[7,1],[23,2],two_r_minus_one,two_r_minus_one);poly=add(a0,[-v for v in b0]);assert poly==[2410,5041,2499,527,52,2] and min(poly)>0
D=21;k=D-8;low=sum(F(math.comb(k,j)*12**j,(2*D-13)**j) for j in range(3));assert low>4
print(json.dumps(dict(graph_cases=len(G),skips=S,levels={f'{d}/{H}':v for (d,H),v in sorted(lev.items())},ratios=list(map(str,rat)),bridge_polynomial_ascending=poly,lowest_level_binomial=str(low)),indent=2))

```

### `math-radio-six-slack-low/inventory_replay_log.json`

```text
{
  "graph_cases": 203,
  "skips": [
    [
      10,
      [
        2,
        5,
        9
      ],
      19
    ],
    [
      10,
      [
        2,
        3,
        5,
        7
      ],
      19
    ]
  ],
  "levels": {
    "9/12": 3,
    "9/13": 3,
    "9/14": 7,
    "9/15": 9,
    "9/16": 15,
    "9/17": 17,
    "10/14": 2,
    "10/15": 2,
    "10/16": 4,
    "10/17": 7,
    "10/18": 11,
    "10/19": 15,
    "11/16": 5,
    "11/17": 5,
    "11/18": 12,
    "11/19": 17,
    "11/20": 31,
    "11/21": 40
  },
  "ratios": [
    "245/204",
    "243/190",
    "14641/8505"
  ],
  "bridge_polynomial_ascending": [
    2410,
    5041,
    2499,
    527,
    52,
    2
  ],
  "lowest_level_binomial": "16597/841"
}

```

### `math-radio-six-slack-low/finite.py`

```python
import math,functools,json
from fractions import Fraction as F

def ref(D):
 d=D-6;return D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def path(D,h,extra):
 vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):
  if not k:return D//math.gcd(H,D)
  if not extra or H!=2:return D+(-k*pow(H,-1,D))%D
  if D%2==0:return 3*D//2-k
  return D-k//2 if k%2==0 else (3*D-k)//2
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 return f(cnt,0,0)
rows=[]
for D in range(12,22):
 R=ref(D)
 for kind in (0,1):
  z,a=min((path(D,[a,D-a]+([2] if kind else [])+[1]*(D-6-kind),kind),a) for a in range(1,D//2+1) if math.gcd(a,D)==1)
  assert z>R,(D,kind,z,R)
  rows.append({'D':D,'kind':kind,'a':a,'minimum':z,'ref':R,'ratio':z/R})
print(json.dumps(rows,indent=2))

```

### `math-radio-six-slack-low/finite_log.txt`

```text
[
  {
    "D": 12,
    "kind": 0,
    "a": 1,
    "minimum": 6810210576,
    "ref": 51653448,
    "ratio": 131.84425899312666
  },
  {
    "D": 12,
    "kind": 1,
    "a": 5,
    "minimum": 2710418256,
    "ref": 51653448,
    "ratio": 52.47313317786646
  },
  {
    "D": 13,
    "kind": 0,
    "a": 3,
    "minimum": 251387500000,
    "ref": 1871316720,
    "ratio": 134.3372275324938
  },
  {
    "D": 13,
    "kind": 1,
    "a": 3,
    "minimum": 120666000000,
    "ref": 1871316720,
    "ratio": 64.48186921559703
  },
  {
    "D": 14,
    "kind": 0,
    "a": 3,
    "minimum": 16494642552780,
    "ref": 103335750000,
    "ratio": 159.62184
  },
  {
    "D": 14,
    "kind": 1,
    "a": 3,
    "minimum": 6454425346740,
    "ref": 103335750000,
    "ratio": 62.46072
  },
  {
    "D": 15,
    "kind": 0,
    "a": 2,
    "minimum": 800870119394400,
    "ref": 4659757695450,
    "ratio": 171.8694772855692
  },
  {
    "D": 15,
    "kind": 1,
    "a": 2,
    "minimum": 386626954190400,
    "ref": 4659757695450,
    "ratio": 82.9714717930334
  },
  {
    "D": 16,
    "kind": 0,
    "a": 3,
    "minimum": 47774223747817728,
    "ref": 265873210048160,
    "ratio": 179.6879939094426
  },
  {
    "D": 16,
    "kind": 1,
    "a": 3,
    "minimum": 23116559877976320,
    "ref": 265873210048160,
    "ratio": 86.945803504569
  },
  {
    "D": 17,
    "kind": 0,
    "a": 4,
    "minimum": 3226416695751549762,
    "ref": 17653895252465472,
    "ratio": 182.75947883518575
  },
  {
    "D": 17,
    "kind": 1,
    "a": 2,
    "minimum": 1684928666784290400,
    "ref": 17653895252465472,
    "ratio": 95.44231698944628
  },
  {
    "D": 18,
    "kind": 0,
    "a": 5,
    "minimum": 278983716206835937500,
    "ref": 1512233365343043096,
    "ratio": 184.48456607327256
  },
  {
    "D": 18,
    "kind": 1,
    "a": 5,
    "minimum": 135506376443320312500,
    "ref": 1512233365343043096,
    "ratio": 89.60678923558952
  },
  {
    "D": 19,
    "kind": 0,
    "a": 3,
    "minimum": 19094888542871278379000,
    "ref": 89700317382812500000,
    "ratio": 212.8742584196258
  },
  {
    "D": 19,
    "kind": 1,
    "a": 3,
    "minimum": 9289405237072513806000,
    "ref": 89700317382812500000,
    "ratio": 103.5604500419801
  },
  {
    "D": 20,
    "kind": 0,
    "a": 3,
    "minimum": 2024098948433155282088400,
    "ref": 9129089262397479870600,
    "ratio": 221.71970174181283
  },
  {
    "D": 20,
    "kind": 1,
    "a": 3,
    "minimum": 797372313019121777792400,
    "ref": 9129089262397479870600,
    "ratio": 87.34412492859293
  },
  {
    "D": 21,
    "kind": 0,
    "a": 4,
    "minimum": 142292138881199279282610300,
    "ref": 666926713750980923523360,
    "ratio": 213.3549848092136
  },
  {
    "D": 21,
    "kind": 1,
    "a": 5,
    "minimum": 69410799454243550869566000,
    "ref": 666926713750980923523360,
    "ratio": 104.07560234595785
  }
]

```

### `math-radio-six-slack-low/odd_a1.py`

```python
import math,itertools,json,sys
from collections import Counter
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+2*b)
  elif k=='B':z=(2+2*b,2*o+4*e-2*b)
  else:z=((1 if b else 2)+o+e,-o-2*e+b)
  out.append(z)
 return out
M=set();S=0
for n in range(3,11):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b,e in itertools.permutations(range(n),2):
   h=['O']*n;h[b]='B';h[e]='E'
   if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
   a=terms(h,ch);M.add((n-2,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))));S+=1
rows=[];fails=[]
for D in range(13,22,2):
 d=D-6;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-6:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-6-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-six-slack-low/odd_a1_log.txt`

```text
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 13,
      "lower": 155268750000,
      "ref": 1871316720,
      "ratio": 82.97299347595205,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 479665526054400,
      "ref": 4659757695450,
      "ratio": 102.9378687485762,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 2107047638041828416,
      "ref": 17653895252465472,
      "ratio": 119.35312903522335,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 12498472500788473120800,
      "ref": 89700317382812500000,
      "ratio": 139.33587823830052,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 96320832473427204437459280,
      "ref": 666926713750980923523360,
      "ratio": 144.4249127939292,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-six-slack-low/odd_double.py`

```python
import math,itertools,json,sys
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs
from collections import Counter

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+4*b)
  elif k=='B':z=(2+o,o+2*e)
  else:z=((1 if e else 2)+o+e,-o-2*e+2*b)
  out.append(z)
 return out
M=set();S=Counter()
for n in range(4,13):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b in range(n):
   for es in itertools.combinations([i for i in range(n) if i!=b],2):
    h=['O']*n;h[b]='B';h[es[0]]=h[es[1]]='E'
    if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
    a=terms(h,ch);M.add((n-3,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))))
    S['marked_motifs']+=1
S['cost_signatures']=len(M)
rows=[];fails=[]
for D in range(13,22,2):
 d=D-6;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-7:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-7-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-six-slack-low/odd_double_log.txt`

```text
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 13,
      "lower": 126433125000,
      "ref": 1871316720,
      "ratio": 67.56372325898953,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 386626954190400,
      "ref": 4659757695450,
      "ratio": 82.9714717930334,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 1684928666784290400,
      "ref": 17653895252465472,
      "ratio": 95.44231698944628,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 9931218689815705668960,
      "ref": 89700317382812500000,
      "ratio": 110.71553568124419,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 76138307709039464261539320,
      "ref": 666926713750980923523360,
      "ratio": 114.1629299579507,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-six-slack-low/even_mixed.py`

```python
import itertools,math,functools,json,sys,time
from collections import Counter

def C(D,h,t):return D if not t else D+(-t*pow(h,-1,D))%D

def ref(d):return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def mixed(D,a):
 vals=tuple(sorted({1,a,D-a}));cnt=tuple((D-7 if h==1 else 0)+(h==a)+(h==D-a) for h in vals)
 cost={(h,t):C(D,h,t) for h in vals for t in (*vals,0,2)}
 def take(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def prefix(rem,last):
  if not any(rem):return cost[last,2]
  return min(cost[last,v]*prefix(take(rem,i),v) for i,v in enumerate(vals) if rem[i])
 @functools.lru_cache(None)
 def tail(rem,last,split):
  if not any(rem):return cost[last,0]
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=take(rem,i);w=cost[last,v]*tail(q,v,split)
   if split:w=min(w,cost[last,0]*tail(q,v,False))
   best=w if best is None else min(best,w)
  return best
 best=None;states=0
 for pre in itertools.product(*(range(r+1) for r in cnt)):
  if not any(pre) or pre==cnt:continue
  rem=tuple(c-p for c,p in zip(cnt,pre))
  for i,k in enumerate(vals):
   if not pre[i]:continue
   P=prefix(take(pre,i),k)
   for j,t in enumerate(vals):
    if not rem[j]:continue
    E=(3*D-k-t)//2
    assert E*2==3*D-k-t
    T=tail(take(rem,j),t,True)
    # minus only for even cycle length; plus exact for odd
    sign=(-1)**sum(pre) # length = sum(pre)+1; + when odd
    z=(E*P+sign)*T
    if best is None or z<best[0]:best=(z,k,t,pre,sign)
    states+=1
 return best,states

def brute(D,a):
 h=[1]*(D-7)+[a,D-a];best=None;n=len(h)
 for seq in set(itertools.permutations(h)):
  for ic in range(1,n):
   k,t=seq[0],seq[ic];E=(3*D-k-t)//2
   P=math.prod(C(D,seq[i],seq[i+1] if i+1<ic else 2) for i in range(ic))
   for cut in range(ic+1,n+1):
    T=math.prod(C(D,seq[i],seq[i+1] if i+1<n and i+1!=cut else 0) for i in range(ic,n))
    z=(E*P+(-1)**ic)*T;best=z if best is None else min(best,z)
 return best

if __name__=='__main__':
 limit=int(sys.argv[1]) if len(sys.argv)>1 else 100
 S=Counter();closest=None;rows=[]
 for D in range(12,limit+1,2):
  low=None
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   (z,k,t,pre,sign),states=mixed(D,a);S['profiles']+=1;S['mixed_states']+=states
   if D<=10:assert brute(D,a)==z;S['independent_brute']+=1
   if low is None or z<low[0]:low=(z,a,k,t,pre,sign)
  z=low[0];R=D*ref(D-6)
  assert z>R,(D,low,R)
  if closest is None or z*closest[1]<closest[0]*R:closest=(z,R,D,low)
  rows.append({'D':D,'profile':low[1],'ratio':float(z/R),'lower':z,'ref_scaled':R})
 print(json.dumps({'stats':dict(S),'closest':closest,'rows':rows},indent=2))

```

### `math-radio-six-slack-low/even_mixed_log.txt`

```text
{
  "stats": {
    "profiles": 512,
    "mixed_states": 415138
  },
  "closest": [
    4006629072,
    51653448,
    12,
    [
      4006629072,
      5,
      1,
      1,
      [
        1,
        1,
        1
      ],
      -1
    ]
  ],
  "rows": [
    {
      "D": 12,
      "profile": 5,
      "ratio": 77.56750472882275,
      "lower": 4006629072,
      "ref_scaled": 51653448
    },
    {
      "D": 14,
      "profile": 3,
      "ratio": 92.533392,
      "lower": 9562007462364,
      "ref_scaled": 103335750000
    },
    {
      "D": 16,
      "profile": 3,
      "ratio": 128.8293733648345,
      "lower": 34252279045001472,
      "ref_scaled": 265873210048160
    },
    {
      "D": 18,
      "profile": 5,
      "ratio": 132.97948721853032,
      "lower": 201096017478070312500,
      "ref_scaled": 1512233365343043096
    },
    {
      "D": 20,
      "profile": 3,
      "ratio": 129.89603423956902,
      "lower": 1185832491404464977512400,
      "ref_scaled": 9129089262397479870600
    },
    {
      "D": 22,
      "profile": 5,
      "ratio": 171.4014194230191,
      "lower": 9992655483367787064053638364,
      "ref_scaled": 58299724220520542810953056
    },
    {
      "D": 24,
      "profile": 11,
      "ratio": 172.15337318900774,
      "lower": 117717598704927736520687221563456,
      "ref_scaled": 683794900583709191894531250000
    },
    {
      "D": 26,
      "profile": 5,
      "ratio": 147.75722301065656,
      "lower": 1368079873981303335222026382231107628,
      "ref_scaled": 9258971210379573636710578315614120
    },
    {
      "D": 28,
      "profile": 3,
      "ratio": 199.4699152036862,
      "lower": 22254847047111788426751340344238281250000,
      "ref_scaled": 111569942887811067385015021354699522600
    },
    {
      "D": 30,
      "profile": 7,
      "ratio": 146.69391938243436,
      "lower": 403438648802412905446641321098497562916039900,
      "ref_scaled": 2750207033126159911384516060674913714050000
    },
    {
      "D": 32,
      "profile": 5,
      "ratio": 211.8675456489153,
      "lower": 8597832180756665593533243350748651840993314964480,
      "ref_scaled": 40581166664403111786617626924262972043444957504
    },
    {
      "D": 34,
      "profile": 3,
      "ratio": 217.20873804017336,
      "lower": 222097103115370556688647540464155819634436733672108300,
      "ref_scaled": 1022505379476460541026617424589507579803466796875000
    },
    {
      "D": 36,
      "profile": 5,
      "ratio": 158.3744951683555,
      "lower": 5994798489475345620489453525162110929924939188307257397584,
      "ref_scaled": 37852044820112892577222295659367153804822607684791572680
    },
    {
      "D": 38,
      "profile": 9,
      "ratio": 203.10019347461576,
      "lower": 197643369742156472962463231723972967301961034536361694335937500,
      "ref_scaled": 973132355813628041004202028925350459683360693120694925425856
    },
    {
      "D": 40,
      "profile": 3,
      "ratio": 229.7978552195758,
      "lower": 7390708020374457528963674634104177261776898422871927369016076865600,
      "ref_scaled": 32161779809966064056487313829063606089722330561073121959023282000
    },
    {
      "D": 42,
      "profile": 5,
      "ratio": 233.55767299726384,
      "lower": 284397303844499113363859054473403026361937943549277108570777316876993996,
      "ref_scaled": 1217674847479024404787400325343604452119646810928946638847543420541992
    },
    {
      "D": 44,
      "profile": 7,
      "ratio": 201.3893548341624,
      "lower": 12683115126667201529383108717212409629370148825731087833244715157862712828496,
      "ref_scaled": 62978081126042313418894003584046215049596639801166020333766937255859375000
    },
    {
      "D": 46,
      "profile": 5,
      "ratio": 224.45391694178227,
      "lower": 629036101837682513203559759721732686735351858732024413832210409360744031544141340,
      "ref_scaled": 2802517819285099749372468990083190075121375989469370818670209390666435696417840
    },
    {
      "D": 48,
      "profile": 5,
      "ratio": 210.35192994978763,
      "lower": 40098095663367799880718338092710727091432376439147731003854423761367797851562500000000,
      "ref_scaled": 190623854380320989676768135164381592695445203884235807046777067332994707085253031264
    },
    {
      "D": 50,
      "profile": 7,
      "ratio": 180.33711620349322,
      "lower": 2029693171136098612915978871263917731906325546322131881266614801872948839936231844694127500,
      "ref_scaled": 11254994057051370890050825928940204674798560411486544772404591163568655289969873300003000
    },
    {
      "D": 52,
      "profile": 5,
      "ratio": 246.96275771890336,
      "lower": 134959429804888053054742690585346794096271421218103500082453924725291163511201250138213498070608,
      "ref_scaled": 546476849592442857361793742080102125740001890892669216394634688451611020999592123565393973720
    },
    {
      "D": 54,
      "profile": 13,
      "ratio": 218.2153000356696,
      "lower": 9786540217119034555788812267143415236527792060378492626800126503412453022656831978392651829049521884,
      "ref_scaled": 44848093674088485758789425277388378198001413009577258842951586467279412318021059036254882812500000
    },
    {
      "D": 56,
      "profile": 9,
      "ratio": 251.28061409065623,
      "lower": 726927417787034459725929110417844066907806485942087748571363654937696141450487756302985231129664437777984,
      "ref_scaled": 2892890963426155434965878499134749505824307695146420628625479917761292877240647594092983963000802882800
    },
    {
      "D": 58,
      "profile": 7,
      "ratio": 232.3897997068803,
      "lower": 60001216997799999679560732544616828335987281663663038202870922433097008748447365178435575217008590698242187500,
      "ref_scaled": 258192128370011067254502910523092950436951570713988415843323642675686892476372472387332598638551457193046280
    },
    {
      "D": 60,
      "profile": 7,
      "ratio": 226.94922735629615,
      "lower": 5987280849385142003925618808804929829715245734552660448700480915254964502640843458051117702238533463927358801955600,
      "ref_scaled": 26381587278926858546456496287997888998275038825435870677945798012513461969771108767556625701665691967802235672200
    },
    {
      "D": 62,
      "profile": 5,
      "ratio": 256.0395011542089,
      "lower": 522737983203278989188746177578889886736056127482740405197073652627616301633454726604750690480553682581198225513456641308,
      "ref_scaled": 2041630220519924612690760077505424708445923085635872436893510638098393157850484277232853257420069262052581294354911888
    },
    {
      "D": 64,
      "profile": 7,
      "ratio": 233.8017902433496,
      "lower": 52421517781244119849743748858763829836940970059077379201873705947148911428649669415026898711301599007377292464181420669276160,
      "ref_scaled": 224213500361489361943016784548837960787347793446683065687558526525308120444849491867955748602980747818946838378906250000000
    },
    {
      "D": 66,
      "profile": 5,
      "ratio": 232.99004448056127,
      "lower": 5876310188017338895041130706265931435411271130984772724675643921552646404763667847246073348233471957676588175690826095329252230252,
      "ref_scaled": 25221293043306874581653721145699864899806992975583807618884423615830234083777282623877689274488108902578742484319330966953489560
    },
    {
      "D": 68,
      "profile": 11,
      "ratio": 209.99872316898296,
      "lower": 682976346453466017505997518108006014871862241344344202823108819899979929465913977029901349043439218178264127345755696296691894531250000,
      "ref_scaled": 3252288090837032087691002999115362723610108105509622635586455302650992954075685077373864841642701647957224254521018100676308247048200
    },
    {
      "D": 70,
      "profile": 17,
      "ratio": 273.73301990907487,
      "lower": 88741496152762232869635622322805559273965995706810050053767472025123629992508325623393945137053045817362617515754712323016310676510646375900,
      "ref_scaled": 324189957726836322549236506632817217283296055494439590008669411767918365561399698989327925919032932574211975735244436896971803529489699200
    },
    {
      "D": 72,
      "profile": 7,
      "ratio": 256.87307674814423,
      "lower": 11211065465826956401507410818973936664329560551956410529556653207781003500634825241228220887719494112546469398392173208069375215882308091728475712,
      "ref_scaled": 43644377245572704189887459482931743605914029150082294785088190765203102664625765114995235777429806308418320896363156217891113724328778226407696
    },
    {
      "D": 74,
      "profile": 9,
      "ratio": 238.92701427752226,
      "lower": 1570792246548564710668175416181462738967352738725556229409400279392290086844142104920288261583890312341664763446187024348556599426837107462695941298444,
      "ref_scaled": 6574360171445633739247026691568959255598208598531346402763781662325698274341309713083530681049577909275290210633357901315321214497089385986328125000
    },
    {
      "D": 76,
      "profile": 5,
      "ratio": 243.96221510355224,
      "lower": 238940613628743463509102494975929838593404309402566111342963815702149680913121523382307684525136108610847793577201961070648159226153025141519560337063875408,
      "ref_scaled": 979416478602322460148178988450009096599263281618370090096597383636742602967811896423886285009382654425362263957671034564793836157094417355864574466141320
    },
    {
      "D": 78,
      "profile": 7,
      "ratio": 242.86774599917192,
      "lower": 36711607769665567246192087509703404845082546325797897524739118759926795559462919501993161196657012412561428081222666183064395895030429528560489416122436523437500,
      "ref_scaled": 151158844162825723416766913498391149026016565897973944041004489169021105312185557906764890370884648648164179888224931671600851972871880914622091522230087870320
    },
    {
      "D": 80,
      "profile": 13,
      "ratio": 238.7094924906992,
      "lower": 6180050883215812416957042958381248681691232919103164082560668260298281459979703979457016619557239224216527830162873974521995872489310487359929503113486551901961734400,
      "ref_scaled": 25889422405171443019405147712721850300029649869307017305204476245939375044627165156456866758672028592778514444791957696374100721034839989620147369157036688693740000
    },
    {
      "D": 82,
      "profile": 9,
      "ratio": 258.2258000606954,
      "lower": 1061601112835195163261497403251020674636467401936875617396888689136151377016717757238899964656313990994247294199610235530054116971519079754546572294026705863403286004959212,
      "ref_scaled": 4111134954701149924046804882944708790072931379301509990937626981836042993549212708439087567889861515017256511411937721490611215837803148192181502418125991468231568904344
    },
    {
      "D": 84,
      "profile": 25,
      "ratio": 315.33592288741784,
      "lower": 232520218995665057657201978881966682429586588531682708980414350994176539517678126696858421317186775393422037929262895622808803135309969705037878051869772673048110545904799930576,
      "ref_scaled": 737373074613767044550159388909333584985130387969041283543899665880491888090671177893292969951477680965960186270629665612608483519184454646477888672961853444576263427734375000
    },
    {
      "D": 86,
      "profile": 7,
      "ratio": 215.28789651447804,
      "lower": 38294776088432623557620346923408147248755089496388367208823079597149688223474498928696677408247029357740864834411433211333723146331916081068001775370019424596243252828330108351357148,
      "ref_scaled": 177877050723366206598470733060580150512759224841452601682091644687046673940120104431224432104101162319650031259309948936996500308780221024290205629243184152486111641031248749690080
    },
    {
      "D": 88,
      "profile": 3,
      "ratio": 301.3253674936297,
      "lower": 8655932166450664165625129353715759124655937703966204132481592564683313999137885356977176115177518954517729975525378377797592962501031584759449144517162721967906691133975982666015625000000,
      "ref_scaled": 28726197991391014029659027080566017913264838249202321437542752296701182139544173945348208092850069789839795910292635602506098420228157656834602977103252822788171023311057414722002287536
    },
    {
      "D": 90,
      "profile": 11,
      "ratio": 174.61409432303014,
      "lower": 1653564476709669480777885965066910215456587121893809099784909887977382301169918637989490054771513230828540204375000408913683350697880662397799675840233555054519431135700841327164030747890669100,
      "ref_scaled": 9469822485524171292207173953407064685444801313730805930456406609402007903598366171069267765069942119022602403045855111183125475533510773603243365573391621587561281734437485877481907976653800
    },
    {
      "D": 92,
      "profile": 9,
      "ratio": 262.0165716041853,
      "lower": 368714375710339211051627756549355488383290078681267820262398062989660056238363351704571319444921778643726139629830331846631806132072301821361430796511694887362908599652662701893321216310191291300176,
      "ref_scaled": 1407217770436812982272234193093257006777060708297691467630594450579129096309395497010102320503190451143617961137204748749867513103568780916614386975704737815515233573315421997926966250198996237032
    },
    {
      "D": 94,
      "profile": 23,
      "ratio": 258.0787859365801,
      "lower": 92090372956923616609256515522676904439582887171932585322314756909015893063832372825330409921628772268733848430049395829463657207239137208771641642621990783638869061448326743391734559973544256643019690204,
      "ref_scaled": 356830464087636219617170096991063156710360393965142804082325301493417624000033837910113157271832122394760475932061784675313728455894533249722826948356824887723104389181116857798770070075988769531250000
    },
    {
      "D": 96,
      "profile": 5,
      "ratio": 204.77972508762127,
      "lower": 21789300297862642091707244122758601476492178116993733543374572555350354193888876819803446261886279453229551012423849154885726587866410623007908233219871766524023365924240580381931538665141075505068639754757120,
      "ref_scaled": 106403601667789240616251450506337021253271467383591831060389770548242502255611955999335666992154757099745138426164885365283436812514008386806091779352112588348121159236175790697973968133976290570795413698240
    },
    {
      "D": 98,
      "profile": 13,
      "ratio": 290.51654985075095,
      "lower": 5776159925934534438361300545797944192401360364457262723776879443992951161354711712706786516541364894145624667443657685154222910115522759825369424906111577498421790731735359775145255412098777014762163162231445312500,
      "ref_scaled": 19882378229061169269041651350920844027119707009034273969246911814196585727457800718977993111531843085314852759218276088862076440523509585511317027052025410425827904793640160031576212791426784877697654740796348280
    },
    {
      "D": 100,
      "profile": 9,
      "ratio": 251.1200892148231,
      "lower": 1428339309234781674238261647281982304773563087816936380456860071425458442979391753001213096947641209693765900799243351823751903931878605329058842902434665301776048130319622328065893114749039597400703997123174209297010000,
      "ref_scaled": 5687873533737458171165888452893868363636612076229214816379607509998008654270044035338131133150732807883091448193581030389740086801401820442469873679548096129827518131802037887477943683390073415217533081179295498145000
    }
  ]
}

```

### `math-radio-six-slack-low/skips_D10.py`

```python
import itertools,math,functools,json
from fractions import Fraction as F
out=[]
for D,a,ext in [(10,1,(2,5)),(10,3,(2,5))]:
 d=D-6;h=[a,D-a,*ext]+[1]*(D-6-len(ext));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals);ref=D*min(d*(d+b)*(d+1)*(d+(-pow(b,-1,d))%d)*(2*d-1)**(d-3) for b in range(1,d) if math.gcd(b,d)==1)
 def c(i,k):return F(D,math.gcd(i,D)) if k is None else F(2*D-k,i) if i in ext or i==a and a!=1 else F(D+(-k*pow(i,-1,D))%D)
 @functools.lru_cache(None)
 def dp(rem,last,n,blocks):
  if not any(rem):return c(last,None)
  z=[]
  for i,v in enumerate(vals):
   if rem[i]:
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z.append(dp(q,v,1 if not last else n,blocks)*(c(last,v) if last else 1))
    if last and n<blocks:z.append(c(last,None)*dp(q,v,n+1,blocks))
  return min(z)
 def direct(h,blocks):
  return min(math.prod(c(k,None if i==len(seq)-1 or i+1 in cut else seq[i+1]) for i,k in enumerate(seq)) for seq in set(itertools.permutations(h)) for n in range(blocks) for cut in itertools.combinations(range(1,len(seq)),n))
 z=dp(cnt,0,0,3);assert direct(h,3)==z;pu=[]
 weak=ext if a==1 else (*ext,a)
 for n in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,n)):
   rem=list(h)
   for k in cyc:rem.remove(k)
   q=tuple(rem.count(v) for v in vals);p=dp(q,0,0,2);assert p==direct(rem,2);p*=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pu.append(p)
 p=min(pu);assert z>ref and p>ref;out.append(dict(D=D,a=a,ext=ext,path=str(z),pure=str(p),ref=ref,ratios=[float(z/ref),float(p/ref)]))
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-low/skips_D10_log.json`

```text
[
  {
    "D": 10,
    "a": 1,
    "ext": [
      2,
      5
    ],
    "path": "181500",
    "pure": "314600",
    "ref": 49000,
    "ratios": [
      3.704081632653061,
      6.420408163265306
    ]
  },
  {
    "D": 10,
    "a": 3,
    "ext": [
      2,
      5
    ],
    "path": "71500",
    "pure": "145600",
    "ref": 49000,
    "ratios": [
      1.4591836734693877,
      2.9714285714285715
    ]
  }
]

```

### `math-radio-six-slack-low/unmatched_D10.py`

```python
import itertools,math,json
from fractions import Fraction as F
D=10;d=4;h='BCOOOO';H={'B':7,'C':8,'O':1};ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def sl(i,k):return F({'B':7,'O':1}[k],2) if i=='C' else F(D-H[k],H[i])
def c(i,k):return F(D,math.gcd(D,H[i])) if not k else sl(i,k)+F(D,2 if i=='C' else H[i])
cyc=[]
for n in (2,4,6):
 for q in set(itertools.permutations(h,n)):
  z=math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]));assert z>=1;cyc.append((z,q))
z=min((math.prod(c(i,None if k==len(q)-1 or k+1==cut else q[k+1]) for k,i in enumerate(q)),q,cut) for q in set(itertools.permutations(h)) for cut in range(1,len(h)+1))
p=(c('B','C')*c('C','B')-1)*math.prod(c(i,k) for i,k in zip('OOOO',('O','O','O',None)));assert z[0]>ref and p>ref
print(json.dumps({'even_cycles':len(cyc),'min_slope':str(min(cyc)[0]),'path':str(z[0]),'witness':z[1:],'pure':str(p),'ref':ref},indent=2))

```

### `math-radio-six-slack-low/unmatched_D10_log.json`

```text
{
  "even_cycles": 58,
  "min_slope": "1",
  "path": "1630200/7",
  "witness": [
    [
      "O",
      "B",
      "C",
      "O",
      "O",
      "O"
    ],
    4
  ],
  "pure": "6516050/7",
  "ref": 49000
}

```

### `math-radio-six-slack-low/graph_gate.py`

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
 d=D-6;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-4;seen=set()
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
 for D,sp in ((9, [2, 7]), (9, [4, 5]), (9, [8]), (9, [2, 2, 7]), (9, [2, 4, 5]), (9, [2, 8]), (9, [2, 2, 2, 7]), (9, [2, 2, 4, 5]), (9, [2, 2, 8]), (9, [2, 3, 7]), (9, [3, 4, 5]), (9, [3, 8]), (9, [4, 7]), (9, [2, 2, 2, 2, 7]), (9, [2, 2, 2, 4, 5]), (9, [2, 2, 2, 8]), (9, [2, 2, 3, 7]), (9, [2, 3, 4, 5]), (9, [2, 3, 8]), (9, [2, 4, 7]), (9, [4, 4, 5]), (9, [4, 8]), (9, [2, 2, 2, 2, 8]), (9, [2, 2, 2, 3, 7]), (9, [2, 2, 3, 4, 5]), (9, [2, 2, 3, 8]), (9, [2, 2, 4, 7]), (9, [2, 3, 3, 7]), (9, [2, 4, 4, 5]), (9, [2, 4, 8]), (9, [2, 5, 7]), (9, [3, 3, 4, 5]), (9, [3, 3, 8]), (9, [3, 4, 7]), (9, [4, 5, 5]), (9, [5, 8]), (9, [6, 7]), (9, [2, 2, 2, 3, 8]), (9, [2, 2, 2, 4, 7]), (9, [2, 2, 3, 3, 7]), (9, [2, 2, 4, 4, 5]), (9, [2, 2, 4, 8]), (9, [2, 2, 5, 7]), (9, [2, 3, 3, 4, 5]), (9, [2, 3, 3, 8]), (9, [2, 3, 4, 7]), (9, [2, 4, 5, 5]), (9, [2, 5, 8]), (9, [2, 6, 7]), (9, [3, 4, 4, 5]), (9, [3, 4, 8]), (9, [4, 4, 7]), (9, [4, 5, 6]), (9, [6, 8]), (10, [3, 7]), (10, [9]), (10, [2, 3, 7]), (10, [2, 9]), (10, [2, 2, 3, 7]), (10, [2, 2, 9]), (10, [3, 3, 7]), (10, [3, 9]), (10, [2, 2, 2, 3, 7]), (10, [2, 2, 2, 9]), (10, [2, 3, 3, 7]), (10, [2, 3, 9]), (10, [3, 4, 7]), (10, [4, 9]), (10, [6, 7]), (10, [2, 2, 2, 2, 3, 7]), (10, [2, 2, 2, 2, 9]), (10, [2, 2, 3, 3, 7]), (10, [2, 2, 3, 9]), (10, [2, 3, 4, 7]), (10, [2, 4, 9]), (10, [2, 6, 7]), (10, [3, 3, 3, 7]), (10, [3, 3, 9]), (10, [3, 5, 7]), (10, [5, 9]), (10, [2, 2, 2, 2, 2, 9]), (10, [2, 2, 2, 3, 3, 7]), (10, [2, 2, 2, 3, 9]), (10, [2, 2, 3, 4, 7]), (10, [2, 2, 4, 9]), (10, [2, 2, 6, 7]), (10, [2, 3, 3, 3, 7]), (10, [2, 3, 3, 9]), (10, [3, 3, 4, 7]), (10, [3, 4, 9]), (10, [3, 6, 7]), (10, [6, 9]), (10, [7, 8]), (11, [2, 9]), (11, [3, 8]), (11, [4, 7]), (11, [5, 6]), (11, [10]), (11, [2, 2, 9]), (11, [2, 3, 8]), (11, [2, 4, 7]), (11, [2, 5, 6]), (11, [2, 10]), (11, [2, 2, 2, 9]), (11, [2, 2, 3, 8]), (11, [2, 2, 4, 7]), (11, [2, 2, 5, 6]), (11, [2, 2, 10]), (11, [2, 3, 9]), (11, [2, 5, 7]), (11, [3, 3, 8]), (11, [3, 4, 7]), (11, [3, 5, 6]), (11, [3, 10]), (11, [4, 9]), (11, [2, 2, 2, 2, 9]), (11, [2, 2, 2, 3, 8]), (11, [2, 2, 2, 4, 7]), (11, [2, 2, 2, 5, 6]), (11, [2, 2, 2, 10]), (11, [2, 2, 3, 9]), (11, [2, 2, 5, 7]), (11, [2, 3, 3, 8]), (11, [2, 3, 4, 7]), (11, [2, 3, 5, 6]), (11, [2, 3, 10]), (11, [2, 4, 9]), (11, [3, 4, 8]), (11, [4, 4, 7]), (11, [4, 5, 6]), (11, [4, 10]), (11, [6, 8]), (11, [2, 2, 2, 2, 2, 9]), (11, [2, 2, 2, 2, 3, 8]), (11, [2, 2, 2, 2, 4, 7]), (11, [2, 2, 2, 2, 5, 6]), (11, [2, 2, 2, 2, 10]), (11, [2, 2, 2, 3, 9]), (11, [2, 2, 2, 5, 7]), (11, [2, 2, 3, 3, 8]), (11, [2, 2, 3, 4, 7]), (11, [2, 2, 3, 5, 6]), (11, [2, 2, 3, 10]), (11, [2, 2, 4, 9]), (11, [2, 3, 3, 9]), (11, [2, 3, 4, 8]), (11, [2, 3, 5, 7]), (11, [2, 4, 4, 7]), (11, [2, 4, 5, 6]), (11, [2, 4, 10]), (11, [2, 5, 9]), (11, [2, 6, 8]), (11, [3, 3, 3, 8]), (11, [3, 3, 4, 7]), (11, [3, 3, 5, 6]), (11, [3, 3, 10]), (11, [3, 4, 9]), (11, [3, 5, 8]), (11, [4, 5, 7]), (11, [5, 5, 6]), (11, [5, 10]), (11, [6, 9]), (11, [7, 8]), (11, [2, 2, 2, 2, 2, 2, 9]), (11, [2, 2, 2, 2, 2, 3, 8]), (11, [2, 2, 2, 2, 2, 4, 7]), (11, [2, 2, 2, 2, 2, 5, 6]), (11, [2, 2, 2, 2, 2, 10]), (11, [2, 2, 2, 2, 3, 9]), (11, [2, 2, 2, 2, 5, 7]), (11, [2, 2, 2, 3, 3, 8]), (11, [2, 2, 2, 3, 4, 7]), (11, [2, 2, 2, 3, 5, 6]), (11, [2, 2, 2, 3, 10]), (11, [2, 2, 2, 4, 9]), (11, [2, 2, 3, 3, 9]), (11, [2, 2, 3, 4, 8]), (11, [2, 2, 3, 5, 7]), (11, [2, 2, 4, 4, 7]), (11, [2, 2, 4, 5, 6]), (11, [2, 2, 4, 10]), (11, [2, 2, 5, 9]), (11, [2, 2, 6, 8]), (11, [2, 3, 3, 3, 8]), (11, [2, 3, 3, 4, 7]), (11, [2, 3, 3, 5, 6]), (11, [2, 3, 3, 10]), (11, [2, 3, 4, 9]), (11, [2, 3, 5, 8]), (11, [2, 4, 5, 7]), (11, [2, 5, 5, 6]), (11, [2, 5, 10]), (11, [2, 6, 9]), (11, [2, 7, 8]), (11, [3, 3, 4, 8]), (11, [3, 4, 4, 7]), (11, [3, 4, 5, 6]), (11, [3, 4, 10]), (11, [3, 6, 8]), (11, [4, 4, 9]), (11, [4, 6, 7]), (11, [5, 6, 6]), (11, [6, 10])):
  out.append(run(D,sp));open('math-radio-six-slack-low/graph_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-six-slack-low/graph_replay_gate.py`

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
 d=D-6;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-4;seen=set()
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
 for D,sp in ((9, [2, 7]), (9, [4, 5]), (9, [8]), (9, [2, 2, 7]), (9, [2, 4, 5]), (9, [2, 8]), (9, [2, 2, 2, 7]), (9, [2, 2, 4, 5]), (9, [2, 2, 8]), (9, [2, 3, 7]), (9, [3, 4, 5]), (9, [3, 8]), (9, [4, 7]), (9, [2, 2, 2, 2, 7]), (9, [2, 2, 2, 4, 5]), (9, [2, 2, 2, 8]), (9, [2, 2, 3, 7]), (9, [2, 3, 4, 5]), (9, [2, 3, 8]), (9, [2, 4, 7]), (9, [4, 4, 5]), (9, [4, 8]), (9, [2, 2, 2, 2, 8]), (9, [2, 2, 2, 3, 7]), (9, [2, 2, 3, 4, 5]), (9, [2, 2, 3, 8]), (9, [2, 2, 4, 7]), (9, [2, 3, 3, 7]), (9, [2, 4, 4, 5]), (9, [2, 4, 8]), (9, [2, 5, 7]), (9, [3, 3, 4, 5]), (9, [3, 3, 8]), (9, [3, 4, 7]), (9, [4, 5, 5]), (9, [5, 8]), (9, [6, 7]), (9, [2, 2, 2, 3, 8]), (9, [2, 2, 2, 4, 7]), (9, [2, 2, 3, 3, 7]), (9, [2, 2, 4, 4, 5]), (9, [2, 2, 4, 8]), (9, [2, 2, 5, 7]), (9, [2, 3, 3, 4, 5]), (9, [2, 3, 3, 8]), (9, [2, 3, 4, 7]), (9, [2, 4, 5, 5]), (9, [2, 5, 8]), (9, [2, 6, 7]), (9, [3, 4, 4, 5]), (9, [3, 4, 8]), (9, [4, 4, 7]), (9, [4, 5, 6]), (9, [6, 8]), (10, [3, 7]), (10, [9]), (10, [2, 3, 7]), (10, [2, 9]), (10, [2, 2, 3, 7]), (10, [2, 2, 9]), (10, [3, 3, 7]), (10, [3, 9]), (10, [2, 2, 2, 3, 7]), (10, [2, 2, 2, 9]), (10, [2, 3, 3, 7]), (10, [2, 3, 9]), (10, [3, 4, 7]), (10, [4, 9]), (10, [6, 7]), (10, [2, 2, 2, 2, 3, 7]), (10, [2, 2, 2, 2, 9]), (10, [2, 2, 3, 3, 7]), (10, [2, 2, 3, 9]), (10, [2, 3, 4, 7]), (10, [2, 4, 9]), (10, [2, 6, 7]), (10, [3, 3, 3, 7]), (10, [3, 3, 9]), (10, [3, 5, 7]), (10, [5, 9]), (10, [2, 2, 2, 2, 2, 9]), (10, [2, 2, 2, 3, 3, 7]), (10, [2, 2, 2, 3, 9]), (10, [2, 2, 3, 4, 7]), (10, [2, 2, 4, 9]), (10, [2, 2, 6, 7]), (10, [2, 3, 3, 3, 7]), (10, [2, 3, 3, 9]), (10, [3, 3, 4, 7]), (10, [3, 4, 9]), (10, [3, 6, 7]), (10, [6, 9]), (10, [7, 8]), (11, [2, 9]), (11, [3, 8]), (11, [4, 7]), (11, [5, 6]), (11, [10]), (11, [2, 2, 9]), (11, [2, 3, 8]), (11, [2, 4, 7]), (11, [2, 5, 6]), (11, [2, 10]), (11, [2, 2, 2, 9]), (11, [2, 2, 3, 8]), (11, [2, 2, 4, 7]), (11, [2, 2, 5, 6]), (11, [2, 2, 10]), (11, [2, 3, 9]), (11, [2, 5, 7]), (11, [3, 3, 8]), (11, [3, 4, 7]), (11, [3, 5, 6]), (11, [3, 10]), (11, [4, 9]), (11, [2, 2, 2, 2, 9]), (11, [2, 2, 2, 3, 8]), (11, [2, 2, 2, 4, 7]), (11, [2, 2, 2, 5, 6]), (11, [2, 2, 2, 10]), (11, [2, 2, 3, 9]), (11, [2, 2, 5, 7]), (11, [2, 3, 3, 8]), (11, [2, 3, 4, 7]), (11, [2, 3, 5, 6]), (11, [2, 3, 10]), (11, [2, 4, 9]), (11, [3, 4, 8]), (11, [4, 4, 7]), (11, [4, 5, 6]), (11, [4, 10]), (11, [6, 8]), (11, [2, 2, 2, 2, 2, 9]), (11, [2, 2, 2, 2, 3, 8]), (11, [2, 2, 2, 2, 4, 7]), (11, [2, 2, 2, 2, 5, 6]), (11, [2, 2, 2, 2, 10]), (11, [2, 2, 2, 3, 9]), (11, [2, 2, 2, 5, 7]), (11, [2, 2, 3, 3, 8]), (11, [2, 2, 3, 4, 7]), (11, [2, 2, 3, 5, 6]), (11, [2, 2, 3, 10]), (11, [2, 2, 4, 9]), (11, [2, 3, 3, 9]), (11, [2, 3, 4, 8]), (11, [2, 3, 5, 7]), (11, [2, 4, 4, 7]), (11, [2, 4, 5, 6]), (11, [2, 4, 10]), (11, [2, 5, 9]), (11, [2, 6, 8]), (11, [3, 3, 3, 8]), (11, [3, 3, 4, 7]), (11, [3, 3, 5, 6]), (11, [3, 3, 10]), (11, [3, 4, 9]), (11, [3, 5, 8]), (11, [4, 5, 7]), (11, [5, 5, 6]), (11, [5, 10]), (11, [6, 9]), (11, [7, 8]), (11, [2, 2, 2, 2, 2, 2, 9]), (11, [2, 2, 2, 2, 2, 3, 8]), (11, [2, 2, 2, 2, 2, 4, 7]), (11, [2, 2, 2, 2, 2, 5, 6]), (11, [2, 2, 2, 2, 2, 10]), (11, [2, 2, 2, 2, 3, 9]), (11, [2, 2, 2, 2, 5, 7]), (11, [2, 2, 2, 3, 3, 8]), (11, [2, 2, 2, 3, 4, 7]), (11, [2, 2, 2, 3, 5, 6]), (11, [2, 2, 2, 3, 10]), (11, [2, 2, 2, 4, 9]), (11, [2, 2, 3, 3, 9]), (11, [2, 2, 3, 4, 8]), (11, [2, 2, 3, 5, 7]), (11, [2, 2, 4, 4, 7]), (11, [2, 2, 4, 5, 6]), (11, [2, 2, 4, 10]), (11, [2, 2, 5, 9]), (11, [2, 2, 6, 8]), (11, [2, 3, 3, 3, 8]), (11, [2, 3, 3, 4, 7]), (11, [2, 3, 3, 5, 6]), (11, [2, 3, 3, 10]), (11, [2, 3, 4, 9]), (11, [2, 3, 5, 8]), (11, [2, 4, 5, 7]), (11, [2, 5, 5, 6]), (11, [2, 5, 10]), (11, [2, 6, 9]), (11, [2, 7, 8]), (11, [3, 3, 4, 8]), (11, [3, 4, 4, 7]), (11, [3, 4, 5, 6]), (11, [3, 4, 10]), (11, [3, 6, 8]), (11, [4, 4, 9]), (11, [4, 6, 7]), (11, [5, 6, 6]), (11, [6, 10])):
  out.append(run(D,sp));open('math-radio-six-slack-low/graph_replay_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### Identical primary and independent graph result receipts

SHA-256 both `374aae99065ce33e9b67cda65dae12a94feefcf834bccf6d05cfc1125609bc48`. Exact shared per-profile records:

```json
[
  {
    "D": 9,
    "sp": [
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 556
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 556
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2154,
      "below_shape_bounds": 10,
      "shape_rows_processed": 10
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 15,
      "shape_rows_processed": 15
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 2,
      "continuous_gate_rejected": 1,
      "shape_rows_processed": 1
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      5,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 1,
      "shape_rows_processed": 1
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 12,
      "shape_rows_processed": 12
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 11,
      "continuous_gate_rejected": 2,
      "shape_rows_processed": 9
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 18,
      "shape_rows_processed": 18
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 17,
      "shape_rows_processed": 17
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 2154,
      "below_shape_bounds": 15,
      "shape_rows_processed": 15
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 5,
      "continuous_gate_rejected": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 15,
      "continuous_gate_rejected": 6,
      "shape_rows_processed": 9
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 10,
      "shape_rows_processed": 10
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 556
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 13,
      "continuous_gate_rejected": 7,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      6,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 216
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 24,
      "shape_rows_processed": 24
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 14,
      "shape_rows_processed": 14
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 66,
      "shape_rows_processed": 66
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 36,
      "shape_rows_processed": 36
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 35,
      "shape_rows_processed": 35
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 17,
      "shape_rows_processed": 17
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 59,
      "shape_rows_processed": 32,
      "continuous_gate_rejected": 27
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 33,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 37,
      "shape_rows_processed": 37
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 134,
      "continuous_gate_rejected": 15,
      "shape_rows_processed": 119
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 90,
      "shape_rows_processed": 90
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11594,
      "below_shape_bounds": 354,
      "continuous_gate_rejected": 124,
      "shape_rows_processed": 230
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 43,
      "shape_rows_processed": 43
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 24,
      "continuous_gate_rejected": 4,
      "shape_rows_processed": 20
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 1,
      "shape_rows_processed": 1
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 33,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      5,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 10,
      "shape_rows_processed": 10
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 216,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      2,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 135,
      "shape_rows_processed": 101,
      "continuous_gate_rejected": 34
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      2,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 144,
      "shape_rows_processed": 144
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11594,
      "below_shape_bounds": 852,
      "continuous_gate_rejected": 499,
      "shape_rows_processed": 353
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 156,
      "shape_rows_processed": 156
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 169,
      "continuous_gate_rejected": 53,
      "shape_rows_processed": 116
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      3,
      3,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 75,
      "shape_rows_processed": 75
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 74,
      "shape_rows_processed": 74
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 138,
      "continuous_gate_rejected": 32,
      "shape_rows_processed": 106
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 24,
      "shape_rows_processed": 24
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      3,
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 17,
      "shape_rows_processed": 17
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      6,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 8,
      "shape_rows_processed": 7,
      "continuous_gate_rejected": 1
    },
    "found": []
  },
  {
    "D": 10,
    "sp": [
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 30,
      "continuous_gate_rejected": 19,
      "shape_rows_processed": 11
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 414
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 7604
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 1,
      "shape_rows_processed": 1
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 2,
      "shape_rows_processed": 2
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 12,
      "shape_rows_processed": 12
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 27,
      "continuous_gate_rejected": 12,
      "shape_rows_processed": 15
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 112,
      "continuous_gate_rejected": 74,
      "shape_rows_processed": 38
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 35,
      "shape_rows_processed": 35
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 59,
      "shape_rows_processed": 59
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 42,
      "shape_rows_processed": 42
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 56,
      "shape_rows_processed": 56
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 7604,
      "below_shape_bounds": 34,
      "shape_rows_processed": 34
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 63,
      "shape_rows_processed": 63
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 7,
      "shape_rows_processed": 7
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 121,
      "continuous_gate_rejected": 32,
      "shape_rows_processed": 89
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 626,
      "continuous_gate_rejected": 319,
      "shape_rows_processed": 307
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 77,
      "shape_rows_processed": 77
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 35,
      "shape_rows_processed": 35
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 21,
      "shape_rows_processed": 21
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 29,
      "shape_rows_processed": 16,
      "continuous_gate_rejected": 13
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 33,
      "shape_rows_processed": 24,
      "continuous_gate_rejected": 9
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      6,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 2,
      "continuous_gate_rejected": 2
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 58,
      "shape_rows_processed": 58
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 128,
      "shape_rows_processed": 128
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 120,
      "shape_rows_processed": 120
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 129,
      "shape_rows_processed": 129
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 78,
      "shape_rows_processed": 78
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 153,
      "shape_rows_processed": 153
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 31,
      "shape_rows_processed": 31
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 33652,
      "below_shape_bounds": 290,
      "shape_rows_processed": 274,
      "continuous_gate_rejected": 16
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 66970,
      "below_shape_bounds": 1432,
      "continuous_gate_rejected": 596,
      "shape_rows_processed": 836
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 66970,
      "below_shape_bounds": 256,
      "shape_rows_processed": 256
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 153,
      "shape_rows_processed": 153
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 153,
      "shape_rows_processed": 153
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 139,
      "shape_rows_processed": 139
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 165,
      "shape_rows_processed": 165
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 662,
      "continuous_gate_rejected": 186,
      "shape_rows_processed": 476
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      4,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 248,
      "shape_rows_processed": 183,
      "continuous_gate_rejected": 65
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      4,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 413,
      "continuous_gate_rejected": 155,
      "shape_rows_processed": 258
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      4,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 62,
      "shape_rows_processed": 62
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      5,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 115,
      "continuous_gate_rejected": 35,
      "shape_rows_processed": 80
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      6,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 39,
      "continuous_gate_rejected": 25,
      "shape_rows_processed": 14
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 7604,
      "below_shape_bounds": 89,
      "shape_rows_processed": 89
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 727,
      "continuous_gate_rejected": 424,
      "shape_rows_processed": 303
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 131,
      "shape_rows_processed": 131
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 61,
      "shape_rows_processed": 61
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 61,
      "shape_rows_processed": 61
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      5,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 104,
      "shape_rows_processed": 96,
      "continuous_gate_rejected": 8
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 59,
      "shape_rows_processed": 59
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      5,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      5,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      6,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 1,
      "shape_rows_processed": 1
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 13,
      "continuous_gate_rejected": 13
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      2,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 414,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 60,
      "shape_rows_processed": 60
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 58,
      "shape_rows_processed": 58
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 59,
      "shape_rows_processed": 59
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 65,
      "shape_rows_processed": 65
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 183,
      "shape_rows_processed": 183
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 90,
      "shape_rows_processed": 90
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 333,
      "shape_rows_processed": 333
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 1370,
      "continuous_gate_rejected": 374,
      "shape_rows_processed": 996
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 396,
      "shape_rows_processed": 396
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      3,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 298,
      "shape_rows_processed": 298
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 376,
      "shape_rows_processed": 376
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      3,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 33652,
      "below_shape_bounds": 303,
      "shape_rows_processed": 303
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 66970,
      "below_shape_bounds": 654,
      "shape_rows_processed": 654
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      3,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 66970,
      "below_shape_bounds": 1319,
      "continuous_gate_rejected": 330,
      "shape_rows_processed": 989
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      4,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 33652,
      "below_shape_bounds": 682,
      "continuous_gate_rejected": 124,
      "shape_rows_processed": 558
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      4,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 66970,
      "below_shape_bounds": 1397,
      "continuous_gate_rejected": 448,
      "shape_rows_processed": 949
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      4,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 273,
      "shape_rows_processed": 273
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 361,
      "shape_rows_processed": 291,
      "continuous_gate_rejected": 70
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      6,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 197,
      "continuous_gate_rejected": 63,
      "shape_rows_processed": 134
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      3,
      3,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 309,
      "shape_rows_processed": 309
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      3,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 66970,
      "below_shape_bounds": 2373,
      "continuous_gate_rejected": 1193,
      "shape_rows_processed": 1180
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 66970,
      "below_shape_bounds": 448,
      "shape_rows_processed": 448
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      3,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 254,
      "shape_rows_processed": 254
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 439,
      "shape_rows_processed": 439
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 752,
      "continuous_gate_rejected": 126,
      "shape_rows_processed": 626
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      4,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 526,
      "shape_rows_processed": 526
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      5,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 114,
      "shape_rows_processed": 114
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      5,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 38,
      "shape_rows_processed": 38
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      6,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 39,
      "shape_rows_processed": 39
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      2,
      7,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 81,
      "continuous_gate_rejected": 72,
      "shape_rows_processed": 9
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      4,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 314,
      "continuous_gate_rejected": 43,
      "shape_rows_processed": 271
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      4,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 22550,
      "below_shape_bounds": 919,
      "continuous_gate_rejected": 506,
      "shape_rows_processed": 413
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 44866,
      "below_shape_bounds": 581,
      "shape_rows_processed": 519,
      "continuous_gate_rejected": 62
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 118,
      "shape_rows_processed": 118
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      3,
      6,
      8
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 109,
      "continuous_gate_rejected": 26,
      "shape_rows_processed": 83
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      4,
      9
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 36,
      "shape_rows_processed": 36
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      4,
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 208,
      "continuous_gate_rejected": 137,
      "shape_rows_processed": 71
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      5,
      6,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 57,
      "continuous_gate_rejected": 23,
      "shape_rows_processed": 34
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      6,
      10
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 14,
      "shape_rows_processed": 14
    },
    "found": []
  }
]
```
