# Three remaining mixed near-inverse slack-four regions: exact universal obstruction

**Group 13 research grid.** Scope D=d+4,s=D−2, top complementary a,b unit plus extras {2,4}, {3,3}, or {2,2,3}, both complements > maximum extra. One complement H has inadmissible direct inverse residue on some extra, K=D−H. Primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integer relation columns supported on at most two rows. We exclude strict improvement in all these near-inverse regions; small complements remain separate. No private target data.

## 1. Mixed extra2+4

Only extra4 may cause inverse failure with H>4, since extra2 failure gives H=2. Write r=4 H^(-1) modD∈{2,3} (r1 H4 excluded). r2 forces even D≡2 mod4 and H=(D+4)/2; r3 forces odd D, H=(mD+4)/3, m1/2. K inverse residues g_F4=r,g_E2=(D+r)/2,g_O=j0=H^(-1), g_H=1, all upper/parent safe (D≥11 and K>4). Strong K/O. E2,F4 original strict affine, slopes≥1. No pair shares strict witness. Use positive class j=1−2j0; upper difference numerators δ_H=2, δ_K=−2, δ_F=2r−D, δ_E=r−D, δ_O=−(D−r)/2. K/O cannot reject (K→H slope1); E/F strict offsets positive H child since `(D−r)K≥4` and `(D−2r)K≥8`. Thus H alone rejects, giving

`2B_H≥D+2W_K+(D−r)W_E+(D−2r)W_F+(D−r)W_O/2`.

All slopes≥1; for retaining K, if no other incoming then congruence B_H−W_K multiple D positive, cost D+1; otherwise subtract all removed weights and retain unit K giving at least `[D+(D−r)/2]/2=(3D−r)/4`. Unary H→O same, H→E=(2D−r)/2, H→F=D−r. Leaf D. For r2 choose odd prime p|D (D≡2mod4 and D≥14), all h unit there and weak leaf D/2 divisible p; r3 all h units. Rank budget≤2.

## 2. Duplicate3 and mixed 2+2+3

Only extra3 can cause inverse failure with complements>3: H=(D+3)/2, K=(D−3)/2, D odd coprime3, D≥11. All h unit and strict matching automatic. Strong K inverse g_F3=2,g_E2=4·3^(-1) modD,g_O=2·3^(-1) modD, g_H=1, upper/parent safe. Positive class j=D−1 gives δ_H=3,δ_K=−3,δ_F=6−D,δ_E=4−D,δ_O=2−D. O/K cannot reject, E/F strict offsets positive H child as before. Thus H row must reject and

`3B_H≥D+3W_K+(D−6)W_F+(D−4)W_E+(D−2)W_O`,

where repeated weak roles' weights summed. Row congruence `3(B_H−W_K+2W_F)+4W_E+2W_O≡0 modD`. Retaining K, no deleted child ⇒B−W_K≥D; one F deleted unit ⇒B−W_K≥D−2 by congruence; one E or O deleted unit gives direct affine cost `(2D−4)/3` or `(2D−2)/3` respectively. At least two removed weight units (including multiplicities) gives after subtraction `≥D/3+2(D−9)/3=D−6`, plus retained unit gives D−5. Thus H→K cost min(D−5,(2D−4)/3) safe (use 2D−2 if no E). H→O=(2D−2)/3,H→E=(2D−4)/3,H→F=(2D−6)/3. Leaf D. All slopes≥1, component/leaf budget≤2.

For all three families, cut attached cycles at attached recipient retaining one child paying deleted edge weight and negative cancellation; bare cycle with K/O cut there to leaf D; branch split. Only pure weak cycle over H plus weak roles remains; all affine slopes≥1, unit factor product plus sign yields lower by monotonicity. Remainder includes strong K/O, ≤1 leaf, cuts to one path. These are lower arithmetic products only.

## 3. Exact universal corners and finite checks

Normalize s0=1/D, H=(mD+maxextra)/(rD), K complementary; B class costs above affine per residue case. For duplicate/mixed3 use conservative H→K `(2−4s0)/3` for D≥13; mode4 use `(3−r s0)/4`. Strong K→O=1+(t+r s0)/4 for mode4, t1/3, and `(4+2s0)/3` or `(5+2s0)/3` mode3. Other K inverse costs follow explicit g; weak leaf gcd2 in even mode4 r2, otherwise all1. Each positive affine cost product has minimum at s0 endpoints0,1/20. Exact compressed one/two-path scaled `2^(4−Kcount−R) M` minima 64531467/1280000000 (2+4),37828791/1024000000 (3+3),44520036561/1638400000000 (2+2+3), all>.02717. Pure weak cycle normalized factors lower at s0=1/20, subtract `(1/20)^length` for even cycle, multiply by exact corner single-path remainder; minimum respectively17/160,1/15,3249/64000, all>.0507. Thus ratio to earlier explicit R1 at least `(44520036561/1638400000000)[1+8/(2D−9)]^(D−6)`, at D51 degree-eight monotone binomial lower >1.10. Finite exact class differences, inverse admissibility, slope checks and exact count-state DP through D51 over actual 23+14+14=51 profiles all pass, minimum ratios2.1837471,1.4720073,1.1828630. All comparisons Fraction/integer; output ratios rounded only. Thus entire mixed near-inverse regions excluded.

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

### `math-radio-four-slack-mixed-near/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for lab,ext,r0s in [('HKEF',{'E':2,'F':4},(2,3)),('HKFF',{'F':3},(2,)),('HKEEF',{'E':2,'F':3},(2,))]:
 mode=4 if ext.get('F')==4 else 3;best=None;purebest=None
 for r in r0s:
  for m in range(1,r):
   for t in (1,3) if mode==4 else (1,2):
    def c(i,j,s,g):
     H={'H':(m+mode*s)/r,'K':1-(m+mode*s)/r,'O':s,**{k:v*s for k,v in ext.items()}}
     if j=='0':return F(1,g.get(i,1))
     if i=='O':return 2-H[j]
     if i in ext:return (2-H[j])/ext[i]
     if mode==4:
      if i=='H':return {'K':(3-r*s)/4,'O':(3-r*s)/4,'E':1-r*s/2,'F':1-r*s}[j]
      return {'H':1+s,'O':1+(t+r*s)/4,'E':(3+r*s)/2,'F':1+r*s}[j]
     if i=='H':return {'K':(2-4*s)/3,'O':(2-2*s)/3,'E':(2-4*s)/3,'F':(2-6*s)/3}[j]
     return {'H':1+s,'O':(4+2*s)/3 if t==1 else (5+2*s)/3,'E':(5+4*s)/3 if t==1 else (4+4*s)/3,'F':1+2*s}[j]
    G=[{}] if mode==3 or r==3 else [{'E':2,'F':2}]
    for R,bs in motifs(lab):
     for s in (F(0),F(1,20)):
      for g in G:
       z=math.prod(c(i,j,s,g) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R)
       if best is None or z<best[0]:best=(z,r,m,t,R,bs,s,g)
    weak='H'+lab[2:]
    for n in range(2,len(weak)+1):
     for cyc in set(itertools.permutations(weak,n)):
      rem=list(lab)
      for k in cyc:rem.remove(k)
      rem=''.join(rem);s=F(1,20)
      # Each cycle edge between weak roles decreases in s, except E/F -> H also decreases, H -> E/F decreases.
      C=math.prod(c(i,j,s,{}) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
      z=min(math.prod(c(i,j,s,g) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R) for R,bs in motifs(rem,1) for s in (F(0),F(1,20)) for g in G)*C
      if purebest is None or z<purebest[0]:purebest=(z,r,m,t,cyc,rem)
 print(lab,best,float(best[0]),'pure',purebest,float(purebest[0]),flush=True)

```

### `math-radio-four-slack-mixed-near/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for ext in ((2,4),(3,3),(2,2,3)):
 mE=max(ext);rows=[]
 for D in range(2*(mE+1),52):
  d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
  for H in range(mE+1,D-mE):
   if math.gcd(H,D)!=1:continue
   r=(mE*pow(H,-1,D))%D
   if r>=mE:continue
   K=D-H;assert (mE==4 and r in (2,3)) or (mE==3 and r==2)
   l=2 if mE==4 else 3;J=D-(l*pow(H,-1,D))%D
   # Exact class j=1-l H^{-1}; verify differences and that only H can reject.
   j=(1-l*pow(H,-1,D))%D;delta={k:(-j*k)%D-(D-k) for k in (H,K,1,*ext)}
   assert delta[H]==l and delta[K]==-l and all(delta[k]<=-l for k in (1,*ext)) and all((-delta[k])*K>=l*k for k in ext)
   assert all((-k*pow(K,-1,D))%D<=D-k for k in ext)
   h=[H,K,*ext]+[1]*(D-4-len(ext));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
   def c(i,k):
    if k is None:return F(D,math.gcd(i,D))
    if i in ext:return F(2*D-k,i)
    if i==H:
     if k!=K:return F(D-delta[k],l)
     if mE==4:return min(F(D+1),F(D+min(-delta[v] for v in (1,*ext)),l))
     return min(F(D-5),F(2*D-(4 if 2 in ext else 2),3))
    return F(D+(-k*pow(i,-1,D))%D)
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
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(cnt)
     for i in cyc:rem[vals.index(i)]-=1
     C=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append(C*dp(tuple(rem),None,0,1))
   v=min(z,*pure);rows.append((float(v/ref),D,H,str(v),ref,float(z/ref),float(min(pure)/ref)))
 out.append({'ext':ext,'count':len(rows),'min':min(rows),'bad':[r for r in rows if r[0]<=1]});print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-mixed-near/probe_log.txt`

```text
HKEF (Fraction(64531467, 1280000000), 2, 1, 1, 5, (('O', 'H', 'O', 'E', 'O'), ('O', 'K', 'F', 'O')), Fraction(1, 20), {'E': 2, 'F': 2}) 0.05041520859375 pure (Fraction(17, 160), 3, 1, 1, ('F', 'E'), 'HK') 0.10625
HKFF (Fraction(37828791, 1024000000), 2, 1, 1, 4, (('O',), ('O', 'K', 'F', 'O', 'H', 'F', 'O')), Fraction(1, 20), {}) 0.0369421787109375 pure (Fraction(1, 15), 2, 1, 1, ('H', 'F'), 'KF') 0.06666666666666667
HKEEF (Fraction(44520036561, 1638400000000), 2, 1, 1, 5, (('O', 'E', 'O'), ('O', 'K', 'F', 'O', 'H', 'E', 'O')), Fraction(1, 20), {}) 0.027172873877563477 pure (Fraction(3249, 64000), 2, 1, 1, ('E', 'E', 'H'), 'KF') 0.050765625

```

### `math-radio-four-slack-mixed-near/finite_log.txt`

```text
{'ext': (2, 4), 'count': 23, 'min': (2.183747067679703, 11, 5, '3457792800', 1583421840, 2.183747067679703, 4.076327859668779), 'bad': []}
{'ext': (3, 3), 'count': 14, 'min': (1.4720072826581703, 11, 7, '2330808480', 1583421840, 1.4720072826581703, 2.704813381884388), 'bad': []}
{'ext': (2, 2, 3), 'count': 14, 'min': (1.1828629949931726, 11, 7, '1872971100', 1583421840, 1.1828629949931726, 2.2080109239872554), 'bad': []}
[
  {
    "ext": [
      2,
      4
    ],
    "count": 23,
    "min": [
      2.183747067679703,
      11,
      5,
      "3457792800",
      1583421840,
      2.183747067679703,
      4.076327859668779
    ],
    "bad": []
  },
  {
    "ext": [
      3,
      3
    ],
    "count": 14,
    "min": [
      1.4720072826581703,
      11,
      7,
      "2330808480",
      1583421840,
      1.4720072826581703,
      2.704813381884388
    ],
    "bad": []
  },
  {
    "ext": [
      2,
      2,
      3
    ],
    "count": 14,
    "min": [
      1.1828629949931726,
      11,
      7,
      "1872971100",
      1583421840,
      1.1828629949931726,
      2.2080109239872554
    ],
    "bad": []
  }
]

```
