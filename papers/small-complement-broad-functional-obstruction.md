# Unified small complements in four slack-four partitions: exact broad obstruction

**Group 13 mathematical research grid.** Scope D=d+4,s=D−2, top complementary unit pair a,B=D−a plus extras {5},{2,4},{3,3},{2,2,3}, smaller a≤largest extra, D≥11, excluding nine explicitly listed inverse-inadmissible finite profiles. Primitive integral balanced residual, augmented cyclic quotient, positive dual and relation atom columns nonnegative integral supported on at most two rows. All weighted rooted/cyclic functional graphs in declared scope exceed prior minimum-denominator sparse reference. Tiny D≤10 and nine exceptions remain separate; no arbitrary support/private target claims.

## Shared inverse and compensation argument

Treat a as ordinary if a1; otherwise include it among weak roles alongside extras (even if stronger inequality possible, ignored). All weak roles ≤5. At D≥11 their witness sets pairwise disjoint, O disjoint from all and B can overlap only weak h>a. Signed inverse B class λ_B=−1/D, other g_k/D with g_k=k·a^(-1) modD. Test `g_k≤D−k`, `a g_k≥k`, and `max (D−k)/g_k≤D−a`. In declared scope these hold (D≥31 by simple bounds, finite role checks through51). At shared weak strict row weights M,N, B weight N<hM/a≤g_h M so signed image nonnegative. Negative B row W≥D+Σg_k W_k gives x≤aW/D+(D−a)(W−D)/D<W, alternative strict B not overlapping any weak/O. Matching follows. Parent safety gives strong B affine `D+Σg_kW_k`, O strong, weak m strict `[D+Σ(D−k)W]/m`, leaves D/gcd(D,h).

Only slopes<1 if weak m>a receives sole B, slope a/m. Next parent receiving m has slope≥m/a at D≥31: strong B g_m≥m/a, O D−m≥m/a, weak k slope(D−m)/k≥m/a since m(1+k/a)≤30. Thus two-row compensation, strict intercepts. At D11…30 exact finite check confirms immediate compensation or three-row product≥1 for every possible parent/grandparent (taking multiplicity constraints into account), no compensation exception. At most one weak B-child edge per cycle, so every cycle's deletion slope times other diagonal ratios>1, which pays negative determinant cancellation when cutting attached recipient retaining child. Bare cycle with strong B or O cut there to leaf D. Branch cuts retain weak edge if necessary. Unified p-adic budget: extras lcm≤6, D≥11 and a unit, choose prime p with exponent greater than all weak h exponents; every leaf zero row modp, each component has nonzero right null after dividing numerator vector by minimum component exponent. Thus total max(1,leaf count)≤2. Only bare pure weak cycles remain; all weak-to-weak slopes≥1, determinant factor lower at unit weights by monotonicity. Remaining strong component cuts to one path. No comparison asserts feasible modified graph.

## Universal bound and exact finite coverage

For each of 15 small complement/profile combinations let t=D mod a (unit), g_k=(k+u_k D)/a with u_k=−k t^(-1) mod a in [0,a−1] (a1 trivial). For D≥31 admissible because g_k≤[(a−1)D+k]/a≤D−k when D≥(a+1)k≤30. Also g_k≥k/a, and max ratio≤D−a: if g_k=1 then k=a (or k=1=a), else g≥2 and (D−k)/2≤D−a at D≥11. Normalize s0=1/D, H(B)=1−a s0, H(weak m)=m s0, H(O)=s0. Ordinary2−H(child), weak `(2−H(child))/m`, B→k=1+(u_k+k s0)/a. For leaves relax divisor to m unless m=a is unit, safely smaller. All affine positive. Exact compression of O runs, scaled `2^(4−K−R) M`, integer common-denominator corner check s0=0,1/20 and all t residues. All 15 path minima at least1658333887119/65536000000000=.02530416698 (attained by a3 extra2+2+3); pure lower all≥13357/288000=.0463784722. Ratio to earlier R1 at least the path constant times `[1+8/(2D−9)]^(D−6)`, with D51 degree-eight monotone binomial >1.029. All large D closed. Finite actual inverse and compensation tests and exact path/pure-cycle count-state DP through D51 cover422 in-scope profiles, all strict, closest a3 extra2+2+3 D11 lower1892536800>1583421840, ratio1.195219588. Nine inverse exceptions (all below31) excluded from this theorem and to be handled separately:

- extra5 a2 D11,13;
- extra5 a3 D11,14,17;
- extra5 a4 D13,17,21;
- extra2+4 a3 D13.

No additional finite compensation failures. Thus all declared broad scopes strictly exclude improvement; no claim for residual tiny or inverse exceptions.

## Appendix: complete exact source and receipts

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

### `math-radio-four-slack-small-general/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for ext in ((5,),(2,4),(3,3),(2,2,3)):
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
   for s in (F(0),F(1,20)):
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
     rem=''.join(rem);s=F(1,20);C=math.prod(c(i,j,s,t) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
     z=min(math.prod(c(i,j,s,t) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R) for R,bs in motifs(rem,1) for s in (F(0),F(1,20)))*C
     if pure is None or z<pure[0]:pure=(z,t,cyc,rem)
  print(ext,a,best,float(best[0]),'pure',pure,float(pure[0]) if pure else None,flush=True)

```

### `math-radio-four-slack-small-general/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];resid=[]
for ext in ((5,),(2,4),(3,3),(2,2,3)):
 for a in range(1,max(ext)+1):
  rows=[];w=ext if a==1 else ext+(a,)
  for D in range(max(11,2*a+1),52):
   if math.gcd(a,D)!=1:continue
   B=D-a;d=D-4;h=[B,*w]+[1]*(D-3-len(w));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
   assert all(i+j<=D for i,j in itertools.combinations(w,2))
   g={k:(k*pow(a,-1,D))%D for k in vals if k!=B};assert all(a*v>=k for k,v in g.items());R=max(F(D-k,v) for k,v in g.items());assert R<=D-a
   if any(v>D-k for k,v in g.items()):resid.append((ext,a,D,'inverse',g));continue
   def sl(i,k):return F(D-k) if i==1 else F(g[k]) if i==B else F(D-k,i)
   # Every simple even cycle slope product >=1; only weak edge below1 receives B, so test cycles using B plus weak roles and up to two ordinary nodes.
   # Any cycle with three or more ordinary rows can compress an O-O edge of slope D-1>=1, or has only compensated pairs.
   # At D>=31 immediate next-parent compensation by analytical bound; smaller verify directly all cycles (n<=D-2, but roles duplicates).
   if D<31:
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
   z=dp(cnt,None,0,2);pure=[]
   for n in range(2,len(w)+1):
    for cyc in set(itertools.permutations(w,n)):
     rem=list(cnt)
     for i in cyc:rem[vals.index(i)]-=1
     C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append(C*dp(tuple(rem),None,0,1))
   v=min(z,*pure) if pure else z
   rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
  bad=[r for r in rows if r[0]<=1];out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows),'bad':bad});print(out[-1],flush=True)
print('residual',resid);print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-small-general/probe_log.txt`

```text
(5,) 1 (Fraction(120393, 640000), 1, Fraction(1, 20), 4, (('O',), ('O', 'B', 'O', '5', 'O'))) 0.1881140625 pure None None
(5,) 2 (Fraction(2459457, 25600000), 1, Fraction(1, 20), 4, (('O', 'B', '2', 'O'), ('O', '5', 'O'))) 0.0960725390625 pure (Fraction(99, 400), 1, ('5', '2'), 'B') 0.2475
(5,) 3 (Fraction(1, 15), 1, Fraction(0, 1), 4, (('O', '5', 'O', 'B', '3', 'O'), ('O',))) 0.06666666666666667 pure (Fraction(32, 225), 2, ('5', '3'), 'B') 0.14222222222222222
(5,) 4 (Fraction(1, 20), 1, Fraction(0, 1), 2, (('O',), ('5', 'B', '4', 'O'))) 0.05 pure (Fraction(31, 320), 3, ('5', '4'), 'B') 0.096875
(5,) 5 (Fraction(1, 25), 1, Fraction(0, 1), 4, (('O', '5', 'O', 'B', '5', 'O'), ('O',))) 0.04 pure (Fraction(9, 125), 4, ('5', '5'), 'B') 0.072
(2, 4) 1 (Fraction(114700131, 1024000000), 1, Fraction(1, 20), 5, (('O', '2', 'O', 'B', 'O'), ('O', '4', 'O'))) 0.1120118466796875 pure (Fraction(17, 80), 1, ('4', '2'), 'B') 0.2125
(2, 4) 2 (Fraction(2343159819, 40960000000), 1, Fraction(1, 20), 5, (('O', '4', 'O', '2', 'O', 'B', '2', 'O'), ('O',))) 0.05720605026855469 pure (Fraction(17, 160), 1, ('4', '2'), 'B2') 0.10625
(2, 4) 3 (Fraction(1633111389, 40960000000), 1, Fraction(1, 20), 5, (('O', 'B', '3', 'O', '4', 'O'), ('O', '2', 'O'))) 0.03987088352050781 pure (Fraction(17, 240), 1, ('2', '4'), 'B3') 0.07083333333333333
(2, 4) 4 (Fraction(639043587, 20480000000), 1, Fraction(1, 20), 5, (('O', '4', 'O', '2', 'O'), ('O', 'B', '4', 'O'))) 0.031203300146484376 pure (Fraction(17, 320), 1, ('4', '2'), 'B4') 0.053125
(3, 3) 1 (Fraction(102030201, 1024000000), 1, Fraction(1, 20), 5, (('O', 'B', 'O'), ('O', '3', 'O', '3', 'O'))) 0.0996388681640625 pure (Fraction(17, 90), 1, ('3', '3'), 'B') 0.18888888888888888
(3, 3) 2 (Fraction(2084331249, 40960000000), 1, Fraction(1, 20), 5, (('O', '3', 'O', '3', 'O'), ('O', 'B', '2', 'O'))) 0.05088699338378906 pure (Fraction(17, 180), 1, ('3', '3'), 'B2') 0.09444444444444444
(3, 3) 3 (Fraction(1452715719, 40960000000), 1, Fraction(1, 20), 5, (('O', '3', 'O', '3', 'O'), ('O', 'B', '3', 'O'))) 0.03546669235839844 pure (Fraction(17, 270), 1, ('3', '3'), 'B3') 0.06296296296296296
(2, 2, 3) 1 (Fraction(116471610801, 1638400000000), 1, Fraction(1, 20), 6, (('O', '2', 'O'), ('O', '3', 'O', '2', 'O', 'B', 'O'))) 0.07108862963928222 pure (Fraction(13357, 96000), 1, ('2', '2', '3'), 'B') 0.13913541666666668
(2, 2, 3) 2 (Fraction(2379348620649, 65536000000000), 1, Fraction(1, 20), 6, (('O', '3', 'O'), ('O', 'B', '2', 'O', '2', 'O', '2', 'O'))) 0.036305978708633425 pure (Fraction(13357, 192000), 1, ('2', '2', '3'), 'B2') 0.06956770833333334
(2, 2, 3) 3 (Fraction(1658333887119, 65536000000000), 1, Fraction(1, 20), 6, (('O', '2', 'O', '3', 'O'), ('O', 'B', '3', 'O', '2', 'O'))) 0.02530416697874451 pure (Fraction(13357, 288000), 1, ('3', '2', '2'), 'B3') 0.046378472222222224

```

### `math-radio-four-slack-small-general/finite_log.txt`

```text
{'a': 1, 'ext': (5,), 'profiles': 41, 'min': (6.719982888136971, 12, '2976062021712/5', 88573500000, 6.719982888136971, None), 'bad': []}
{'a': 2, 'ext': (5,), 'profiles': 19, 'min': (4.913517768568569, 15, '76537701183033000', 15576966399234240, 4.913517768568569, 12.996254497863864), 'bad': []}
{'a': 3, 'ext': (5,), 'profiles': 24, 'min': (2.927547455858039, 16, '19676155294994072832/5', 1344207435860482752, 2.927547455858039, 8.26601634595211), 'bad': []}
{'a': 4, 'ext': (5,), 'profiles': 18, 'min': (2.273826634221491, 11, '3600426753', 1583421840, 2.273826634221491, 4.057220072826581), 'bad': []}
{'a': 5, 'ext': (5,), 'profiles': 33, 'min': (1.757533986128131, 12, '3891773413008/25', 88573500000, 1.757533986128131, 3.3869885724574504), 'bad': []}
{'a': 1, 'ext': (2, 4), 'profiles': 41, 'min': (4.228822183610222, 12, '374561581680', 88573500000, 4.228822183610222, 7.957874472793781), 'bad': []}
{'a': 2, 'ext': (2, 4), 'profiles': 21, 'min': (2.4840122894856624, 11, '3933239310', 1583421840, 2.4840122894856624, 4.636822940373237), 'bad': []}
{'a': 3, 'ext': (2, 4), 'profiles': 26, 'min': (1.783393438605091, 11, '2823864120', 1583421840, 1.783393438605091, 3.3290010853961696), 'bad': []}
{'a': 4, 'ext': (2, 4), 'profiles': 21, 'min': (1.433084013164805, 11, '2269176525', 1583421840, 1.433084013164805, 2.6007820979657574), 'bad': []}
{'a': 1, 'ext': (3, 3), 'profiles': 41, 'min': (3.7674961272163796, 12, '333700318224', 88573500000, 3.7674961272163796, 7.073666198038917), 'bad': []}
{'a': 2, 'ext': (3, 3), 'profiles': 21, 'min': (2.2141442876649977, 11, '3505924422', 1583421840, 2.2141442876649977, 4.121620391442876), 'bad': []}
{'a': 3, 'ext': (3, 3), 'profiles': 27, 'min': (1.5896420526825625, 11, '2517073944', 1583421840, 1.5896420526825625, 2.9591120759077065), 'bad': []}
{'a': 1, 'ext': (2, 2, 3), 'profiles': 41, 'min': (2.8314722446781486, 12, '250793406864', 88573500000, 2.8314722446781486, 5.356508099239615), 'bad': []}
{'a': 2, 'ext': (2, 2, 3), 'profiles': 21, 'min': (1.6647701411015021, 11, '2636033400', 1583421840, 1.6647701411015021, 3.1280154756486116), 'bad': []}
{'a': 3, 'ext': (2, 2, 3), 'profiles': 27, 'min': (1.1952195884831296, 11, '1892536800', 1583421840, 1.1952195884831296, 2.24575470046567), 'bad': []}
residual [((5,), 2, 11, 'inverse', {1: 6, 2: 1, 5: 8}), ((5,), 2, 13, 'inverse', {1: 7, 2: 1, 5: 9}), ((5,), 3, 11, 'inverse', {1: 4, 3: 1, 5: 9}), ((5,), 3, 14, 'inverse', {1: 5, 3: 1, 5: 11}), ((5,), 3, 17, 'inverse', {1: 6, 3: 1, 5: 13}), ((5,), 4, 13, 'inverse', {1: 10, 4: 1, 5: 11}), ((5,), 4, 17, 'inverse', {1: 13, 4: 1, 5: 14}), ((5,), 4, 21, 'inverse', {1: 16, 4: 1, 5: 17}), ((2, 4), 3, 13, 'inverse', {1: 9, 2: 5, 3: 1, 4: 10})]
[
  {
    "a": 1,
    "ext": [
      5
    ],
    "profiles": 41,
    "min": [
      6.719982888136971,
      12,
      "2976062021712/5",
      88573500000,
      6.719982888136971,
      null
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      5
    ],
    "profiles": 19,
    "min": [
      4.913517768568569,
      15,
      "76537701183033000",
      15576966399234240,
      4.913517768568569,
      12.996254497863864
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      5
    ],
    "profiles": 24,
    "min": [
      2.927547455858039,
      16,
      "19676155294994072832/5",
      1344207435860482752,
      2.927547455858039,
      8.26601634595211
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      5
    ],
    "profiles": 18,
    "min": [
      2.273826634221491,
      11,
      "3600426753",
      1583421840,
      2.273826634221491,
      4.057220072826581
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      5
    ],
    "profiles": 33,
    "min": [
      1.757533986128131,
      12,
      "3891773413008/25",
      88573500000,
      1.757533986128131,
      3.3869885724574504
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      4
    ],
    "profiles": 41,
    "min": [
      4.228822183610222,
      12,
      "374561581680",
      88573500000,
      4.228822183610222,
      7.957874472793781
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      4
    ],
    "profiles": 21,
    "min": [
      2.4840122894856624,
      11,
      "3933239310",
      1583421840,
      2.4840122894856624,
      4.636822940373237
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      4
    ],
    "profiles": 26,
    "min": [
      1.783393438605091,
      11,
      "2823864120",
      1583421840,
      1.783393438605091,
      3.3290010853961696
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      4
    ],
    "profiles": 21,
    "min": [
      1.433084013164805,
      11,
      "2269176525",
      1583421840,
      1.433084013164805,
      2.6007820979657574
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      3,
      3
    ],
    "profiles": 41,
    "min": [
      3.7674961272163796,
      12,
      "333700318224",
      88573500000,
      3.7674961272163796,
      7.073666198038917
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      3,
      3
    ],
    "profiles": 21,
    "min": [
      2.2141442876649977,
      11,
      "3505924422",
      1583421840,
      2.2141442876649977,
      4.121620391442876
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      3,
      3
    ],
    "profiles": 27,
    "min": [
      1.5896420526825625,
      11,
      "2517073944",
      1583421840,
      1.5896420526825625,
      2.9591120759077065
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      3
    ],
    "profiles": 41,
    "min": [
      2.8314722446781486,
      12,
      "250793406864",
      88573500000,
      2.8314722446781486,
      5.356508099239615
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      3
    ],
    "profiles": 21,
    "min": [
      1.6647701411015021,
      11,
      "2636033400",
      1583421840,
      1.6647701411015021,
      3.1280154756486116
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      3
    ],
    "profiles": 27,
    "min": [
      1.1952195884831296,
      11,
      "1892536800",
      1583421840,
      1.1952195884831296,
      2.24575470046567
    ],
    "bad": []
  }
]

```
