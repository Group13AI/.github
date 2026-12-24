# Unified small-complement slack-five broad obstruction

**Reproduction note:** Run embedded Python verifiers with assertions enabled (not `python -O`). Independent algorithms are research-lane replays; conclusions remain limited to the stated sparse model.

**Group 13 research grid.** Scope D=d+5,s=D−3, complementary unit pair a,B=D−a with a≤max extra, top extras one of {6},{2,5},{3,4},{2,2,4},{2,3,3},{2,2,2,3},{2,2,2,2,2}; D≥13 except fourteen explicitly listed inverse failures. Primitive balanced integral residual, augmented cyclic quotient, positive dual and relation atom columns nonnegative integral supported on at most two rows. All declared weighted functional graphs strictly exceed preceding sparse reference, smaller D and finite inverse exceptions remain separate. No private target data.

Treat a as O if a=1, otherwise weak alongside extras. Weak roles≤6 so D≥13 ensures their strict witness sets disjoint. B may overlap weak h>a. Signed inverse B λ_B=−1/D, other g_k/D=k a^(-1) modD, test upper-safe g≤D−k, parent-safe a g≥k, max f numerator/g≤D−a. Shared strict weak row h gives B weight N<hM/a≤g_h M, positive y. Negative B row W≥D+Σg weights gives x≤aW/D+(D−a)(W−D)/D<W, alternative B witness not overlapping weak/O. Thus matching and strong inverse B row `D+ΣgW`; O strong, weak m strict `[D+Σ(D−k)W]/m`, leaves D/gcd(D,h). At most one subunit slope on cycle (weak m receiving B, slope a/m). At D≥43 next parent receiving m has slope≥m/a: for B by g_m≥m/a, O obvious, weak k `(D−m)/k≥m/a` since m(1+k/a)≤42. At D13…42 exact finite check confirms immediate or three-row compensation on all possible parents/grandparents, none fail. All other slopes≥1, strict intercept then pays negative cycle cut at any recipient via product of complementary ratios. Branches retain weak edge if needed. Choose p|D exponent greater than all extras because lcm extras≤12<D and a,B units; every leaf zero modp, every component has kernel after divide by minimum p exponent, rank budget sum max(1,leaf count)≤2. Cut attached cycles and pure strong cycles to one/two paths; pure weak-only cycle factor monotone unit lower, remainder one path. These are arithmetic comparisons, not feasible modified graph claims.

All D≥43 inverse admissibility holds `g_k=(k+u_kD)/a≤[(a−1)D+k]/a≤D−k` as D≥(a+1)k≤42; a g≥k; max f numerator/g≤D−a (g=1 iff k=a, else g≥2 and D≥13 safely). Normalize s0=1/D, H(B)=1−a s0,H(weak m)=m s0,H(O)=s0. For unit t=D mod a, u_k=−k t^(-1) mod a (a1 trivial). B→k=1+(u_k+k s0)/a; weak (2−H(k))/m; O2−H(k), leaves relax1/m except a duplicate unit1. Positive affine factors and compressed O runs scaled `2^(4−K−R) M`; exact integer corner enumeration over all 27 combinations and unit t residues yields path min1228825410355179/104857600000000000=.01171899233; pure min12689/576000=.02202951, both at a3 extra2+2+2+3. Restore ordinary factors ratio to prior explicit R1 at least path constant times `[1+10/(2D−11)]^(D−7)`, degree-eight binomial at D43 exceeds1.03. Hence all D≥43 excluded. Finite check through D61 covers897 in-scope profiles, all strict comparison, closest ratio1.08887466 at a3 extra2+2+2+3. No compensation failures. Fourteen inverse-inadmissible cases outside theorem:

- extra6 a4 D13; a5 D13,16,21,26,31;
- extra2+5 a2 D13; a3 D14,17; a4 D13,17,21;
- extra3+4 a3 D13;
- extra2+2+4 a3 D13.

Everything else D≥13 closed in declared model; nine other top complementary families/near etc handled separately. No statement for D≤12.

## Appendix: complete exact corner/finite sources and receipts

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

### `math-radio-five-slack-small-general/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for ext in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3),(2,2,2,2,2)):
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

### `math-radio-five-slack-small-general/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];resid=[]
for ext in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3),(2,2,2,2,2)):
 for a in range(1,max(ext)+1):
  rows=[];w=ext if a==1 else ext+(a,)
  for D in range(max(13,2*a+1),62):
   if math.gcd(a,D)!=1:continue
   B=D-a;d=D-5;h=[B,*w]+[1]*(D-4-len(w));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
   assert all(i+j<=D for i,j in itertools.combinations(w,2))
   g={k:(k*pow(a,-1,D))%D for k in vals if k!=B};assert all(a*v>=k for k,v in g.items());R=max(F(D-k,v) for k,v in g.items());assert R<=D-a
   if any(v>D-k for k,v in g.items()):resid.append((ext,a,D,'inverse',g));continue
   def sl(i,k):return F(D-k) if i==1 else F(g[k]) if i==B else F(D-k,i)
   # Every simple even cycle slope product >=1; only weak edge below1 receives B, so test cycles using B plus weak roles and up to two ordinary nodes.
   # Any cycle with three or more ordinary rows can compress an O-O edge of slope D-1>=1, or has only compensated pairs.
   # At D>=31 immediate next-parent compensation by analytical bound; smaller verify directly all cycles (n<=D-2, but roles duplicates).
   if D<43:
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

### `math-radio-five-slack-small-general/probe_log.txt`

```text
(6,) 1 (Fraction(97461, 640000), 1, Fraction(1, 20), 4, (('O', 'B', 'O', '6', 'O'), ('O',))) 0.1522828125 pure None None
(6,) 2 (Fraction(1990989, 25600000), 1, Fraction(1, 20), 4, (('O', '6', 'O', 'B', '2', 'O'), ('O',))) 0.0777730078125 pure (Fraction(1, 5), 1, ('6', '2'), 'B') 0.2
(6,) 3 (Fraction(1387659, 25600000), 1, Fraction(1, 20), 4, (('O',), ('O', 'B', '3', 'O', '6', 'O'))) 0.0542054296875 pure (Fraction(31, 270), 2, ('3', '6'), 'B') 0.11481481481481481
(6,) 4 (Fraction(1, 24), 1, Fraction(0, 1), 2, (('6',), ('O', 'B', '4', 'O'))) 0.041666666666666664 pure (Fraction(5, 64), 3, ('6', '4'), 'B') 0.078125
(6,) 5 (Fraction(1, 30), 1, Fraction(0, 1), 3, (('6', 'O'), ('O', 'B', '5', 'O'))) 0.03333333333333333 pure (Fraction(29, 500), 4, ('5', '6'), 'B') 0.058
(6,) 6 (Fraction(1, 36), 1, Fraction(0, 1), 4, (('O',), ('O', 'B', '6', 'O', '6', 'O'))) 0.027777777777777776 pure (Fraction(49, 1080), 5, ('6', '6'), 'B') 0.04537037037037037
(2, 5) 1 (Fraction(89211213, 1024000000), 1, Fraction(1, 20), 5, (('O', '5', 'O', '2', 'O', 'B', 'O'), ('O',))) 0.0871203251953125 pure (Fraction(33, 200), 1, ('2', '5'), 'B') 0.165
(2, 5) 2 (Fraction(1822457637, 40960000000), 1, Fraction(1, 20), 5, (('O',), ('O', 'B', '2', 'O', '5', 'O', '2', 'O'))) 0.04449359465332031 pure (Fraction(33, 400), 1, ('2', '5'), 'B2') 0.0825
(2, 5) 3 (Fraction(1270197747, 40960000000), 1, Fraction(1, 20), 5, (('O', 'B', '3', 'O'), ('O', '5', 'O', '2', 'O'))) 0.031010687182617187 pure (Fraction(11, 200), 1, ('5', '2'), 'B3') 0.055
(2, 5) 4 (Fraction(497033901, 20480000000), 1, Fraction(1, 20), 5, (('O', 'B', '4', 'O', '5', 'O', '2', 'O'), ('O',))) 0.024269233447265625 pure (Fraction(33, 800), 1, ('5', '2'), 'B4') 0.04125
(2, 5) 5 (Fraction(1, 50), 1, Fraction(0, 1), 5, (('O', 'B', '5', 'O'), ('O', '5', 'O', '2', 'O'))) 0.02 pure (Fraction(33, 1000), 1, ('2', '5'), 'B5') 0.033
(3, 4) 1 (Fraction(74454471, 1024000000), 1, Fraction(1, 20), 5, (('O', '4', 'O'), ('O', '3', 'O', 'B', 'O'))) 0.0727094443359375 pure (Fraction(11, 80), 1, ('4', '3'), 'B') 0.1375
(3, 4) 2 (Fraction(1520998479, 40960000000), 1, Fraction(1, 20), 5, (('O', '3', 'O', 'B', '2', 'O', '4', 'O'), ('O',))) 0.037133751928710934 pure (Fraction(11, 160), 1, ('3', '4'), 'B2') 0.06875
(3, 4) 3 (Fraction(1060089849, 40960000000), 1, Fraction(1, 20), 5, (('O',), ('O', '4', 'O', '3', 'O', 'B', '3', 'O'))) 0.025881099829101563 pure (Fraction(11, 240), 1, ('3', '4'), 'B3') 0.04583333333333333
(3, 4) 4 (Fraction(414817767, 20480000000), 1, Fraction(1, 20), 5, (('O', '3', 'O', '4', 'O'), ('O', 'B', '4', 'O'))) 0.020254773779296874 pure (Fraction(11, 320), 1, ('4', '3'), 'B4') 0.034375
(2, 2, 4) 1 (Fraction(84992797071, 1638400000000), 1, Fraction(1, 20), 6, (('O',), ('O', '2', 'O', '4', 'O', '2', 'O', 'B', 'O'))) 0.05187548649353027 pure (Fraction(3249, 32000), 1, ('2', '2', '4'), 'B') 0.10153125
(2, 2, 4) 2 (Fraction(1736281425879, 65536000000000), 1, Fraction(1, 20), 6, (('O', '4', 'O', '2', 'O', '2', 'O', 'B', '2', 'O'), ('O',))) 0.02649355203062439 pure (Fraction(3249, 64000), 1, ('2', '2', '4'), 'B2') 0.050765625
(2, 2, 4) 3 (Fraction(1210135539249, 65536000000000), 1, Fraction(1, 20), 6, (('O', '2', 'O', 'B', '3', 'O'), ('O', '4', 'O', '2', 'O'))) 0.01846520293043518 pure (Fraction(1083, 32000), 1, ('2', '4', '2'), 'B3') 0.03384375
(2, 2, 4) 4 (Fraction(473531297967, 32768000000000), 1, Fraction(1, 20), 6, (('O', '2', 'O', '2', 'O', 'B', '4', 'O'), ('O', '4', 'O'))) 0.014451028380340576 pure (Fraction(3249, 128000), 1, ('2', '4', '2'), 'B4') 0.0253828125
(2, 3, 3) 1 (Fraction(75604378941, 1638400000000), 1, Fraction(1, 20), 6, (('O', '2', 'O', '3', 'O', '3', 'O'), ('O', 'B', 'O'))) 0.04614525081848145 pure (Fraction(26011, 288000), 1, ('3', '2', '3'), 'B') 0.09031597222222222
(2, 3, 3) 2 (Fraction(1544489455509, 65536000000000), 1, Fraction(1, 20), 6, (('O', '3', 'O', '2', 'O', 'B', '2', 'O'), ('O', '3', 'O'))) 0.02356703881086731 pure (Fraction(26011, 576000), 1, ('2', '3', '3'), 'B2') 0.04515798611111111
(2, 3, 3) 3 (Fraction(1076462347779, 65536000000000), 1, Fraction(1, 20), 6, (('O', 'B', '3', 'O', '2', 'O', '3', 'O', '3', 'O'), ('O',))) 0.016425511898483278 pure (Fraction(26011, 864000), 1, ('3', '2', '3'), 'B3') 0.030105324074074073
(2, 2, 2, 3) 1 (Fraction(86305463603541, 2621440000000000), 1, Fraction(1, 20), 7, (('O', 'B', 'O'), ('O', '2', 'O', '2', 'O', '2', 'O', '3', 'O'))) 0.03292292160169258 pure (Fraction(12689, 192000), 1, ('2', '2', '3', '2'), 'B') 0.06608854166666667
(2, 2, 2, 3) 2 (Fraction(1763097327900909, 104857600000000000), 1, Fraction(1, 20), 7, (('O', '2', 'O', '2', 'O', '2', 'O', '3', 'O', 'B', '2', 'O'), ('O',))) 0.016814206389435853 pure (Fraction(12689, 384000), 1, ('2', '2', '3', '2'), 'B2') 0.033044270833333333
(2, 2, 2, 3) 3 (Fraction(1228825410355179, 104857600000000000), 1, Fraction(1, 20), 7, (('O', '2', 'O', '3', 'O', '2', 'O', 'B', '3', 'O', '2', 'O'), ('O',))) 0.01171899233203105 pure (Fraction(12689, 576000), 1, ('2', '2', '3', '2'), 'B3') 0.02202951388888889
(2, 2, 2, 2, 2) 1 (Fraction(98521185573588141, 4194304000000000000), 1, Fraction(1, 20), 8, (('O', '2', 'O', '2', 'O'), ('O', '2', 'O', '2', 'O', 'B', 'O', '2', 'O'))) 0.023489281075856242 pure (Fraction(2476099, 51200000), 1, ('2', '2', '2', '2', '2'), 'B') 0.04836130859375
(2, 2, 2, 2, 2) 2 (Fraction(2012647076717586309, 167772160000000000000), 1, Fraction(1, 20), 8, (('O', '2', 'O'), ('O', '2', 'O', '2', 'O', '2', 'O', 'B', '2', 'O', '2', 'O'))) 0.01199631140659801 pure (Fraction(2476099, 102400000), 1, ('2', '2', '2', '2', '2'), 'B2') 0.024180654296875

```

### `math-radio-five-slack-small-general/finite_log.txt`

```text
{'a': 1, 'ext': (6,), 'profiles': 49, 'min': (11.23713638955218, 13, '3234765625000/3', 95954625000, 11.23713638955218, None), 'bad': []}
{'a': 2, 'ext': (6,), 'profiles': 25, 'min': (6.019894494402953, 13, '577636718750', 95954625000, 6.019894494402953, 15.47972869989331), 'bad': []}
{'a': 3, 'ext': (6,), 'profiles': 33, 'min': (4.280813862686545, 13, '3696875000000/9', 95954625000, 4.280813862686545, 11.435888461748341), 'bad': []}
{'a': 4, 'ext': (6,), 'profiles': 24, 'min': (4.1415857615899165, 17, '5915097275544507897', 1428220400601762924, 4.1415857615899165, 11.83310217597119), 'bad': []}
{'a': 5, 'ext': (6,), 'profiles': 34, 'min': (3.4710433049515492, 17, '24787074297519842616/5', 1428220400601762924, 3.4710433049515492, 7.603237715608155), 'bad': []}
{'a': 6, 'ext': (6,), 'profiles': 17, 'min': (2.5417332309701357, 13, '2195019531250/9', 95954625000, 2.5417332309701357, 6.100159754328327), 'bad': []}
{'a': 1, 'ext': (2, 5), 'profiles': 49, 'min': (6.796220088401158, 13, '652128750000', 95954625000, 6.796220088401158, 12.810335484089485), 'bad': []}
{'a': 2, 'ext': (2, 5), 'profiles': 24, 'min': (4.5160445360762775, 17, '32249534682251318256/5', 1428220400601762924, 4.5160445360762775, 8.671973451818886), 'bad': []}
{'a': 3, 'ext': (2, 5), 'profiles': 31, 'min': (2.589036224152822, 13, '248430000000', 95954625000, 2.589036224152822, 4.880127803462661), 'bad': []}
{'a': 4, 'ext': (2, 5), 'profiles': 22, 'min': (2.7345613091216014, 19, '23715851570246127746718', 8672634799277605877070, 2.7345613091216014, 5.280373436973867), 'bad': []}
{'a': 5, 'ext': (2, 5), 'profiles': 39, 'min': (1.747599451303155, 13, '167690250000', 95954625000, 1.747599451303155, 3.1702484377381497), 'bad': []}
{'a': 1, 'ext': (3, 4), 'profiles': 49, 'min': (5.685991013113403, 13, '1636791406250/3', 95954625000, 5.685991013113403, 10.67527957007457), 'bad': []}
{'a': 2, 'ext': (3, 4), 'profiles': 25, 'min': (3.0460666141678945, 13, '584568359375/2', 95954625000, 3.0460666141678945, 5.718899769682806), 'bad': []}
{'a': 3, 'ext': (3, 4), 'profiles': 32, 'min': (2.646653444842041, 17, '3780004443246335700', 1428220400601762924, 2.646653444842041, 5.071329503987653), 'bad': []}
{'a': 4, 'ext': (3, 4), 'profiles': 25, 'min': (1.72610441469514, 13, '1987532421875/12', 95954625000, 1.72610441469514, 3.240709869486923), 'bad': []}
{'a': 1, 'ext': (2, 2, 4), 'profiles': 49, 'min': (4.271909769852157, 13, '409909500000', 95954625000, 4.271909769852157, 8.090738200477569), 'bad': []}
{'a': 2, 'ext': (2, 2, 4), 'profiles': 25, 'min': (2.2885230909922267, 13, '219594375000', 95954625000, 2.2885230909922267, 4.334324035970127), 'bad': []}
{'a': 3, 'ext': (2, 2, 4), 'profiles': 32, 'min': (1.9869304453946115, 17, '2837774596689331200', 1428220400601762924, 1.9869304453946115, 3.824841107384627), 'bad': []}
{'a': 4, 'ext': (2, 2, 4), 'profiles': 25, 'min': (1.2968297515622618, 13, '124436812500', 95954625000, 1.2968297515622618, 2.456116953716405), 'bad': []}
{'a': 1, 'ext': (2, 3, 3), 'profiles': 49, 'min': (3.804444896046786, 13, '1095162250000/3', 95954625000, 3.804444896046786, 7.191767289313395), 'bad': []}
{'a': 2, 'ext': (2, 3, 3), 'profiles': 25, 'min': (2.038095480025064, 13, '195564687500', 95954625000, 2.038095480025064, 3.85273247641789), 'bad': []}
{'a': 3, 'ext': (2, 3, 3), 'profiles': 33, 'min': (1.4493123413511566, 13, '1251614000000/9', 95954625000, 1.4493123413511566, 2.7397208721193884), 'bad': []}
{'a': 1, 'ext': (2, 2, 2, 3), 'profiles': 49, 'min': (2.8582959914647157, 13, '274266720000', 95954625000, 2.8582959914647157, 5.4369760707209265), 'bad': []}
{'a': 2, 'ext': (2, 2, 2, 3), 'profiles': 25, 'min': (1.5312299954275264, 13, '146928600000', 95954625000, 1.5312299954275264, 2.912665752171925), 'bad': []}
{'a': 3, 'ext': (2, 2, 2, 3), 'profiles': 33, 'min': (1.0888746634151298, 13, '104482560000', 95954625000, 1.0888746634151298, 2.0712289793222576), 'bad': []}
{'a': 1, 'ext': (2, 2, 2, 2, 2), 'profiles': 49, 'min': (2.147450205761317, 13, '206057779200', 95954625000, 2.147450205761317, 4.10103337905807), 'bad': []}
{'a': 2, 'ext': (2, 2, 2, 2, 2), 'profiles': 25, 'min': (1.1504197530864197, 13, '110388096000', 95954625000, 1.1504197530864197, 2.196982167352538), 'bad': []}
residual [((6,), 4, 13, 'inverse', {1: 10, 4: 1, 6: 8}), ((6,), 5, 13, 'inverse', {1: 8, 5: 1, 6: 9}), ((6,), 5, 16, 'inverse', {1: 13, 5: 1, 6: 14}), ((6,), 5, 21, 'inverse', {1: 17, 5: 1, 6: 18}), ((6,), 5, 26, 'inverse', {1: 21, 5: 1, 6: 22}), ((6,), 5, 31, 'inverse', {1: 25, 5: 1, 6: 26}), ((2, 5), 2, 13, 'inverse', {1: 7, 2: 1, 5: 9}), ((2, 5), 3, 14, 'inverse', {1: 5, 2: 10, 3: 1, 5: 11}), ((2, 5), 3, 17, 'inverse', {1: 6, 2: 12, 3: 1, 5: 13}), ((2, 5), 4, 13, 'inverse', {1: 10, 2: 7, 4: 1, 5: 11}), ((2, 5), 4, 17, 'inverse', {1: 13, 2: 9, 4: 1, 5: 14}), ((2, 5), 4, 21, 'inverse', {1: 16, 2: 11, 4: 1, 5: 17}), ((3, 4), 3, 13, 'inverse', {1: 9, 3: 1, 4: 10}), ((2, 2, 4), 3, 13, 'inverse', {1: 9, 2: 5, 3: 1, 4: 10})]
[
  {
    "a": 1,
    "ext": [
      6
    ],
    "profiles": 49,
    "min": [
      11.23713638955218,
      13,
      "3234765625000/3",
      95954625000,
      11.23713638955218,
      null
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      6
    ],
    "profiles": 25,
    "min": [
      6.019894494402953,
      13,
      "577636718750",
      95954625000,
      6.019894494402953,
      15.47972869989331
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      6
    ],
    "profiles": 33,
    "min": [
      4.280813862686545,
      13,
      "3696875000000/9",
      95954625000,
      4.280813862686545,
      11.435888461748341
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      6
    ],
    "profiles": 24,
    "min": [
      4.1415857615899165,
      17,
      "5915097275544507897",
      1428220400601762924,
      4.1415857615899165,
      11.83310217597119
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      6
    ],
    "profiles": 34,
    "min": [
      3.4710433049515492,
      17,
      "24787074297519842616/5",
      1428220400601762924,
      3.4710433049515492,
      7.603237715608155
    ],
    "bad": []
  },
  {
    "a": 6,
    "ext": [
      6
    ],
    "profiles": 17,
    "min": [
      2.5417332309701357,
      13,
      "2195019531250/9",
      95954625000,
      2.5417332309701357,
      6.100159754328327
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      5
    ],
    "profiles": 49,
    "min": [
      6.796220088401158,
      13,
      "652128750000",
      95954625000,
      6.796220088401158,
      12.810335484089485
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      5
    ],
    "profiles": 24,
    "min": [
      4.5160445360762775,
      17,
      "32249534682251318256/5",
      1428220400601762924,
      4.5160445360762775,
      8.671973451818886
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      5
    ],
    "profiles": 31,
    "min": [
      2.589036224152822,
      13,
      "248430000000",
      95954625000,
      2.589036224152822,
      4.880127803462661
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      5
    ],
    "profiles": 22,
    "min": [
      2.7345613091216014,
      19,
      "23715851570246127746718",
      8672634799277605877070,
      2.7345613091216014,
      5.280373436973867
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      2,
      5
    ],
    "profiles": 39,
    "min": [
      1.747599451303155,
      13,
      "167690250000",
      95954625000,
      1.747599451303155,
      3.1702484377381497
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      3,
      4
    ],
    "profiles": 49,
    "min": [
      5.685991013113403,
      13,
      "1636791406250/3",
      95954625000,
      5.685991013113403,
      10.67527957007457
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      3,
      4
    ],
    "profiles": 25,
    "min": [
      3.0460666141678945,
      13,
      "584568359375/2",
      95954625000,
      3.0460666141678945,
      5.718899769682806
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      3,
      4
    ],
    "profiles": 32,
    "min": [
      2.646653444842041,
      17,
      "3780004443246335700",
      1428220400601762924,
      2.646653444842041,
      5.071329503987653
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      3,
      4
    ],
    "profiles": 25,
    "min": [
      1.72610441469514,
      13,
      "1987532421875/12",
      95954625000,
      1.72610441469514,
      3.240709869486923
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      4
    ],
    "profiles": 49,
    "min": [
      4.271909769852157,
      13,
      "409909500000",
      95954625000,
      4.271909769852157,
      8.090738200477569
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      4
    ],
    "profiles": 25,
    "min": [
      2.2885230909922267,
      13,
      "219594375000",
      95954625000,
      2.2885230909922267,
      4.334324035970127
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      4
    ],
    "profiles": 32,
    "min": [
      1.9869304453946115,
      17,
      "2837774596689331200",
      1428220400601762924,
      1.9869304453946115,
      3.824841107384627
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      4
    ],
    "profiles": 25,
    "min": [
      1.2968297515622618,
      13,
      "124436812500",
      95954625000,
      1.2968297515622618,
      2.456116953716405
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      3,
      3
    ],
    "profiles": 49,
    "min": [
      3.804444896046786,
      13,
      "1095162250000/3",
      95954625000,
      3.804444896046786,
      7.191767289313395
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      3,
      3
    ],
    "profiles": 25,
    "min": [
      2.038095480025064,
      13,
      "195564687500",
      95954625000,
      2.038095480025064,
      3.85273247641789
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      3,
      3
    ],
    "profiles": 33,
    "min": [
      1.4493123413511566,
      13,
      "1251614000000/9",
      95954625000,
      1.4493123413511566,
      2.7397208721193884
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      2,
      3
    ],
    "profiles": 49,
    "min": [
      2.8582959914647157,
      13,
      "274266720000",
      95954625000,
      2.8582959914647157,
      5.4369760707209265
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      2,
      3
    ],
    "profiles": 25,
    "min": [
      1.5312299954275264,
      13,
      "146928600000",
      95954625000,
      1.5312299954275264,
      2.912665752171925
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      2,
      3
    ],
    "profiles": 33,
    "min": [
      1.0888746634151298,
      13,
      "104482560000",
      95954625000,
      1.0888746634151298,
      2.0712289793222576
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
      2
    ],
    "profiles": 49,
    "min": [
      2.147450205761317,
      13,
      "206057779200",
      95954625000,
      2.147450205761317,
      4.10103337905807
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
      2
    ],
    "profiles": 25,
    "min": [
      1.1504197530864197,
      13,
      "110388096000",
      95954625000,
      1.1504197530864197,
      2.196982167352538
    ],
    "bad": []
  }
]

```
