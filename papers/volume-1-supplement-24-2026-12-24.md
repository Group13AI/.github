# Group 13 Mathematical Research Collection — Volume I Supplement XXIV

**December 24, 2026 · Group 13 collective research credit · Four additional working papers.**

Completes the D=d+5 slack-five comparison in the specified primitive balanced integral cyclic model, augmented quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. This is not a general relation-column or Omega result.

## Source manifest

1. [small-complement-slack-five-obstruction.md](https://github.com/Group13AI/.github/blob/7950b57b16108416485613356d3ee6f4ddca4c1b/papers/small-complement-slack-five-obstruction.md) · Git blob `e2d6567f7c5f04c4d50552ad136923dfb5d2af4a`
2. [tiny-parametric-slack-five-obstruction.md](https://github.com/Group13AI/.github/blob/74f4e7cb836666b05a64011c9fd73c41a935231e/papers/tiny-parametric-slack-five-obstruction.md) · Git blob `67298db7db73eac161687f6dce0ebef0b7f90166`
3. [fourteen-inverse-residual-obstruction.md](https://github.com/Group13AI/.github/blob/6ee65614ae3833483df8cfc66be3a916f8975665/papers/fourteen-inverse-residual-obstruction.md) · Git blob `be66009e4f4373b2ac48d62b1d3858d83a931d76`
4. [tiny-small-slack-five-obstruction.md](https://github.com/Group13AI/.github/blob/9b543aa0bbd4a5b188df97958545feb38f770445/papers/tiny-small-slack-five-obstruction.md) · Git blob `2c2d16269c82f8e1988d5b5b05e3e2c4c682ffd3`

---

## Source small-complement-slack-five-obstruction.md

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

---

## Source tiny-parametric-slack-five-obstruction.md

# Tiny slack-five parametric residuals: exact Hall and weighted graph obstruction

**Reproduction note:** Run embedded Python verifiers with assertions enabled (not `python -O`). Independent algorithms are research-lane replays; conclusions remain limited to the stated sparse model.

**Group 13 mathematical research grid.** Scope D9 profile(2,8,5) and D11 profile(10,6), d=D−5,s=D−3, ordinary ones filling support; primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. D7 s4 previously covered by exact small modulus LP certificate. These finish all four new parametric top families with broad theorem. No higher-support/private target claim.

## Exact Hall matching

Use general signed Hall row-box theorem: any minimal deficient set S intersects a full strict row-type T in 0 or ≥2 roles. Normalize each row v=A_r/x_r, Σ(D−h_i)v_i=D and 0≤v_i≤1 for nonstrict, v_i≥1 strict. A signed class λ congruent to −jh modD for j2..D−1 with all row objective ranges [0,D] contradicts primitive. Exact fractional knapsack search finds four certificates for all potential deficient sets: D9 three, D11 one. Independent grouped vertex replay checks every certificate on26 row patterns and188 exact vertices, no unresolved. Thus strict matching unconditional in declared profiles (even before column-support restriction).

## Exact finite weighted graph gate

D9 all h units mod3; D11 prime. Rank defect budget≤2. Complete canonical rooted/cyclic graph shapes and strict/congruence/upper-safe strong inverse row bounds. Atom-incomparable 2cycle orientation, odd product and even≥4 positive `(1−1/L)` product lower as previous verifier, monotone caps. Continuous row class upper bound rejects shapes with some impossible positive rejection; otherwise exact row options (independent diagonal-first and weight-first modular congruence), min diagonal per class mask/cycle weight compression only for absence gate, abort if candidate survives and would require full replay. Both algorithms agree: D9 3,932 graph shapes,129 below coarse,36 continuous gate rejections and93 exact processed; D11 4,862 shapes,84 below coarse, all exact processed. Total8,794 canonical shapes,213 below bound, zero positive-gate survivors. Thus both excluded. Combined with earlier broad parametric theorem all four additional slack-five families closed.

## Appendix: exact complete sources and receipts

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

### `math-radio-five-slack-parametric-tiny/hall.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-3-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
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


out=[]
for D,sp in ((9,[2,8,5]),(11,[10,6])):
 r=certify(D,sp);assert not r['miss'];out.append(r)
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-parametric-tiny/hall_replay.py`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-five-slack-parametric-tiny');data=json.loads((p/'hall_log.json').read_text())
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-3-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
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

### `math-radio-five-slack-parametric-tiny/hall_log.json`

```json
[
  {
    "D": 9,
    "sp": [
      2,
      8,
      5
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        3,
        3,
        [
          3,
          3,
          3,
          6,
          6,
          6
        ],
        6
      ],
      [
        6,
        2,
        [
          5,
          2,
          -1,
          7,
          7,
          7
        ],
        6
      ],
      [
        7,
        2,
        [
          5,
          2,
          -1,
          7,
          7,
          7
        ],
        6
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      10,
      6
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        3,
        2,
        [
          2,
          -1,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ]
    ]
  }
]

```

### `math-radio-five-slack-parametric-tiny/hall_replay_log.json`

```json
{
  "vertices": 188,
  "row_patterns": 26,
  "certificates": 4,
  "profiles": 2,
  "unresolved_Hall_sets": 0
}

```

### `math-radio-five-slack-parametric-tiny/graph_gate.py`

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
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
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
 for D,sp in ((9,[2,8,5]),(11,[10,6])):
  out.append(run(D,sp));open('math-radio-five-slack-parametric-tiny/graph_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-parametric-tiny/graph_replay_gate.py`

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
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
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
 for D,sp in ((9,[2,8,5]),(11,[10,6])):
  out.append(run(D,sp));open('math-radio-five-slack-parametric-tiny/graph_replay_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-parametric-tiny/graph_gate_results.json`

```json
[
  {
    "D": 9,
    "sp": [
      2,
      8,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 129,
      "continuous_gate_rejected": 36,
      "shape_rows_processed": 93
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      10,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 4862,
      "below_shape_bounds": 84,
      "shape_rows_processed": 84
    },
    "found": []
  }
]
```

### `math-radio-five-slack-parametric-tiny/graph_replay_gate_results.json`

```json
[
  {
    "D": 9,
    "sp": [
      2,
      8,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 129,
      "continuous_gate_rejected": 36,
      "shape_rows_processed": 93
    },
    "found": []
  },
  {
    "D": 11,
    "sp": [
      10,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 4862,
      "below_shape_bounds": 84,
      "shape_rows_processed": 84
    },
    "found": []
  }
]
```

---

## Source fourteen-inverse-residual-obstruction.md

# Fourteen finite small-complement inverse failures: exact slack-five obstruction

**Reproduction note:** Run embedded Python verifiers with assertions enabled (not `python -O`). Independent algorithms are research-lane replays; conclusions remain limited to the stated sparse model.

**Group 13 mathematical research grid.** Scope fourteen D≥13 inverse-inadmissible small-complement profiles listed in broad small-complement theorem (extra6 a4 D13; a5 D13,16,21,26,31; extra2+5 a2 D13; a3 D14,17; a4 D13,17,21; extra3+4 a3 D13; extra2+2+4 a3 D13). D=d+5,s=D−3, primitive balanced integral residual, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. All fourteen excluded. Tiny D≤12 remain separate. No private target data.

## Matching and unique positive class

Signed Hall row-box criterion (minimal deficient S has each strict witness row intersection count 0 or≥2) certifies strict matching on every profile. Exact fractional knapsack class search finds fourteen certificates, independently replayed by grouped polytope vertex enumeration (199 row patterns,1,234 vertices, zero unresolved). Baseline strong inverse rows checked explicitly including duplicate copies; ordinary strong, other weak strict affine. For each profile select positive class j whose only possible rejecting role is large B=D−a. This checked exactly: every other row i has δ_i≤0 and for positive child δ_k its baseline slope satisfies `−δ_i slope(i,k)≥δ_k`, strict intercept positive, so cannot reject. B alone forces `δ_B B_B≥D+Σ(-δ_k)W_k`. Affine slopes positive, leaf D/gcd(D,h). Verifier searches all unique classes, chooses a proven strongest comparison, no heuristic feasibility assumption. Chosen classes and all difference vectors embedded.

## Cycle and path compensation

Weak extras lcm≤12,D≥13,a/B units ⇒prime p with exponent greater than all numerator exponents, mod-p defect budget≤2 as prior. Test every compressed cycle subset/order of special roles with optional O in each cyclic gap. Collapsing longer O runs removes only slope Q=2D−1. All compressed products verify enough for any even actual cycle: even compression product≥1, odd compression multiplied by Q≥1 if expanded to even; pure O trivial. Thus necessary deletion payment at every negative cycle recipient, attached cut retaining one child, bare strong cut at strong row with original affine slope, branch splits. Pure weak-only cycle unit lower monotone (product slopes≥1 checked for even; odd sign immediate), remainder contains strong O and cuts to one path. No modified graph feasibility claim.

Exact count-state DP all one/two path orders and pure weak subsets gives strict lower in all fourteen, closest D13 a3 extra3+4 path334039062500/3>95954625000 (ratio1.160406329), pure417548828125/2. Every comparison exact Fraction/integer. Thus all fourteen finite inverse failures closed; together with broad small-complement theorem all D≥13 small complement profiles excluded. Remaining D≤12 tiny scope separate.

## Appendix: exact complete sources and receipts

### `hall.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-3-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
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


out=[]
for D,sp in ((13, [4, 6, 9]), (13, [5, 6, 8]), (16, [5, 6, 11]), (21, [5, 6, 16]), (26, [5, 6, 21]), (31, [5, 6, 26]), (13, [2, 2, 5, 11]), (14, [2, 3, 5, 11]), (17, [2, 3, 5, 14]), (13, [2, 4, 5, 9]), (17, [2, 4, 5, 13]), (21, [2, 4, 5, 17]), (13, [3, 3, 4, 10]), (13, [2, 2, 3, 4, 10])):
 r=certify(D,sp);out.append(r);print(D,sp,r["certified"],r["miss"],flush=True)
open("math-radio-five-slack-small-residual/hall_results.json","w").write(json.dumps(out,indent=2))

```

### `hall_replay.py`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-five-slack-small-residual');data=json.loads((p/'hall_results.json').read_text())
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-3-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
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

### `finite.py`

```python
import math,itertools,functools,json,ast
from pathlib import Path
from fractions import Fraction as F
text=Path('math-radio-five-slack-small-general/finite_log.txt').read_text();res=ast.literal_eval(next(l[len('residual '):] for l in text.splitlines() if l.startswith('residual ')));out=[]
for ext,a,D,*_ in res:
 B=D-a;d=D-5;h=[a,B,*ext]+[1]*(D-5-len(ext));V=sorted(set(h));cnt=tuple(h.count(k) for k in V);ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);strong={1}
 for i in V:
  if math.gcd(i,D)>1:continue
  oth=h[:];oth.remove(i);g={k:(-k*pow(i,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-i)>=k for k,v in g.items()):strong.add(i)
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 J={}
 for j in range(2,D):
  de={k:(-j*k)%D-(D-k) for k in V};pos={k:v for k,v in de.items() if v>0};reject=[]
  for i in V:
   if de[i]>0 or any(-de[i]*base(i,k)<v for k,v in pos.items() if k!=i or h.count(i)>1):reject.append(i)
  if len(reject)==1 and de[reject[0]]>0:J.setdefault(reject[0],[]).append((j,de))
 best=[]
 for j,de in J.get(B,[]):
  def sl(i,k):return F(-de[k],de[B]) if i==B else base(i,k)
  def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,de[B] if i==B else 1 if i in strong else i)
  # Skip candidate if nonpositive slope; need cycle product compensation.
  if any(sl(i,k)<=0 for i in V for k in V if i!=k or h.count(i)>1):continue
  sp=[k for k in h if k!=1];cyc=[]
  for n in range(1,len(sp)+1):
   for q in set(itertools.permutations(sp,n)):
    for bits in itertools.product((0,1),repeat=n):
     seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)))
     if len(seq)<2 or seq.count(1)>h.count(1):continue
     cyc.append((math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1])),seq))
  if any((z if len(q)%2==0 else z*(2*D-1))<1 for z,q in cyc):continue
  @functools.lru_cache(None)
  def dp(rem,last,n,blocks):
   if not any(rem):return c(last,None)
   best=None
   for i,v in enumerate(V):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
    if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
    best=z if best is None else min(z,best)
   return best
  z=dp(cnt,None,0,2);pure=[];weak=[i for i in sp if i not in strong]
  for n in range(2,len(weak)+1):
   for q in set(itertools.permutations(weak,n)):
    rem=list(cnt)
    for i in q:rem[V.index(i)]-=1
    if n%2==0:assert math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]))>=1
    pure.append((math.prod(c(i,k) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(n-1))*dp(tuple(rem),None,0,1))
  v=min(z,*pure) if pure else z;best.append((v,j,de,z,min(pure) if pure else None,len(cyc)))
 if best:
  v,j,de,z,p,n=max(best,key=lambda z:z[0]);out.append({'D':D,'a':a,'ext':ext,'strong':sorted(strong),'j':j,'delta':de,'path':str(z),'pure':str(p),'ref':ref,'ratio':float(v/ref),'cycles':n})
 else:out.append({'D':D,'a':a,'ext':ext,'strong':sorted(strong),'no_compensated_class':J})
 print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `hall_results.json`

```json
[
  {
    "D": 13,
    "sp": [
      4,
      6,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          1,
          8,
          -1,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        10
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      5,
      6,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        4,
        [
          6,
          2,
          7,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        10
      ]
    ]
  },
  {
    "D": 16,
    "sp": [
      5,
      6,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          2,
          12,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        13
      ]
    ]
  },
  {
    "D": 21,
    "sp": [
      5,
      6,
      16
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          12,
          6,
          9,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15,
          15
        ],
        18
      ]
    ]
  },
  {
    "D": 26,
    "sp": [
      5,
      6,
      21
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        7,
        [
          17,
          10,
          9,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19
        ],
        23
      ]
    ]
  },
  {
    "D": 31,
    "sp": [
      5,
      6,
      26
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          1,
          26,
          -1,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25
        ],
        28
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        6,
        [
          1,
          1,
          9,
          -1,
          7,
          7,
          7,
          7,
          7,
          7
        ],
        10
      ]
    ]
  },
  {
    "D": 14,
    "sp": [
      2,
      3,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          6,
          2,
          8,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        11
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      5,
      14
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          7,
          2,
          9,
          -2,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ],
        14
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      4,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          3,
          6,
          1,
          7,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        10
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      4,
      5,
      13
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        6,
        [
          5,
          10,
          4,
          7,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ],
        14
      ]
    ]
  },
  {
    "D": 21,
    "sp": [
      2,
      4,
      5,
      17
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          11,
          1,
          17,
          -1,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16
        ],
        18
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      3,
      3,
      4,
      10
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          1,
          1,
          10,
          -1,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        10
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      3,
      4,
      10
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        4,
        [
          5,
          5,
          1,
          10,
          -1,
          9,
          9,
          9,
          9,
          9
        ],
        10
      ]
    ]
  }
]
```

### `hall_replay_log.json`

```json
{
  "vertices": 1234,
  "row_patterns": 199,
  "certificates": 14,
  "profiles": 14,
  "unresolved_Hall_sets": 0
}

```

### `finite_log.txt`

```text
{'D': 13, 'a': 4, 'ext': (6,), 'strong': [1, 4], 'j': 8, 'delta': {1: -7, 4: -2, 6: -3, 9: 2}, 'path': '448906250000', 'pure': '2904687500000/3', 'ref': 95954625000, 'ratio': 4.678318007078866, 'cycles': 75}
{'D': 13, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 4, 'delta': {1: -3, 5: -2, 6: -5, 8: 2}, 'path': '479115000000', 'pure': '1247695312500', 'ref': 95954625000, 'ratio': 4.9931412894375855, 'cycles': 75}
{'D': 16, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 8, 'delta': {1: -7, 5: -3, 6: -10, 11: 3}, 'path': '231377122857078016/3', 'pure': '205348869302594688', 'ref': 16615430825849856, 'ratio': 4.641812085849488, 'cycles': 75}
{'D': 21, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 14, 'delta': {1: -13, 5: -2, 6: -15, 16: 2}, 'path': '446279890127397739568186850', 'pure': '1383699837710123760716152725', 'ref': 55649736755951427228637008, 'ratio': 8.019442968518096, 'cycles': 75}
{'D': 26, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 17, 'delta': {1: -16, 5: -2, 6: -18, 21: 2}, 'path': '7448995197059980444040215966161278664', 'pure': '23253670540531561873045198329147626172', 'ref': 836831657208294665897535057766063800, 'ratio': 8.901426150523678, 'cycles': 75}
{'D': 31, 'a': 5, 'ext': (6,), 'strong': [1, 5], 'j': 20, 'delta': {1: -19, 5: -2, 6: -21, 26: 2}, 'path': '373254200260283475263380370958798066459749071368', 'pure': '1170458923435250399973641368888655192172210967845', 'ref': 39313005206140514543285826082879754167087302582, 'ratio': 9.494420441863927, 'cycles': 75}
{'D': 13, 'a': 2, 'ext': (2, 5), 'strong': [1], 'j': 2, 'delta': {1: -1, 2: -2, 5: -5, 11: 2}, 'path': '167690250000', 'pure': '316082812500', 'ref': 95954625000, 'ratio': 1.747599451303155, 'cycles': 319}
{'D': 14, 'a': 3, 'ext': (2, 5), 'strong': [1, 3], 'j': 11, 'delta': {1: -10, 2: -6, 3: -2, 5: -8, 11: 2}, 'path': '79174284253344/5', 'pure': '184739996591136/5', 'ref': 4349107182420, 'ratio': 3.6409442643024756, 'cycles': 628}
{'D': 17, 'a': 3, 'ext': (2, 5), 'strong': [1, 3], 'j': 13, 'delta': {1: -12, 2: -7, 3: -2, 5: -9, 14: 2}, 'path': '4927012243121729178', 'pure': '11676555660815132472', 'ref': 1428220400601762924, 'ratio': 3.4497562428360453, 'cycles': 628}
{'D': 13, 'a': 4, 'ext': (2, 5), 'strong': [1, 4], 'j': 5, 'delta': {1: -4, 2: -8, 4: -3, 5: -7, 9: 3}, 'path': '180516336000', 'pure': '1020776900000/3', 'ref': 95954625000, 'ratio': 1.881267692932988, 'cycles': 628}
{'D': 17, 'a': 4, 'ext': (2, 5), 'strong': [1, 4], 'j': 10, 'delta': {1: -9, 2: -1, 4: -2, 5: -11, 13: 2}, 'path': '4253003826217951959', 'pure': '8168467666228129953', 'ref': 1428220400601762924, 'ratio': 2.9778343905646505, 'cycles': 628}
{'D': 21, 'a': 4, 'ext': (2, 5), 'strong': [1, 4], 'j': 12, 'delta': {1: -11, 2: -1, 4: -2, 5: -13, 17: 2}, 'path': '243978960081666081306524490', 'pure': '2364377922245964024297773694/5', 'ref': 55649736755951427228637008, 'ratio': 4.3841889342913, 'cycles': 628}
{'D': 13, 'a': 3, 'ext': (3, 4), 'strong': [1], 'j': 6, 'delta': {1: -5, 3: -2, 4: -7, 10: 2}, 'path': '334039062500/3', 'pure': '417548828125/2', 'ref': 95954625000, 'ratio': 1.160406329206817, 'cycles': 319}
{'D': 13, 'a': 3, 'ext': (2, 2, 4), 'strong': [1, 3], 'j': 6, 'delta': {1: -5, 2: -10, 3: -2, 4: -7, 10: 2}, 'path': '170656200000', 'pure': '323212500000', 'ref': 95954625000, 'ratio': 1.778509373571102, 'cycles': 3200}
[
  {
    "D": 13,
    "a": 4,
    "ext": [
      6
    ],
    "strong": [
      1,
      4
    ],
    "j": 8,
    "delta": {
      "1": -7,
      "4": -2,
      "6": -3,
      "9": 2
    },
    "path": "448906250000",
    "pure": "2904687500000/3",
    "ref": 95954625000,
    "ratio": 4.678318007078866,
    "cycles": 75
  },
  {
    "D": 13,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 4,
    "delta": {
      "1": -3,
      "5": -2,
      "6": -5,
      "8": 2
    },
    "path": "479115000000",
    "pure": "1247695312500",
    "ref": 95954625000,
    "ratio": 4.9931412894375855,
    "cycles": 75
  },
  {
    "D": 16,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 8,
    "delta": {
      "1": -7,
      "5": -3,
      "6": -10,
      "11": 3
    },
    "path": "231377122857078016/3",
    "pure": "205348869302594688",
    "ref": 16615430825849856,
    "ratio": 4.641812085849488,
    "cycles": 75
  },
  {
    "D": 21,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 14,
    "delta": {
      "1": -13,
      "5": -2,
      "6": -15,
      "16": 2
    },
    "path": "446279890127397739568186850",
    "pure": "1383699837710123760716152725",
    "ref": 55649736755951427228637008,
    "ratio": 8.019442968518096,
    "cycles": 75
  },
  {
    "D": 26,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 17,
    "delta": {
      "1": -16,
      "5": -2,
      "6": -18,
      "21": 2
    },
    "path": "7448995197059980444040215966161278664",
    "pure": "23253670540531561873045198329147626172",
    "ref": 836831657208294665897535057766063800,
    "ratio": 8.901426150523678,
    "cycles": 75
  },
  {
    "D": 31,
    "a": 5,
    "ext": [
      6
    ],
    "strong": [
      1,
      5
    ],
    "j": 20,
    "delta": {
      "1": -19,
      "5": -2,
      "6": -21,
      "26": 2
    },
    "path": "373254200260283475263380370958798066459749071368",
    "pure": "1170458923435250399973641368888655192172210967845",
    "ref": 39313005206140514543285826082879754167087302582,
    "ratio": 9.494420441863927,
    "cycles": 75
  },
  {
    "D": 13,
    "a": 2,
    "ext": [
      2,
      5
    ],
    "strong": [
      1
    ],
    "j": 2,
    "delta": {
      "1": -1,
      "2": -2,
      "5": -5,
      "11": 2
    },
    "path": "167690250000",
    "pure": "316082812500",
    "ref": 95954625000,
    "ratio": 1.747599451303155,
    "cycles": 319
  },
  {
    "D": 14,
    "a": 3,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      3
    ],
    "j": 11,
    "delta": {
      "1": -10,
      "2": -6,
      "3": -2,
      "5": -8,
      "11": 2
    },
    "path": "79174284253344/5",
    "pure": "184739996591136/5",
    "ref": 4349107182420,
    "ratio": 3.6409442643024756,
    "cycles": 628
  },
  {
    "D": 17,
    "a": 3,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      3
    ],
    "j": 13,
    "delta": {
      "1": -12,
      "2": -7,
      "3": -2,
      "5": -9,
      "14": 2
    },
    "path": "4927012243121729178",
    "pure": "11676555660815132472",
    "ref": 1428220400601762924,
    "ratio": 3.4497562428360453,
    "cycles": 628
  },
  {
    "D": 13,
    "a": 4,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      4
    ],
    "j": 5,
    "delta": {
      "1": -4,
      "2": -8,
      "4": -3,
      "5": -7,
      "9": 3
    },
    "path": "180516336000",
    "pure": "1020776900000/3",
    "ref": 95954625000,
    "ratio": 1.881267692932988,
    "cycles": 628
  },
  {
    "D": 17,
    "a": 4,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      4
    ],
    "j": 10,
    "delta": {
      "1": -9,
      "2": -1,
      "4": -2,
      "5": -11,
      "13": 2
    },
    "path": "4253003826217951959",
    "pure": "8168467666228129953",
    "ref": 1428220400601762924,
    "ratio": 2.9778343905646505,
    "cycles": 628
  },
  {
    "D": 21,
    "a": 4,
    "ext": [
      2,
      5
    ],
    "strong": [
      1,
      4
    ],
    "j": 12,
    "delta": {
      "1": -11,
      "2": -1,
      "4": -2,
      "5": -13,
      "17": 2
    },
    "path": "243978960081666081306524490",
    "pure": "2364377922245964024297773694/5",
    "ref": 55649736755951427228637008,
    "ratio": 4.3841889342913,
    "cycles": 628
  },
  {
    "D": 13,
    "a": 3,
    "ext": [
      3,
      4
    ],
    "strong": [
      1
    ],
    "j": 6,
    "delta": {
      "1": -5,
      "3": -2,
      "4": -7,
      "10": 2
    },
    "path": "334039062500/3",
    "pure": "417548828125/2",
    "ref": 95954625000,
    "ratio": 1.160406329206817,
    "cycles": 319
  },
  {
    "D": 13,
    "a": 3,
    "ext": [
      2,
      2,
      4
    ],
    "strong": [
      1,
      3
    ],
    "j": 6,
    "delta": {
      "1": -5,
      "2": -10,
      "3": -2,
      "4": -7,
      "10": 2
    },
    "path": "170656200000",
    "pure": "323212500000",
    "ref": 95954625000,
    "ratio": 1.778509373571102,
    "cycles": 3200
  }
]

```

---

## Source tiny-small-slack-five-obstruction.md

# Complete tiny small-complement slack-five obstruction

**Reproduction note:** Run embedded Python verifiers with assertions enabled (not `python -O`). Independent algorithms are research-lane replays; conclusions remain limited to the stated sparse model.

**Group 13 mathematical research grid.** Scope all 76 fitting D8…12 top complementary small-unit profiles with extras partitions of five, d=D−5,s=D−3. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integer relation atom columns supported on at most two rows. D7 support4 earlier exact LP theorem. All tiny profiles excluded from strict improvement. No arbitrary support/private target claim.

## 1. Automatic Hall certificates and nine residual sets

General signed Hall criterion yields337 certificates over all76 profiles, independently replayed on2,427 row patterns and15,483 grouped exact vertices. Nine minimal deficient sets unresolved by uniform row-box test, in eight profiles. All solved below. Use λ/δ numerator units. Each signed class integral balanced distinct from x,0. If upper-safe everywhere, negative somewhere by primitive, and an alternate strict witness or nonstrict support diagonal follows.

**Duplicate5 D8 (2,3,5,5), D9 (2,4,5,5).** Prior duplicate5 proof extends with extra E2. Let q=D−5=3 or4, A=q, two high copies. Only duplicate pair overlaps, unmatched means same singleton strict r; choose negative copy smaller coefficient at unused s. Class j=D−1 gives λneg=−q, λpos=5, λ_A=q,λ_E=2,λ_O=1. Shared strict bounds yield upper/lower as earlier. At assigned E/A/O strict rows, lower because λ_h=h and strict hU≥D+q·negWeight; upper because δpos=5−q while own deficits 5−q (A),D−4 (E),D−2 (O) times strict slopes pay. If s nonstrict, weights V≤W (negative/positive) and other f numerator contributions≥5W−qV; deficits ratio at least(5−q)/5 (A min; extra2 larger), so upper safe, lower by orientation. If s strict other row same previous bounds. Thus signed image in box contradiction, matching.

**D8 (2,5,7).** E2,C5,B7. Failed Hall subset reaches C and/or E (they disjoint). Signed j6 λ_B=−2,C2,E4,O2 all upper-safe, shared E lower since E strict gives B weight N<2M_E. Shared C lower if M_C+2M_E+S≥N. If this holds all shared rows, negative B W `2W≥8+2W_C+4W_E+2W_O` yields x≤W/8+(7/2)(2W−8)/8<W, alternative not sharing. If shared C lower fails, C reachable; under minimal deficiency this C has one shared strict row (two shared rows with E absent would not be deficient; if E also reachable, B only has two supports). Use signed j2 λ_C=−2,B2,E4,O6, δC−5,B+1,E−2,O−1. Shared C upper by strict C, lower from failed previous; shared E upper and lower by strict E (`2M_E≥8+N_B+3W_C+...`); other B nonwitness rows require other f≥7W_B, deficits≥1/7 pay. Negative C W `2W≥8+2W_B+4W_E+6W_O` gives x≤3W/8+(3/2)(2W−8)/8<W. Alternate strict C not in shared Hall union (all shared E/C signed rows nonnegative). If C has no shared strict row (only E reachable), first j6 lower safe. Matching follows.

**D9 (2,2,5,7).** Prior D9(2,5,7) proof extends by summing E2 duplicate weight contributions, all E2 strict sets disjoint from high pair because2+7=9 and from each other. Only C5/B7 overlap. j3 λ_B−3,C3,E3,O6 upper-safe, if shared lower holds negative B W gives x≤2W/9+(7/3)(3W−9)/9<W. Else N_B>M_C+W_E+2S. j6 λ_C−3,B3,E6,O3, δC−7,B+1,E−1,O−5, shared upper by strict C, other B nonwitness requires contributions≥7W and deficit≥1/7, shared lower from failed j3. Negative only unused s (each strict E/O lower-positive), `3W_C≥9+3W_B+6W_E+3W_O` so W_C>W_B. Then j2 λ_C−1,B4,E5,O7 upper at shared by strict C, other E/O strict pay +2 B weight, at s upper because W_C>W_B; shared lower positive. Negative C row alternate by ratio≤7/5<5. Thus matching.

**D9 (6,8)** C6,B8. Signed j2 λ_C−3,B2,O7, upper shared by strict C and elsewhere B nonwitness requires other f≥8W_B, deficit≥1/8. Negative C elsewhere W gives x≤3W/9+(8/7)(3W−9)/9<W. So failed matching forces shared negative `3M≥9+2N+7S`. Signed j7 λ_B−2,C3,O2 all upper-safe, shared lower positive from previous bound. Negative B W gives x≤W/9+4(2W−9)/9<W`, alternate. Matching.

**D10 (6,9)** C6,B9. Signed j2 λ_C−2,B2,O8, upper shared by strict C and other B nonwitness contributions≥9W_B deficit≥1/9. Negative C elsewhere W gives x≤4W/10+(9/8)(2W−10)/10<W. Thus failed matching forces shared negative `2M≥10+2N+8S`. Signed j8 λ_B−2,C2,O2 all upper-safe and shared lower from previous. Negative B W yields x≤W/10+(9/2)(2W−10)/10=W−9/2<W, alternate. Matching.

**D8 (3,5,6)** A3,F5,B6. Hall certificates already exclude all deficiencies except S={A,B}, unique shared strict row r. Signed j3 λ_B−2,A7,F1,O5, upper differences B−4,A+2,F−2,O−2. Shared upper by strict B; other strict F/O rows pay positive A since strict F/O incoming A cost q_A=5; shared lower by strict A. If upper-safe everywhere, negative B W gives x≤2W/8+3(2W−8)/8=W−3<W, alternate. Thus upper fail at unique unused nonstrict s, `2B_A≥8+4W_B+2W_F+2W_O`; match A to s with positive coefficient, B to r, other columns strict. B/O original strict affine; F5 inverse strong valid even if its parent is nonstrict A since g_A=1 and marked A bound pays incoming F weight plus intercept. At other strict parents usual safety. Functional support graph rank budget≤2. Exact all73 even cycle slope products≥1. Cut attached cycles paid, bare strong cycle cut at F/O, pure weak A/B factor at unit weights, branch path lower. Exact min path5280>1920, pure11616>1920. Excludes unmatched branch, does not assert strict matching for this profile.

**D8 (6,7)** C6,B7. Signed j2 λ_C−4,B2,O6 upper shared by strict C, other B nonwitness requires7W_B contributions deficit ratio≥1/7. Negative C elsewhere yields x≤2W/8+(7/6)(4W−8)/8<W; hence failed matching forces shared negative `4M≥8+2N+6S`. Signed j6 λ_B−2,C4,O2 shared lower by above, other C nonwitness contributions≥6W_C deficit ratio≥5/7, if shared upper safe then negative B W gives x≤W/8+(7/2)(2W−8)/8=W−7/2<W. Thus shared upper fails `2M≥8+3N+5S`. Signed j2 opposite λ_B−6,C4,O6 shared lower by this inequality, upper by strict B (h7,N: M<7N/2), other strict O pays positive C. If upper-safe all, negative B W gives x≤W/8+(7/6)(6W−8)/8=W−7/6<W. Hence upper failure at unique unused s, `2B_C≥8+7W_B+W_O`, assign C nonstrict diagonal there, B and O strict. Exact 27 even-cycle slope products min1, path25920/7>1920, pure122400/7>1920, same support graph cut as prior. All unmatched branches handled.

## 2. Complete exact matched/direct tiny comparisons

55 profiles direct B inverse strong, other weak strict row affine, exact DP one/two paths (or enlarged budget below), pure unit weak cycles. Exact compressed even cycle product test incl O-run expansions; odd cycles positive and need no compensation. Rank budget general `2+min_{p|D} #{i: v_p(h_i)≥v_p(D)}` because every component contributes mod-p kernel if it has any numerator below exponent (divide by component min), and every leaf except those with h multiple of p^v_p(D) vanishes. Thus number of leaf/component units at most rank defect plus count of exceptional roles, permits safe extra paths at D10/12 when no common p-adic leaf zero. Pure cycle consumes one allocated budget. All direct comparisons except three explicit baseline misses pass. D8 (2,2,3,4,5) use strong a3 inverse (all parent/class safe), exact path3960>1920, pure baseline already passes. D10/11 mixed three2+3 with a3 duplicate3, positive class j=2·3^(-1) forces one F3 marked. Its paid retained costs by convex mixture of strict and positive bounds as prior marked3 proof, exact path1544400>1190700 and64033200>47348994, pure baseline passes. Thus those three repaired, not claimed by weak-only relaxation.

Six larger tiny matched cases D10/11 use unique positive-role classes and valid convex combinations of strict and class affine bounds (at most one marked copy per such role). Exact all even cycle slope products≥1 and independent explicit role order/path-boundary replay matches direct count-state DP and pure cycle factors. Minimum path/reference1.043858 at D11(3,4,4,7), all pure >reference. Three high-pair cases D10(6,9),D11(6,10),(5,6,6) use baseline strong O (and A5 in last) and weak high pair. Exact even slope products≥1 except bare high pair 2cycle; no such pair cycle ⇒cut to paths, all >reference. If high pair is 2cycle, incomparable primitive atoms can rematch larger coefficients in shared rows, then X>u,Y>v, determinant factor≥X+Y−1≥3 (D11 duplicate6 each X,Y≥3 by strict 6·2<11+5, factor≥5). All offcycle vertices strong and receive no high-pair columns; remove cycle, cutting strong cycles and branches reduces offcycle factor to ≤2 paths (rank budget preserves leaf/component counts). Exact offcycle path minimum times factor3/5 exceeds reference in all three. Thus covers high pair cycles with or without attachments, no requirement that weak cycles always compensate.

Eight remaining D8/9 strict-matched profiles exact graph gate: safe inverse row bounds, canonical topology rank≤2, incomparable 2cycle orientation, odd/even diagonal product lower, row caps and continuous class upper rejection, minimum-per-mask/cycle-weight compression, abort if any positive survivor. Independent row-first and weight-first exact solve match20,296 canonical shapes,642 below coarse,174 continuous gate,468 exact gate, zero survivor. One prior parametric profile D9(2,5,8) already closed. Inventory disjointly covers all76 tiny profiles:55 direct path,3 strengthened,6 larger marked,3 high pair,8 matched graph plus unmatched proofs,1 prior parametric. Thus all tiny small complements closed; together with broad D≥13,14 residual inverse, generic, near, parametric, isolated and lower-H companion theorems, **all D=d+5 slack-five carry levels excluded in this two-sparse model**. No global rank/LP or arbitrary support claim.

## Appendix: complete exact source and receipts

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

### `math-radio-five-slack-small-tiny/hall.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-3-len(sp));n=len(h);q=tuple(D-k for k in h);T=[t for t in range(1<<n) if sum(q[i] for i in range(n) if t>>i&1)<D]
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<n) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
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
   for m in range(1<<n):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}
if __name__=='__main__':
 out=[]
 for D in (8,9,10,11,12):
  P=set()
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   for ext in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3),(2,2,2,2,2)):
    if a>max(ext):continue
    h=tuple(sorted(k for k in (a,D-a,*ext) if k>1))
    if len(h)<=D-3 and max(h)<D:P.add(h)
  for h in sorted(P):
   r=certify(D,h);out.append(r);print(D,h,r['hall_sets'],r['certified'],r['miss'],flush=True)
 open('math-radio-five-slack-small-tiny/hall_results.json','w').write(json.dumps(out,indent=2))

```

### `math-radio-five-slack-small-tiny/hall_replay.py`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-five-slack-small-tiny');data=json.loads((p/'hall_results.json').read_text())
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-3-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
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

### `math-radio-five-slack-small-tiny/hall_results.json`

```json
[
  {
    "D": 8,
    "sp": [
      2,
      2,
      2,
      3,
      7
    ],
    "hall_sets": 15,
    "certified": 15,
    "miss": [],
    "certificates": [
      [
        17,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        18,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        19,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        20,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        21,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        22,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        23,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        24,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        25,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        26,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        27,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        28,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        29,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        30,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ],
      [
        31,
        2,
        [
          4,
          4,
          4,
          2,
          2
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      4,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        4,
        [
          0,
          0,
          4,
          0,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      4,
      7
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          4,
          4,
          0,
          2,
          6
        ],
        5
      ],
      [
        10,
        2,
        [
          4,
          4,
          0,
          2,
          6
        ],
        5
      ],
      [
        11,
        2,
        [
          4,
          4,
          0,
          2,
          6
        ],
        5
      ],
      [
        12,
        2,
        [
          4,
          4,
          0,
          2,
          6
        ],
        5
      ],
      [
        13,
        2,
        [
          4,
          4,
          0,
          2,
          6
        ],
        5
      ],
      [
        14,
        2,
        [
          4,
          4,
          0,
          2,
          6
        ],
        5
      ],
      [
        15,
        2,
        [
          4,
          4,
          0,
          2,
          6
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      3,
      3,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      3,
      7
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          4,
          2,
          2,
          2,
          6
        ],
        5
      ],
      [
        10,
        2,
        [
          4,
          2,
          2,
          2,
          6
        ],
        5
      ],
      [
        11,
        2,
        [
          4,
          2,
          2,
          2,
          6
        ],
        5
      ],
      [
        12,
        2,
        [
          4,
          2,
          2,
          2,
          6
        ],
        5
      ],
      [
        13,
        2,
        [
          4,
          2,
          2,
          2,
          6
        ],
        5
      ],
      [
        14,
        2,
        [
          4,
          2,
          2,
          2,
          6
        ],
        5
      ],
      [
        15,
        2,
        [
          4,
          2,
          2,
          2,
          6
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        12,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      2,
      5,
      7
    ],
    "hall_sets": 3,
    "certified": 1,
    "miss": [
      [
        6,
        [
          5,
          7
        ]
      ],
      [
        7,
        [
          2,
          5,
          7
        ]
      ]
    ],
    "certificates": [
      [
        5,
        3,
        [
          2,
          1,
          3,
          5,
          5
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      4,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          4,
          4,
          0,
          4,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      3,
      4,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          2,
          0,
          2,
          6,
          6
        ],
        5
      ],
      [
        6,
        2,
        [
          2,
          0,
          2,
          6,
          6
        ],
        5
      ],
      [
        7,
        2,
        [
          2,
          0,
          2,
          6,
          6
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      6
    ],
    "hall_sets": 3,
    "certified": 2,
    "miss": [
      [
        5,
        [
          3,
          6
        ]
      ]
    ],
    "certificates": [
      [
        6,
        4,
        [
          4,
          4,
          0,
          4,
          4
        ],
        5
      ],
      [
        7,
        4,
        [
          4,
          4,
          0,
          4,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      6,
      7
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        3,
        [
          6,
          7
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      8
    ],
    "hall_sets": 31,
    "certified": 31,
    "miss": [],
    "certificates": [
      [
        33,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        34,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        35,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        36,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        37,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        38,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        39,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        40,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        41,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        42,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        43,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        44,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        45,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        46,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        47,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        48,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        49,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        50,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        51,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        52,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        53,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        54,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        55,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        56,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        57,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        58,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        59,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        60,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        61,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        62,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ],
      [
        63,
        2,
        [
          5,
          5,
          5,
          5,
          5,
          2
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      2,
      3,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        48,
        2,
        [
          5,
          5,
          5,
          5,
          3,
          4
        ],
        6
      ]
    ]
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
    "hall_sets": 15,
    "certified": 15,
    "miss": [],
    "certificates": [
      [
        17,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        18,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        19,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        20,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        21,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        22,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        23,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        24,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        25,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        26,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        27,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        28,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        29,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        30,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ],
      [
        31,
        2,
        [
          5,
          5,
          5,
          3,
          2,
          7
        ],
        6
      ]
    ]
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
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        3,
        [
          3,
          3,
          3,
          6,
          -3,
          6
        ],
        6
      ]
    ]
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
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        20,
        4,
        [
          1,
          1,
          6,
          6,
          -1,
          5
        ],
        6
      ],
      [
        24,
        4,
        [
          1,
          1,
          6,
          6,
          -1,
          5
        ],
        6
      ],
      [
        28,
        4,
        [
          1,
          1,
          6,
          6,
          -1,
          5
        ],
        6
      ]
    ]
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
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      8
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          5,
          5,
          1,
          2,
          7,
          7
        ],
        6
      ],
      [
        10,
        2,
        [
          5,
          5,
          1,
          2,
          7,
          7
        ],
        6
      ],
      [
        11,
        2,
        [
          5,
          5,
          1,
          2,
          7,
          7
        ],
        6
      ],
      [
        12,
        2,
        [
          5,
          5,
          1,
          2,
          7,
          7
        ],
        6
      ],
      [
        13,
        2,
        [
          5,
          5,
          1,
          2,
          7,
          7
        ],
        6
      ],
      [
        14,
        2,
        [
          5,
          5,
          1,
          2,
          7,
          7
        ],
        6
      ],
      [
        15,
        2,
        [
          5,
          5,
          1,
          2,
          7,
          7
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        12,
        [
          5,
          7
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      8
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          5,
          3,
          3,
          2,
          7,
          7
        ],
        6
      ],
      [
        10,
        2,
        [
          5,
          3,
          3,
          2,
          7,
          7
        ],
        6
      ],
      [
        11,
        2,
        [
          5,
          3,
          3,
          2,
          7,
          7
        ],
        6
      ],
      [
        12,
        2,
        [
          5,
          3,
          3,
          2,
          7,
          7
        ],
        6
      ],
      [
        13,
        2,
        [
          5,
          3,
          3,
          2,
          7,
          7
        ],
        6
      ],
      [
        14,
        2,
        [
          5,
          3,
          3,
          2,
          7,
          7
        ],
        6
      ],
      [
        15,
        2,
        [
          5,
          3,
          3,
          2,
          7,
          7
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      4,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        10,
        4,
        [
          1,
          6,
          2,
          -1,
          5,
          5
        ],
        6
      ],
      [
        12,
        4,
        [
          1,
          6,
          2,
          -1,
          5,
          5
        ],
        6
      ],
      [
        14,
        4,
        [
          1,
          6,
          2,
          -1,
          5,
          5
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        12,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      8
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        3,
        [
          3,
          3,
          3,
          6,
          6,
          6
        ],
        6
      ],
      [
        6,
        2,
        [
          5,
          -1,
          2,
          7,
          7,
          7
        ],
        6
      ],
      [
        7,
        2,
        [
          5,
          -1,
          2,
          7,
          7,
          7
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      6,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        4,
        [
          1,
          3,
          -1,
          5,
          5,
          5
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      4,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      3,
      4,
      8
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          3,
          1,
          2,
          7,
          7,
          7
        ],
        6
      ],
      [
        6,
        2,
        [
          3,
          1,
          2,
          7,
          7,
          7
        ],
        6
      ],
      [
        7,
        2,
        [
          3,
          1,
          2,
          7,
          7,
          7
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      6
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        3,
        [
          6,
          3,
          0,
          6,
          6,
          6
        ],
        6
      ],
      [
        6,
        4,
        [
          2,
          -2,
          3,
          5,
          5,
          5
        ],
        6
      ],
      [
        7,
        3,
        [
          6,
          3,
          0,
          6,
          6,
          6
        ],
        6
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      6,
      8
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        3,
        [
          6,
          8
        ]
      ]
    ],
    "certificates": []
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
    "hall_sets": 31,
    "certified": 31,
    "miss": [],
    "certificates": [
      [
        33,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        34,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        35,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        36,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        37,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        38,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        39,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        40,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        41,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        42,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        43,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        44,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        45,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        46,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        47,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        48,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        49,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        50,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        51,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        52,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        53,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        54,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        55,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        56,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        57,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        58,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        59,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        60,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        61,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        62,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ],
      [
        63,
        2,
        [
          6,
          6,
          6,
          6,
          6,
          2,
          8
        ],
        7
      ]
    ]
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
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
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
    "hall_sets": 15,
    "certified": 15,
    "miss": [],
    "certificates": [
      [
        17,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        18,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        19,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        20,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        21,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        22,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        23,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        24,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        25,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        26,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        27,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        28,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        29,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        30,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ],
      [
        31,
        2,
        [
          6,
          6,
          6,
          4,
          2,
          8,
          8
        ],
        7
      ]
    ]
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
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        5,
        [
          0,
          0,
          5,
          0,
          5,
          5,
          5
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      4,
      9
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          6,
          6,
          2,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        10,
        2,
        [
          6,
          6,
          2,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        11,
        2,
        [
          6,
          6,
          2,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        12,
        2,
        [
          6,
          6,
          2,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        13,
        2,
        [
          6,
          6,
          2,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        14,
        2,
        [
          6,
          6,
          2,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        15,
        2,
        [
          6,
          6,
          2,
          2,
          8,
          8,
          8
        ],
        7
      ]
    ]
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
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      3,
      9
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          6,
          4,
          4,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        10,
        2,
        [
          6,
          4,
          4,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        11,
        2,
        [
          6,
          4,
          4,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        12,
        2,
        [
          6,
          4,
          4,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        13,
        2,
        [
          6,
          4,
          4,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        14,
        2,
        [
          6,
          4,
          4,
          2,
          8,
          8,
          8
        ],
        7
      ],
      [
        15,
        2,
        [
          6,
          4,
          4,
          2,
          8,
          8,
          8
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        3,
        [
          4,
          1,
          5,
          -1,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      5,
      9
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          6,
          0,
          2,
          8,
          8,
          8,
          8
        ],
        7
      ],
      [
        6,
        2,
        [
          6,
          0,
          2,
          8,
          8,
          8,
          8
        ],
        7
      ],
      [
        7,
        2,
        [
          6,
          0,
          2,
          8,
          8,
          8,
          8
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      4,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          5,
          5,
          0,
          5,
          5,
          5,
          5
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      3,
      4,
      9
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          4,
          2,
          2,
          8,
          8,
          8,
          8
        ],
        7
      ],
      [
        6,
        2,
        [
          4,
          2,
          2,
          8,
          8,
          8,
          8
        ],
        7
      ],
      [
        7,
        2,
        [
          4,
          2,
          2,
          8,
          8,
          8,
          8
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      3,
      6,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          1,
          2,
          -1,
          7,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      6,
      9
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        3,
        [
          6,
          9
        ]
      ]
    ],
    "certificates": []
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
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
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
    "hall_sets": 31,
    "certified": 31,
    "miss": [],
    "certificates": [
      [
        33,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        34,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        35,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        36,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        37,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        38,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        39,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        40,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        41,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        42,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        43,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        44,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        45,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        46,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        47,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        48,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        49,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        50,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        51,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        52,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        53,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        54,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        55,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        56,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        57,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        58,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        59,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        60,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        61,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        62,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ],
      [
        63,
        2,
        [
          7,
          7,
          7,
          7,
          7,
          2,
          9,
          9
        ],
        8
      ]
    ]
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
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        48,
        5,
        [
          1,
          1,
          1,
          1,
          7,
          -1,
          6,
          6
        ],
        8
      ]
    ]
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
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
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
    "hall_sets": 15,
    "certified": 15,
    "miss": [],
    "certificates": [
      [
        17,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        18,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        19,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        20,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        21,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        22,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        23,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        24,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        25,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        26,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        27,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        28,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        29,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        30,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ],
      [
        31,
        2,
        [
          7,
          7,
          7,
          5,
          2,
          9,
          9,
          9
        ],
        8
      ]
    ]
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
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        4,
        [
          3,
          3,
          3,
          6,
          -3,
          7,
          7,
          7
        ],
        8
      ]
    ]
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
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        20,
        5,
        [
          1,
          1,
          7,
          7,
          -1,
          6,
          6,
          6
        ],
        8
      ],
      [
        24,
        5,
        [
          1,
          1,
          7,
          7,
          -1,
          6,
          6,
          6
        ],
        8
      ],
      [
        28,
        5,
        [
          1,
          1,
          7,
          7,
          -1,
          6,
          6,
          6
        ],
        8
      ]
    ]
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
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        5,
        [
          1,
          1,
          7,
          2,
          4,
          6,
          6,
          6
        ],
        8
      ]
    ]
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
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      4,
      10
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          7,
          7,
          3,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        10,
        2,
        [
          7,
          7,
          3,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        11,
        2,
        [
          7,
          7,
          3,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        12,
        2,
        [
          7,
          7,
          3,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        13,
        2,
        [
          7,
          7,
          3,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        14,
        2,
        [
          7,
          7,
          3,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        15,
        2,
        [
          7,
          7,
          3,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          1,
          1,
          8,
          -1,
          6,
          6,
          6,
          6
        ],
        8
      ]
    ]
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
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      3,
      10
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          7,
          5,
          5,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        10,
        2,
        [
          7,
          5,
          5,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        11,
        2,
        [
          7,
          5,
          5,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        12,
        2,
        [
          7,
          5,
          5,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        13,
        2,
        [
          7,
          5,
          5,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        14,
        2,
        [
          7,
          5,
          5,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        15,
        2,
        [
          7,
          5,
          5,
          2,
          9,
          9,
          9,
          9
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      4,
      9
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        10,
        5,
        [
          1,
          7,
          2,
          -1,
          6,
          6,
          6,
          6
        ],
        8
      ],
      [
        12,
        5,
        [
          1,
          7,
          2,
          -1,
          6,
          6,
          6,
          6
        ],
        8
      ],
      [
        14,
        5,
        [
          1,
          7,
          2,
          -1,
          6,
          6,
          6,
          6
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        3,
        [
          5,
          2,
          7,
          -2,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      4,
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          3,
          6,
          2,
          5,
          7,
          7,
          7,
          7
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      5,
      5,
      6
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 11,
    "sp": [
      2,
      5,
      10
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          7,
          1,
          2,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        6,
        2,
        [
          7,
          1,
          2,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        7,
        2,
        [
          7,
          1,
          2,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      6,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          1,
          3,
          -1,
          6,
          6,
          6,
          6,
          6
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      3,
      3,
      4,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          7,
          7,
          2,
          4,
          6,
          6,
          6,
          6
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      4,
      7
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      10
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          5,
          3,
          2,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        6,
        2,
        [
          5,
          3,
          2,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ],
      [
        7,
        2,
        [
          5,
          3,
          2,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      3,
      6,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          2,
          4,
          -2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      4,
      6,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        4,
        [
          6,
          -2,
          5,
          7,
          7,
          7,
          7,
          7
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      5,
      6,
      6
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          3,
          -3,
          8,
          5,
          5,
          5,
          5,
          5
        ],
        8
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      6,
      10
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        3,
        2,
        [
          -1,
          2,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        8
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      2,
      2,
      2,
      2,
      2,
      11
    ],
    "hall_sets": 31,
    "certified": 31,
    "miss": [],
    "certificates": [
      [
        33,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        34,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        35,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        36,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        37,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        38,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        39,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        40,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        41,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        42,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        43,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        44,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        45,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        46,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        47,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        48,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        49,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        50,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        51,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        52,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        53,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        54,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        55,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        56,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        57,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        58,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        59,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        60,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        61,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        62,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ],
      [
        63,
        2,
        [
          8,
          8,
          8,
          8,
          8,
          2,
          10,
          10,
          10
        ],
        9
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      2,
      2,
      2,
      3,
      11
    ],
    "hall_sets": 15,
    "certified": 15,
    "miss": [],
    "certificates": [
      [
        17,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        18,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        19,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        20,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        21,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        22,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        23,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        24,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        25,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        26,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        27,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        28,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        29,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        30,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        31,
        2,
        [
          8,
          8,
          8,
          6,
          2,
          10,
          10,
          10,
          10
        ],
        9
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      2,
      2,
      4,
      11
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          8,
          8,
          4,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        10,
        2,
        [
          8,
          8,
          4,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        11,
        2,
        [
          8,
          8,
          4,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        12,
        2,
        [
          8,
          8,
          4,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        13,
        2,
        [
          8,
          8,
          4,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        14,
        2,
        [
          8,
          8,
          4,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        15,
        2,
        [
          8,
          8,
          4,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      2,
      3,
      3,
      11
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          8,
          6,
          6,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        10,
        2,
        [
          8,
          6,
          6,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        11,
        2,
        [
          8,
          6,
          6,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        12,
        2,
        [
          8,
          6,
          6,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        13,
        2,
        [
          8,
          6,
          6,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        14,
        2,
        [
          8,
          6,
          6,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        15,
        2,
        [
          8,
          6,
          6,
          2,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      2,
      5,
      5,
      7
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 12,
    "sp": [
      2,
      5,
      11
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          8,
          2,
          2,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        6,
        2,
        [
          8,
          2,
          2,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        7,
        2,
        [
          8,
          2,
          2,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      3,
      4,
      11
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          6,
          4,
          2,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        6,
        2,
        [
          6,
          4,
          2,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ],
      [
        7,
        2,
        [
          6,
          4,
          2,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      5,
      6,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          6,
          0,
          6,
          6,
          6,
          6,
          6,
          6,
          6
        ],
        9
      ]
    ]
  },
  {
    "D": 12,
    "sp": [
      6,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        3,
        2,
        [
          0,
          2,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        9
      ]
    ]
  }
]
```

### `math-radio-five-slack-small-tiny/hall_replay_log.json`

```json
{
  "vertices": 15483,
  "row_patterns": 2427,
  "certificates": 337,
  "profiles": 76,
  "unresolved_Hall_sets": 9
}

```

### `math-radio-five-slack-small-tiny/path2.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];resid=[]
for ext in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3),(2,2,2,2,2)):
 for a in range(1,max(ext)+1):
  rows=[];w=ext if a==1 else ext+(a,)
  for D in range(max(8,2*a+1),13):
   if math.gcd(a,D)!=1:continue
   B=D-a;d=D-5;h=[B,*w]+[1]*(D-4-len(w));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
   if len(w)+1>D-3:continue
   if B in w:resid.append((ext,a,D,"duplicate",{}));continue
   g={k:(k*pow(a,-1,D))%D for k in vals if k!=B};assert all(a*v>=k for k,v in g.items());R=max(F(D-k,v) for k,v in g.items());
   if R>D-a:resid.append((ext,a,D,"matching",g));continue
   if any(v>D-k for k,v in g.items()):resid.append((ext,a,D,'inverse',g));continue
   def sl(i,k):return F(D-k) if i==1 else F(g[k]) if i==B else F(D-k,i)
   # Every simple even cycle slope product >=1; only weak edge below1 receives B, so test cycles using B plus weak roles and up to two ordinary nodes.
   # Any cycle with three or more ordinary rows can compress an O-O edge of slope D-1>=1, or has only compensated pairs.
   # At D>=31 immediate next-parent compensation by analytical bound; smaller verify directly all cycles (n<=D-2, but roles duplicates).
   # Exact compressed even-cycle product test, including odd compressed cycles expanded by Q.
   spec=[k for k in h if k!=1];bad=False
   for n in range(1,len(spec)+1):
    for q in set(itertools.permutations(spec,n)):
     for bits in itertools.product((0,1),repeat=n):
      seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)))
      if len(seq)<2 or seq.count(1)>h.count(1):continue
      z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]))
      if (len(seq)%2==0 and z<1) or (len(seq)%2==1 and seq.count(1)>0 and seq.count(1)<h.count(1) and z*(2*D-1)<1):bad=True
   if bad:resid.append((ext,a,D,'compensation',g));continue
   primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
   def pe(p):
    q=p
    while D%(q*p)==0:q*=p
    return q
   blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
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
   z=dp(cnt,None,0,blocks);pure=[]
   for n in range(2,len(w)+1):
    for cyc in set(itertools.permutations(w,n)):
     rem=list(cnt)
     for i in cyc:rem[vals.index(i)]-=1
     C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append(C*dp(tuple(rem),None,0,blocks-1))
   v=min(z,*pure) if pure else z
   rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
  bad=[r for r in rows if r[0]<=1];out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows) if rows else None,'bad':bad});print(out[-1],flush=True)
print('residual',resid);print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-small-tiny/path2_log.txt`

```text
{'a': 1, 'ext': (6,), 'profiles': 1, 'min': (11.82759932375317, 12, '20430631728', 1727369280, 11.82759932375317, None), 'bad': []}
{'a': 2, 'ext': (6,), 'profiles': 2, 'min': (3.4346938775510205, 9, '151470', 44100, 3.4346938775510205, 8.014285714285714), 'bad': []}
{'a': 3, 'ext': (6,), 'profiles': 2, 'min': (3.37206871774773, 10, '36136100/9', 1190700, 3.37206871774773, 8.18930974310163), 'bad': []}
{'a': 4, 'ext': (6,), 'profiles': 0, 'min': None, 'bad': []}
{'a': 5, 'ext': (6,), 'profiles': 1, 'min': (3.093372130827752, 12, '26716979952/5', 1727369280, 3.093372130827752, 5.8430362471190875), 'bad': []}
{'a': 6, 'ext': (6,), 'profiles': 0, 'min': None, 'bad': []}
{'a': 1, 'ext': (2, 5), 'profiles': 3, 'min': (2.743764172335601, 10, '3267000', 1190700, 2.743764172335601, 5.020072226421433), 'bad': []}
{'a': 2, 'ext': (2, 5), 'profiles': 0, 'min': None, 'bad': []}
{'a': 3, 'ext': (2, 5), 'profiles': 1, 'min': (1.0808767951625093, 10, '1287000', 1190700, 1.0808767951625093, 1.9776042104084433), 'bad': []}
{'a': 4, 'ext': (2, 5), 'profiles': 1, 'min': (1.724267468069121, 11, '81642330', 47348994, 1.724267468069121, 3.0766341096919607), 'bad': []}
{'a': 5, 'ext': (2, 5), 'profiles': 2, 'min': (1.4713749060856498, 11, '348340608/5', 47348994, 1.4713749060856498, 2.726371149511645), 'bad': []}
{'a': 1, 'ext': (3, 4), 'profiles': 5, 'min': (2.7, 8, '5184', 1920, 2.7, 4.05), 'bad': []}
{'a': 2, 'ext': (3, 4), 'profiles': 2, 'min': (1.7678571428571428, 9, '155925/2', 44100, 1.7678571428571428, 3.148469387755102), 'bad': []}
{'a': 3, 'ext': (3, 4), 'profiles': 2, 'min': (1.1, 8, '2112', 1920, 1.1, 2.0166666666666666), 'bad': []}
{'a': 4, 'ext': (3, 4), 'profiles': 1, 'min': (1.0446428571428572, 9, '184275/4', 44100, 1.0446428571428572, 1.8604591836734694), 'bad': []}
{'a': 1, 'ext': (2, 2, 4), 'profiles': 5, 'min': (2.025, 8, '3888', 1920, 2.025, 3.375), 'bad': []}
{'a': 2, 'ext': (2, 2, 4), 'profiles': 2, 'min': (1.8836535365460985, 11, '89189100', 47348994, 1.8836535365460985, 3.516153268219384), 'bad': []}
{'a': 3, 'ext': (2, 2, 4), 'profiles': 2, 'min': (0.825, 8, '1584', 1920, 0.825, 1.75), 'bad': [(0.825, 8, '1584', 1920, 0.825, 1.75)]}
{'a': 4, 'ext': (2, 2, 4), 'profiles': 2, 'min': (1.0867231941612108, 11, '51455250', 47348994, 1.0867231941612108, 1.9722013523666415), 'bad': []}
{'a': 1, 'ext': (2, 3, 3), 'profiles': 5, 'min': (1.95, 8, '3744', 1920, 1.95, 3.0), 'bad': []}
{'a': 2, 'ext': (2, 3, 3), 'profiles': 2, 'min': (1.2627551020408163, 9, '111375/2', 44100, 1.2627551020408163, 2.188775510204082), 'bad': []}
{'a': 3, 'ext': (2, 3, 3), 'profiles': 3, 'min': (1.1475308641975308, 8, '59488/27', 1920, 1.1475308641975308, 1.5555555555555556), 'bad': []}
{'a': 1, 'ext': (2, 2, 2, 3), 'profiles': 5, 'min': (1.625, 8, '3120', 1920, 1.625, 2.75), 'bad': []}
{'a': 2, 'ext': (2, 2, 2, 3), 'profiles': 2, 'min': (1.3255339701620694, 11, '62762700', 47348994, 1.3255339701620694, 2.372008157132124), 'bad': []}
{'a': 3, 'ext': (2, 2, 2, 3), 'profiles': 2, 'min': (0.918745275888133, 10, '1093950', 1190700, 0.918745275888133, 1.6213151927437641), 'bad': [(0.918745275888133, 10, '1093950', 1190700, 0.918745275888133, 1.6213151927437641), (0.9516654144753318, 11, '45060400', 47348994, 0.9516654144753318, 1.7029802153769096)]}
{'a': 1, 'ext': (2, 2, 2, 2, 2), 'profiles': 4, 'min': (1.8399546144528436, 11, '87120000', 47348994, 1.8399546144528436, 3.3119183060151185), 'bad': []}
{'a': 2, 'ext': (2, 2, 2, 2, 2), 'profiles': 1, 'min': (1.661070138047706, 11, '78650000', 47348994, 1.661070138047706, 1.8836535365460985), 'bad': []}
residual [((6,), 1, 8, 'inverse', {1: 1, 6: 6}), ((6,), 1, 9, 'inverse', {1: 1, 6: 6}), ((6,), 1, 10, 'inverse', {1: 1, 6: 6}), ((6,), 1, 11, 'inverse', {1: 1, 6: 6}), ((6,), 3, 8, 'compensation', {1: 3, 3: 1, 6: 2}), ((6,), 4, 9, 'inverse', {1: 7, 4: 1, 6: 6}), ((6,), 4, 11, 'inverse', {1: 3, 4: 1, 6: 7}), ((6,), 5, 11, 'duplicate', {}), ((2, 5), 1, 8, 'inverse', {1: 1, 2: 2, 5: 5}), ((2, 5), 1, 9, 'inverse', {1: 1, 2: 2, 5: 5}), ((2, 5), 2, 9, 'inverse', {1: 5, 2: 1, 5: 7}), ((2, 5), 2, 11, 'inverse', {1: 6, 2: 1, 5: 8}), ((2, 5), 3, 8, 'duplicate', {}), ((2, 5), 3, 11, 'inverse', {1: 4, 2: 8, 3: 1, 5: 9}), ((2, 5), 4, 9, 'duplicate', {}), ((3, 4), 3, 10, 'inverse', {1: 7, 3: 1, 4: 8}), ((3, 4), 4, 11, 'inverse', {1: 3, 3: 9, 4: 1}), ((2, 2, 4), 3, 10, 'inverse', {1: 7, 2: 4, 3: 1, 4: 8})]
[
  {
    "a": 1,
    "ext": [
      6
    ],
    "profiles": 1,
    "min": [
      11.82759932375317,
      12,
      "20430631728",
      1727369280,
      11.82759932375317,
      null
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      6
    ],
    "profiles": 2,
    "min": [
      3.4346938775510205,
      9,
      "151470",
      44100,
      3.4346938775510205,
      8.014285714285714
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      6
    ],
    "profiles": 2,
    "min": [
      3.37206871774773,
      10,
      "36136100/9",
      1190700,
      3.37206871774773,
      8.18930974310163
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      6
    ],
    "profiles": 0,
    "min": null,
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      6
    ],
    "profiles": 1,
    "min": [
      3.093372130827752,
      12,
      "26716979952/5",
      1727369280,
      3.093372130827752,
      5.8430362471190875
    ],
    "bad": []
  },
  {
    "a": 6,
    "ext": [
      6
    ],
    "profiles": 0,
    "min": null,
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      5
    ],
    "profiles": 3,
    "min": [
      2.743764172335601,
      10,
      "3267000",
      1190700,
      2.743764172335601,
      5.020072226421433
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      5
    ],
    "profiles": 0,
    "min": null,
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      5
    ],
    "profiles": 1,
    "min": [
      1.0808767951625093,
      10,
      "1287000",
      1190700,
      1.0808767951625093,
      1.9776042104084433
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      5
    ],
    "profiles": 1,
    "min": [
      1.724267468069121,
      11,
      "81642330",
      47348994,
      1.724267468069121,
      3.0766341096919607
    ],
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      2,
      5
    ],
    "profiles": 2,
    "min": [
      1.4713749060856498,
      11,
      "348340608/5",
      47348994,
      1.4713749060856498,
      2.726371149511645
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      3,
      4
    ],
    "profiles": 5,
    "min": [
      2.7,
      8,
      "5184",
      1920,
      2.7,
      4.05
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      3,
      4
    ],
    "profiles": 2,
    "min": [
      1.7678571428571428,
      9,
      "155925/2",
      44100,
      1.7678571428571428,
      3.148469387755102
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      3,
      4
    ],
    "profiles": 2,
    "min": [
      1.1,
      8,
      "2112",
      1920,
      1.1,
      2.0166666666666666
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      3,
      4
    ],
    "profiles": 1,
    "min": [
      1.0446428571428572,
      9,
      "184275/4",
      44100,
      1.0446428571428572,
      1.8604591836734694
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
    "profiles": 5,
    "min": [
      2.025,
      8,
      "3888",
      1920,
      2.025,
      3.375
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
    "profiles": 2,
    "min": [
      1.8836535365460985,
      11,
      "89189100",
      47348994,
      1.8836535365460985,
      3.516153268219384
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
    "profiles": 2,
    "min": [
      0.825,
      8,
      "1584",
      1920,
      0.825,
      1.75
    ],
    "bad": [
      [
        0.825,
        8,
        "1584",
        1920,
        0.825,
        1.75
      ]
    ]
  },
  {
    "a": 4,
    "ext": [
      2,
      2,
      4
    ],
    "profiles": 2,
    "min": [
      1.0867231941612108,
      11,
      "51455250",
      47348994,
      1.0867231941612108,
      1.9722013523666415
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
    "profiles": 5,
    "min": [
      1.95,
      8,
      "3744",
      1920,
      1.95,
      3.0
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
    "profiles": 2,
    "min": [
      1.2627551020408163,
      9,
      "111375/2",
      44100,
      1.2627551020408163,
      2.188775510204082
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
    "profiles": 3,
    "min": [
      1.1475308641975308,
      8,
      "59488/27",
      1920,
      1.1475308641975308,
      1.5555555555555556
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
    "profiles": 5,
    "min": [
      1.625,
      8,
      "3120",
      1920,
      1.625,
      2.75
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
    "profiles": 2,
    "min": [
      1.3255339701620694,
      11,
      "62762700",
      47348994,
      1.3255339701620694,
      2.372008157132124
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
    "profiles": 2,
    "min": [
      0.918745275888133,
      10,
      "1093950",
      1190700,
      0.918745275888133,
      1.6213151927437641
    ],
    "bad": [
      [
        0.918745275888133,
        10,
        "1093950",
        1190700,
        0.918745275888133,
        1.6213151927437641
      ],
      [
        0.9516654144753318,
        11,
        "45060400",
        47348994,
        0.9516654144753318,
        1.7029802153769096
      ]
    ]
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
    "profiles": 4,
    "min": [
      1.8399546144528436,
      11,
      "87120000",
      47348994,
      1.8399546144528436,
      3.3119183060151185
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
    "profiles": 1,
    "min": [
      1.661070138047706,
      11,
      "78650000",
      47348994,
      1.661070138047706,
      1.8836535365460985
    ],
    "bad": []
  }
]

```

### `math-radio-five-slack-small-tiny/marked3.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D in (10,11):
 d=D-5;B=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 H={'R':3,'U':3,'E':2,'B':B,'O':1};j=2*pow(3,-1,D)%D;delta={k:(-j*v)%D-(D-v) for k,v in H.items()};assert delta['R']==delta['U']==1 and delta['B']==-1 and delta['E']<0 and delta['O']<0
 def c(i,k):
  if k is None:return F(D,math.gcd(D,H[i]))
  if i in ('O','B'):return F(D+(-H[k]*pow(H[i],-1,D))%D)
  if i!='R':return F(2*D-H[k],H[i])
  if k=='U':return F(D-2)
  f=F(2*D-H[k],3);g=F(D-delta[k]);m=F(D-6,3)
  return (2*f+m*g)/(2+m)
 vals=tuple(H);cnt=(1,1,3,1,D-9)
 @functools.lru_cache(None)
 def dp(rem,last,n):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n)*(c(last,v) if last is not None else 1)
   if last is not None and n==1:z=min(z,c(last,None)*dp(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=dp(cnt,None,0);assert z>ref,(D,z,ref);out.append({'D':D,'delta':delta,'costR':{k:str(c('R',k)) for k in vals if k!='R'},'path':str(z),'ref':ref,'ratio':float(z/ref)})
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-small-tiny/marked3_log.json`

```json
[
  {
    "D": 10,
    "delta": {
      "R": 1,
      "U": 1,
      "E": -6,
      "B": -1,
      "O": -3
    },
    "costR": {
      "U": "8",
      "E": "10",
      "B": "7",
      "O": "9"
    },
    "path": "1544400",
    "ref": 1190700,
    "ratio": 1.2970521541950113
  },
  {
    "D": 11,
    "delta": {
      "R": 1,
      "U": 1,
      "E": -3,
      "B": -1,
      "O": -7
    },
    "costR": {
      "U": "9",
      "E": "10",
      "B": "8",
      "O": "12"
    },
    "path": "64033200",
    "ref": 47348994,
    "ratio": 1.35236664162284
  }
]

```

### `math-radio-five-slack-small-tiny/D8_strong.py`

```python
import math,itertools,json
from fractions import Fraction as F
D=8;h=[2,2,3,4,5];ref=1920;strong={3,5}
for i in strong:
 g={k:(-k*pow(i,-1,D))%D for k in set(h) if k!=i};assert all(v<=D-k and v*(D-i)>=k for k,v in g.items())
def c(i,k):return F(D,math.gcd(D,i)) if not k else F(D+(-k*pow(i,-1,D))%D) if i in strong else F(2*D-k,i)
z=min(math.prod(c(i,0 if j==len(q)-1 or j+1==cut else q[j+1]) for j,i in enumerate(q)) for q in set(itertools.permutations(h)) for cut in range(1,len(h)+1));pure=[]
for n in (2,3):
 for cyc in set(itertools.permutations([2,2,4],n)):
  rem=h[:]
  for i in cyc:rem.remove(i)
  pure.append((math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1))*min(math.prod(c(i,k) for i,k in zip(q,(*q[1:],0))) for q in set(itertools.permutations(rem))))
assert z>ref and min(pure)>ref
print(json.dumps({'path':str(z),'pure':str(min(pure)),'ref':ref},indent=2))

```

### `math-radio-five-slack-small-tiny/D8_strong_log.json`

```json
{
  "path": "3960",
  "pure": "7200",
  "ref": 1920
}

```

### `math-radio-five-slack-small-tiny/unmatched.py`

```python
import math,itertools,json
from fractions import Fraction as F
out=[]
for roles,H,marked in [('ABFOO',{'A':3,'B':6,'F':5,'O':1},'A'),('BCOOO',{'B':7,'C':6,'O':1},'C')]:
 D=8;ref=1920
 def sl(i,k):
  if i==marked:return F(({'B':4,'F':2,'O':2} if marked=='A' else {'B':7,'O':1})[k],2)
  if i in ('F','O'):return F((-H[k]*pow(H[i],-1,D))%D)
  return F(D-H[k],H[i])
 def c(i,k):return F(D,math.gcd(D,H[i])) if k is None else sl(i,k)+F(D,2 if i==marked else 1 if i in ('F','O') else H[i])
 cyc=[]
 for n in (2,4):
  for q in set(itertools.permutations(roles,n)):
   z=math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]));assert z>=1;cyc.append((z,q))
 z=min((math.prod(c(i,None if k==len(q)-1 or k+1==cut else q[k+1]) for k,i in enumerate(q)),q,cut) for q in set(itertools.permutations(roles)) for cut in range(1,len(roles)+1))
 rem=list(roles);rem.remove(marked);rem.remove('B');p=(c(marked,'B')*c('B',marked)-1)*min(math.prod(c(i,k) for i,k in zip(q,(*q[1:],None))) for q in set(itertools.permutations(rem)))
 assert z[0]>ref and p>ref;out.append({'roles':roles,'even_cycles':len(cyc),'min_slope':str(min(cyc)[0]),'path':str(z[0]),'pure':str(p),'ref':ref})
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-small-tiny/unmatched_log.json`

```json
[
  {
    "roles": "ABFOO",
    "even_cycles": 73,
    "min_slope": "1",
    "path": "5280",
    "pure": "11616",
    "ref": 1920
  },
  {
    "roles": "BCOOO",
    "even_cycles": 27,
    "min_slope": "1",
    "path": "25920/7",
    "pure": "122400/7",
    "ref": 1920
  }
]

```

### `math-radio-five-slack-small-tiny/large_tiny.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D,sp,B in ((10,[2,2,3,4,7],7),(10,[3,3,4,7],7),(11,[2,2,5,9],9),(11,[2,3,5,8],8),(11,[3,4,4,7],7),(11,[4,6,7],7),(11,[5,6,6],6),(10,[6,9],9),(11,[6,10],10)):
 d=D-5;h=sp+[1]*(D-3-len(sp));ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);strong={1};V0=sorted(set(h))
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
 # Each unique role type has one marked row, ordinary and inverse strong unchanged. Search convex mixtures.
 opts=[]
 for i,L in J.items():
  vs=[None]
  for j,de in L:
   b=F(D,de[i]);G={k:F(-de[k],de[i]) for k in V0};f=F(D,i);g={k:base(i,k) for k in V0}
   theta={F(0),F(1,4),F(1,2),F(3,4),F(1)}
   for k in V0:
    if g[k]!=G[k]:
     t=(1-G[k])/(g[k]-G[k]);
     if 0<=t<=1:theta.add(t)
   for t in theta:
    a=t*f+(1-t)*b;c={k:t*g[k]+(1-t)*G[k] for k in V0}
    if all(z>0 for k,z in c.items() if k!=i or h.count(i)>1):vs.append((i,j,str(t),a,c))
  opts.append(vs)
 candidates=[];special_pair=(len(sp)==2 and not J)
 for choices in itertools.product(*opts):
  marks={x[0]:x for x in choices if x};roles=[(i,0) for i in h]
  for i in marks:roles.remove((i,0));roles.append((i,1))
  V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V)
  def affine(I):
   i,t=I
   if t:return marks[i][3],marks[i][4]
   return F(D,1 if i in strong else i),{k:base(i,k) for k in V0}
  A={i:affine(i) for i in V};bad=False
  for n in range(2,len(h)+1,2):
   for q in set(itertools.permutations(roles,n)):
    if special_pair and n==2 and all(i[0]!=1 for i in q):continue
    if math.prod(A[i][1][k[0]] for i,k in zip(q,q[1:]+q[:1]))<1:bad=True;break
   if bad:break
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
    if special_pair:factor=F(3) # incomparable atom orientation, each diagonal > cycle weight
    else:factor=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1)
    pure.append(factor*dp(tuple(rem),None,0,2 if special_pair else 1))
  # Special pair factor3 times remainder two-path lower handles both attached & pure high-pair cycle.
  v=min(z,*pure) if pure else z;candidates.append((v,z,min(pure) if pure else None,marks))
 if candidates:
  v,z,p,m=max(candidates,key=lambda r:r[0]);out.append({'D':D,'sp':sp,'strong':sorted(strong),'path':str(z),'pure_or_high_pair':str(p),'ref':ref,'ratio':float(v/ref),'marks':{str(i):[x[1],x[2],str(x[3]),{str(k):str(q) for k,q in x[4].items()}] for i,x in m.items()}})
 else:out.append({'D':D,'sp':sp,'no_compensated_bound':True})
 print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-small-tiny/large_tiny_log.txt`

```text
{'D': 10, 'sp': [2, 2, 3, 4, 7], 'strong': [1, 3], 'path': '1825200', 'pure_or_high_pair': '3194100', 'ref': 1190700, 'ratio': 1.5328798185941044, 'marks': {'7': [5, '0', '5', {'1': '2', '2': '4', '3': '1', '4': '3', '7': '-1'}]}}
{'D': 10, 'sp': [3, 3, 4, 7], 'strong': [1], 'path': '4347200/3', 'pure_or_high_pair': '8248850/3', 'ref': 1190700, 'ratio': 1.2169872064051959, 'marks': {'7': [5, '0', '5', {'1': '2', '3': '1', '4': '3', '7': '-1'}], '3': [4, '1/2', '20/3', {'1': '3', '3': '2/3', '4': '2', '7': '1'}]}}
{'D': 11, 'sp': [2, 2, 5, 9], 'strong': [1], 'path': '67387320', 'pure_or_high_pair': '124864740', 'ref': 47348994, 'ratio': 1.4232048942792745, 'marks': {'9': [2, '0', '11/2', {'1': '1/2', '2': '1', '5': '5/2', '9': '-1'}]}}
{'D': 11, 'sp': [2, 3, 5, 8], 'strong': [1, 3], 'path': '321731256/5', 'pure_or_high_pair': '145995696', 'ref': 47348994, 'ratio': 1.3589782118707738, 'marks': {'8': [2, '0', '11/3', {'1': '1/3', '2': '2/3', '3': '1', '5': '5/3', '8': '-1'}]}}
{'D': 11, 'sp': [3, 4, 4, 7], 'strong': [1], 'path': '197702505/4', 'pure_or_high_pair': '377024571/4', 'ref': 47348994, 'ratio': 1.0438580015026295, 'marks': {'7': [7, '0', '11/2', {'1': '3', '3': '7/2', '4': '1', '7': '-1'}], '4': [9, '8/11', '5', {'1': '4', '3': '2', '4': '1', '7': '1'}]}}
{'D': 11, 'sp': [4, 6, 7], 'strong': [1, 4], 'path': '261255456', 'pure_or_high_pair': '574858053', 'ref': 47348994, 'ratio': 5.517655897821187, 'marks': {'7': [7, '0', '11/2', {'1': '3', '4': '1', '6': '3/2', '7': '-1'}]}}
{'D': 11, 'sp': [5, 6, 6], 'no_compensated_bound': True}
{'D': 10, 'sp': [6, 9], 'strong': [1], 'path': '52814300/27', 'pure_or_high_pair': '2057700', 'ref': 1190700, 'ratio': 1.6428027086463302, 'marks': {}}
{'D': 11, 'sp': [6, 10], 'strong': [1], 'path': '376515216/5', 'pure_or_high_pair': '70596603', 'ref': 47348994, 'ratio': 1.4909842223891812, 'marks': {}}
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      4,
      7
    ],
    "strong": [
      1,
      3
    ],
    "path": "1825200",
    "pure_or_high_pair": "3194100",
    "ref": 1190700,
    "ratio": 1.5328798185941044,
    "marks": {
      "7": [
        5,
        "0",
        "5",
        {
          "1": "2",
          "2": "4",
          "3": "1",
          "4": "3",
          "7": "-1"
        }
      ]
    }
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      4,
      7
    ],
    "strong": [
      1
    ],
    "path": "4347200/3",
    "pure_or_high_pair": "8248850/3",
    "ref": 1190700,
    "ratio": 1.2169872064051959,
    "marks": {
      "7": [
        5,
        "0",
        "5",
        {
          "1": "2",
          "3": "1",
          "4": "3",
          "7": "-1"
        }
      ],
      "3": [
        4,
        "1/2",
        "20/3",
        {
          "1": "3",
          "3": "2/3",
          "4": "2",
          "7": "1"
        }
      ]
    }
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      9
    ],
    "strong": [
      1
    ],
    "path": "67387320",
    "pure_or_high_pair": "124864740",
    "ref": 47348994,
    "ratio": 1.4232048942792745,
    "marks": {
      "9": [
        2,
        "0",
        "11/2",
        {
          "1": "1/2",
          "2": "1",
          "5": "5/2",
          "9": "-1"
        }
      ]
    }
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      8
    ],
    "strong": [
      1,
      3
    ],
    "path": "321731256/5",
    "pure_or_high_pair": "145995696",
    "ref": 47348994,
    "ratio": 1.3589782118707738,
    "marks": {
      "8": [
        2,
        "0",
        "11/3",
        {
          "1": "1/3",
          "2": "2/3",
          "3": "1",
          "5": "5/3",
          "8": "-1"
        }
      ]
    }
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      4,
      7
    ],
    "strong": [
      1
    ],
    "path": "197702505/4",
    "pure_or_high_pair": "377024571/4",
    "ref": 47348994,
    "ratio": 1.0438580015026295,
    "marks": {
      "7": [
        7,
        "0",
        "11/2",
        {
          "1": "3",
          "3": "7/2",
          "4": "1",
          "7": "-1"
        }
      ],
      "4": [
        9,
        "8/11",
        "5",
        {
          "1": "4",
          "3": "2",
          "4": "1",
          "7": "1"
        }
      ]
    }
  },
  {
    "D": 11,
    "sp": [
      4,
      6,
      7
    ],
    "strong": [
      1,
      4
    ],
    "path": "261255456",
    "pure_or_high_pair": "574858053",
    "ref": 47348994,
    "ratio": 5.517655897821187,
    "marks": {
      "7": [
        7,
        "0",
        "11/2",
        {
          "1": "3",
          "4": "1",
          "6": "3/2",
          "7": "-1"
        }
      ]
    }
  },
  {
    "D": 11,
    "sp": [
      5,
      6,
      6
    ],
    "no_compensated_bound": true
  },
  {
    "D": 10,
    "sp": [
      6,
      9
    ],
    "strong": [
      1
    ],
    "path": "52814300/27",
    "pure_or_high_pair": "2057700",
    "ref": 1190700,
    "ratio": 1.6428027086463302,
    "marks": {}
  },
  {
    "D": 11,
    "sp": [
      6,
      10
    ],
    "strong": [
      1
    ],
    "path": "376515216/5",
    "pure_or_high_pair": "70596603",
    "ref": 47348994,
    "ratio": 1.4909842223891812,
    "marks": {}
  }
]

```

### `math-radio-five-slack-small-tiny/large_replay.py`

```python
import math,itertools,json
from fractions import Fraction as F
s=open('math-radio-five-slack-small-tiny/large_tiny_log.txt').read();R=json.loads(s[s.index('[\n'):]);out=[]
for z in R:
 if not z.get('marks'):continue
 D=z['D'];h=z['sp']+[1]*(D-3-len(z['sp']));strong=set(z['strong']);roles=[(k,0) for k in h];marks={int(i):x for i,x in z['marks'].items()}
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=set(roles);A={}
 for I in V:
  i,t=I;f=F(D,1 if i in strong else i);g={k:F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i) for k in set(h)}
  if t:
   j,theta,b,C=marks[i];theta=F(theta);de={k:(-j*k)%D-(D-k) for k in set(h)};assert de[i]>0 and 0<=theta<=1
   for k in set(h):
    if k==i:continue
    assert de[k]<=0
    for v in set(h):
     if de[v]<=0:continue
     slope=F((-v*pow(k,-1,D))%D) if k in strong else F(D-v,k);assert -de[k]*slope>=de[v]
   assert theta*f+(1-theta)*F(D,de[i])==F(b)
   for k in set(h):assert theta*g[k]+(1-theta)*F(-de[k],de[i])==F(C[str(k)])
   f=F(b);g={int(k):F(v) for k,v in C.items()}
  A[I]=(f,g)
 def c(i,k):return F(D,math.gcd(D,i[0])) if k is None else A[i][0]+A[i][1][k[0]]
 def path(hh,blocks):return min(math.prod(c(v,None if i==len(q)-1 or i+1==cut else q[i+1]) for i,v in enumerate(q)) for q in set(itertools.permutations(hh)) for cut in (range(1,len(q)+1) if blocks==2 else (len(q),)))
 v=path(roles,2);assert v==F(z['path']);weak=[i for i in roles if i[0] not in strong];P=[]
 for n in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,n)):
   rem=roles[:]
   for i in q:rem.remove(i)
   P.append((math.prod(c(i,k) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(n-1))*path(rem,1))
 assert min(P)==F(z['pure_or_high_pair']);out.append({'D':D,'sp':z['sp'],'path':str(v),'pure':str(min(P))})
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-small-tiny/large_replay_log.json`

```json
[
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      4,
      7
    ],
    "path": "1825200",
    "pure": "3194100"
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      4,
      7
    ],
    "path": "4347200/3",
    "pure": "8248850/3"
  },
  {
    "D": 11,
    "sp": [
      2,
      2,
      5,
      9
    ],
    "path": "67387320",
    "pure": "124864740"
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      8
    ],
    "path": "321731256/5",
    "pure": "145995696"
  },
  {
    "D": 11,
    "sp": [
      3,
      4,
      4,
      7
    ],
    "path": "197702505/4",
    "pure": "377024571/4"
  },
  {
    "D": 11,
    "sp": [
      4,
      6,
      7
    ],
    "path": "261255456",
    "pure": "574858053"
  }
]

```

### `math-radio-five-slack-small-tiny/highpair_direct.py`

```python
import math,itertools,json
from fractions import Fraction as F
out=[]
for D,sp,pair in ((10,[6,9],(6,9)),(11,[6,10],(6,10)),(11,[5,6,6],(6,6))):
 d=D-5;h=sp+[1]*(D-3-len(sp));ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);strong={1,5} if sp==[5,6,6] else {1}
 def sl(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,1 if i in strong else i)
 products=[]
 for n in range(2,len(h)+1,2):
  for q in set(itertools.permutations(h,n)):
   if n==2 and tuple(sorted(q))==tuple(sorted(pair)):continue
   v=math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]));assert v>=1;products.append(v)
 z=min(math.prod(c(i,None if j==len(q)-1 or j+1==cut else q[j+1]) for j,i in enumerate(q)) for q in set(itertools.permutations(h)) for cut in range(1,len(h)+1))
 off=h[:];off.remove(pair[0]);off.remove(pair[1]);P=min(math.prod(c(i,None if j==len(q)-1 or j+1==cut else q[j+1]) for j,i in enumerate(q)) for q in set(itertools.permutations(off)) for cut in range(1,len(off)+1))
 # Atom-incomparable oriented 2cycle diagonals≥2; duplicate6 at D11 each≥3 by strict (6*2<11+5).
 factor=5 if pair==(6,6) else 3
 assert z>ref and factor*P>ref
 out.append({'D':D,'sp':sp,'pair':pair,'checked_even_cycles':len(products),'min_slope':str(min(products)),'path':str(z),'high_pair':str(factor*P),'ref':ref,'ratios':[float(z/ref),float(factor*P/ref)]})
print(json.dumps(out,indent=2))

```

### `math-radio-five-slack-small-tiny/highpair_direct_log.json`

```json
[
  {
    "D": 10,
    "sp": [
      6,
      9
    ],
    "pair": [
      6,
      9
    ],
    "checked_even_cycles": 68,
    "min_slope": "1",
    "path": "52814300/27",
    "high_pair": "2057700",
    "ref": 1190700,
    "ratios": [
      1.6428027086463302,
      1.72814310909549
    ]
  },
  {
    "D": 11,
    "sp": [
      6,
      10
    ],
    "pair": [
      6,
      10
    ],
    "checked_even_cycles": 125,
    "min_slope": "1",
    "path": "376515216/5",
    "high_pair": "70596603",
    "ref": 47348994,
    "ratios": [
      1.59038317054846,
      1.4909842223891812
    ]
  },
  {
    "D": 11,
    "sp": [
      5,
      6,
      6
    ],
    "pair": [
      6,
      6
    ],
    "checked_even_cycles": 331,
    "min_slope": "1",
    "path": "83859776",
    "high_pair": "58963905",
    "ref": 47348994,
    "ratios": [
      1.771099423991986,
      1.2453042824943652
    ]
  }
]

```

### `math-radio-five-slack-small-tiny/graph_gate_eight.py`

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
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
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
 for D,sp in ((8, [2, 3, 5, 5]), (8, [2, 5, 7]), (8, [3, 5, 6]), (8, [6, 7]), (9, [2, 2, 5, 7]), (9, [2, 4, 5, 5]), (9, [4, 5, 6]), (9, [6, 8])):
  out.append(run(D,sp));open('math-radio-five-slack-small-tiny/graph_gate_eight_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-small-tiny/graph_replay_gate_eight.py`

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
 d=D-5;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-3;seen=set()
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
 for D,sp in ((8, [2, 3, 5, 5]), (8, [2, 5, 7]), (8, [3, 5, 6]), (8, [6, 7]), (9, [2, 2, 5, 7]), (9, [2, 4, 5, 5]), (9, [4, 5, 6]), (9, [6, 8])):
  out.append(run(D,sp));open('math-radio-five-slack-small-tiny/graph_replay_gate_eight_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-five-slack-small-tiny/graph_gate_eight_results.json`

```json
[
  {
    "D": 8,
    "sp": [
      2,
      3,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 40,
      "shape_rows_processed": 32,
      "continuous_gate_rejected": 8
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 69,
      "continuous_gate_rejected": 40,
      "shape_rows_processed": 29
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 16,
      "shape_rows_processed": 14,
      "continuous_gate_rejected": 2
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 203,
      "shape_rows_processed": 162,
      "continuous_gate_rejected": 41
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 139,
      "shape_rows_processed": 117,
      "continuous_gate_rejected": 22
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
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 145,
      "continuous_gate_rejected": 57,
      "shape_rows_processed": 88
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
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 25,
      "continuous_gate_rejected": 4,
      "shape_rows_processed": 21
    },
    "found": []
  }
]
```

### `math-radio-five-slack-small-tiny/graph_replay_gate_eight_results.json`

```json
[
  {
    "D": 8,
    "sp": [
      2,
      3,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 40,
      "shape_rows_processed": 32,
      "continuous_gate_rejected": 8
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 69,
      "continuous_gate_rejected": 40,
      "shape_rows_processed": 29
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 16,
      "shape_rows_processed": 14,
      "continuous_gate_rejected": 2
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      6,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 203,
      "shape_rows_processed": 162,
      "continuous_gate_rejected": 41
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
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 139,
      "shape_rows_processed": 117,
      "continuous_gate_rejected": 22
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
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 145,
      "continuous_gate_rejected": 57,
      "shape_rows_processed": 88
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
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 25,
      "continuous_gate_rejected": 4,
      "shape_rows_processed": 21
    },
    "found": []
  }
]
```

### `math-radio-five-slack-small-tiny/inventory.py`

```python
import json,ast,math,collections
p='math-radio-five-slack-small-tiny/';z=json.load(open(p+'hall_results.json'));A={(r['D'],tuple(r['sp'])) for r in z};log=open(p+'path2_log.txt').read();res=ast.literal_eval(next(l[len('residual '):] for l in log.splitlines() if l.startswith('residual ')));R={(tuple(ext),a,D) for ext,a,D,*_ in res};G={(r['D'],tuple(sorted(r['sp']))) for r in json.load(open(p+'graph_gate_eight_results.json'))};Old={(9,(2,5,8))};M={(8,(2,2,3,4,5)),(10,(2,2,2,3,3,7)),(11,(2,2,2,3,3,8))};LM={(r['D'],tuple(r['sp'])) for r in json.load(open(p+'large_replay_log.json'))};HP={(r['D'],tuple(r['sp'])) for r in json.load(open(p+'highpair_direct_log.json'))};P=set()
for ext in ((6,),(2,5),(3,4),(2,2,4),(2,3,3),(2,2,2,3),(2,2,2,2,2)):
 for a in range(1,max(ext)+1):
  for D in range(max(8,2*a+1),13):
   if math.gcd(a,D)!=1:continue
   h=tuple(sorted(x for x in (a,D-a,*ext) if x>1))
   if len(h)>D-3 or max(h)>=D or (ext,a,D) in R or (D,h) in M:continue
   P.add((D,h))
assert A==P|G|Old|M|LM|HP,(A-(P|G|Old|M|LM|HP),(P|G|Old|M|LM|HP)-A);assert sum(map(len,(P,G,Old,M,LM,HP)))==len(A)
assert not [r for r in z if r['miss'] and (r['D'],tuple(r['sp'])) not in G|HP]
a=json.load(open(p+'graph_gate_eight_results.json'));b=json.load(open(p+'graph_replay_gate_eight_results.json'));assert a==b and not any(r['found'] for r in a);S=collections.Counter()
for r in a:S.update(r['stats'])
print(json.dumps({'total':len(A),'direct_path':len(P),'matched_graph':len(G),'prior_parametric':len(Old),'strengthened_small':len(M),'marked_larger_tiny':len(LM),'high_pair':len(HP),'graph_stats':dict(S),'profiles':{k:sorted(v) for k,v in [('direct',P),('graph',G),('prior',Old),('mark',M),('larger',LM),('pair',HP)]}},indent=2))

```

### `math-radio-five-slack-small-tiny/inventory_log.json`

```json
{
  "total": 76,
  "direct_path": 55,
  "matched_graph": 8,
  "prior_parametric": 1,
  "strengthened_small": 3,
  "marked_larger_tiny": 6,
  "high_pair": 3,
  "graph_stats": {
    "canonical_cyclic_shapes": 20296,
    "below_shape_bounds": 642,
    "shape_rows_processed": 468,
    "continuous_gate_rejected": 174
  },
  "profiles": {
    "direct": [
      [
        8,
        [
          2,
          2,
          2,
          3,
          7
        ]
      ],
      [
        8,
        [
          2,
          2,
          4,
          7
        ]
      ],
      [
        8,
        [
          2,
          3,
          3,
          3,
          5
        ]
      ],
      [
        8,
        [
          2,
          3,
          3,
          7
        ]
      ],
      [
        8,
        [
          3,
          3,
          4,
          5
        ]
      ],
      [
        8,
        [
          3,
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
          9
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
          2,
          3,
          5,
          7
        ]
      ],
      [
        10,
        [
          2,
          5,
          9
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
          10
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
        12,
        [
          2,
          2,
          2,
          2,
          2,
          11
        ]
      ],
      [
        12,
        [
          2,
          2,
          2,
          3,
          11
        ]
      ],
      [
        12,
        [
          2,
          2,
          4,
          11
        ]
      ],
      [
        12,
        [
          2,
          3,
          3,
          11
        ]
      ],
      [
        12,
        [
          2,
          5,
          5,
          7
        ]
      ],
      [
        12,
        [
          2,
          5,
          11
        ]
      ],
      [
        12,
        [
          3,
          4,
          11
        ]
      ],
      [
        12,
        [
          5,
          6,
          7
        ]
      ],
      [
        12,
        [
          6,
          11
        ]
      ]
    ],
    "graph": [
      [
        8,
        [
          2,
          3,
          5,
          5
        ]
      ],
      [
        8,
        [
          2,
          5,
          7
        ]
      ],
      [
        8,
        [
          3,
          5,
          6
        ]
      ],
      [
        8,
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
          5,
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
      ]
    ],
    "prior": [
      [
        9,
        [
          2,
          5,
          8
        ]
      ]
    ],
    "mark": [
      [
        8,
        [
          2,
          2,
          3,
          4,
          5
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
        11,
        [
          2,
          2,
          2,
          3,
          3,
          8
        ]
      ]
    ],
    "larger": [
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
          2,
          5,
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
          3,
          4,
          4,
          7
        ]
      ],
      [
        11,
        [
          4,
          6,
          7
        ]
      ]
    ],
    "pair": [
      [
        10,
        [
          6,
          9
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
    ]
  }
}

```
