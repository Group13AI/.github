# Generic complementary slack-three profiles: universal weighted sparse obstruction

**Group 13 mathematical research grid.** Scope: D=d+3=s+1, top-H carry profiles formed from complementary units a,b=D−a plus extras {4}, {2,3}, or {2,2,2}, ordinary ones filling support D−1. Assume both complementary numerators strictly exceed the largest extra, and for each complementary H its inverse-class residues on every extra k satisfy `(-k H^(-1) mod D)≤D−k`. Primitive integral balanced residual x=A f, exact augmented cyclic quotient, nonnegative integral relation matrix with at most two nonzero rows per column and positive offdiagonal weights. We prove no weighted rooted/cyclic functional graph in this declared generic region improves the known minimum-denominator sparse reference. Small complements, inverse-class exceptional near pairs and repeated-role collisions outside these assumptions remain separate; arbitrary higher-support columns not covered. No live or archived data.

## 1. Strong complements, weak extras and rank budget

No two numerator roles sum>D in the generic region: complementary sum D, extras ≤max extra<a,b, and two extras below D. Thus strict witnesses cannot overlap, and matching is automatic. For complementary H, inverse class j=H^(-1) mod D with λ_H=−1/D and others g_k/D fits inside f by scope, ordinary and complementary roles automatic. Parent inequality `g_k(D−H)≥k` holds: complement equality because g=1; ordinary trivial; extras because D−H exceeds each extra and g positive (k<D and j unit). Negative inverse-class proof then gives necessary affine diagonal `B_H≥D+Σ W g_child`. Ordinary rows strong similarly.

Each extra role m has only strict affine lower `B_m≥[D+ΣW(D−k)]/m`. Since largest numerator≤D−(max extra+1), every weak slope `(D−k)/m>1`; all diagonal bounds exceed incoming weight. At leaves use exact integrality bound D/gcd(D,h).

The rank-defect budget sum max(1,leaf count)≤2 still holds with nonunit extras. If a prime p|D divides none of the extras, all numerators units mod p and leaves vanish. For extra4 with D pure power2, generic D≥10 hence D≥16; weak leaf D/gcd(D,4) divisible2, and singleton weak component has vanishing row, every other component contains a unit. For extra2+3, either D has prime other than2,3 or D=2^e3^f. In generic D≥8, at least one present prime has exponent≥2 when both2,3 present (otherwise D6); if only one present generic D similarly has exponent≥2. Choose that prime: nonunit extra leaf D/p divisible p and all other roles unit. Any all-nonunit component is singleton, giving zero row. For triple2 and D power2≥8, all units except E2; whole-weak component has its all-ones vector in mod2 kernel since row congruences with h all2 imply row sums vanish mod D/2; leaf D/2 also even. In every case raw defect budget follows, and adjoining x then cyclic augmented quotient allows at most two.

## 2. Exact cuts and pure weak cycles

For matched graph with at most one offdiagonal per column, rooted/cyclic functional components as before. All diagonal>incoming weight, so cut any pure cycle having a strong row there to leaf D, or attached cycle at a recipient with attached child retained at unit weight. The diagonal reduction at least the deleted edge weight pays negative cycle cancellation, and leaf count remains within budget. Cut remaining branches to one/two paths retaining children. Necessary arithmetic unary costs are D+g for strong roles, `(2D−k)/m` for weak extra m, leaf D/gcd(D,h). No comparison primitivity claim. Only pure cycles of weak roles remain: extra4 unique none; extra2+3 a possible two-cycle; triple2 a possible two- or three-cycle. All weak affine slopes≥1, and signed cycle determinant is monotone when decreasing weights to one (derivative positive even with minus sign from other diagonal/weight ratios). Therefore pure weak cycle lower is exact unit affine signed factor `∏ c(h_i,h_next)+(-1)^(ℓ−1)`. Its remaining component has at most one leaf, contains the two complementary strong roles and ordinary ones, possibly one extra2 if triple2 pure pair. Any cycle in remainder has a strong row and cuts to one path. We evaluate these pure remainders separately.

## 3. Exact corner bound across all generic complementary motifs

Let A=a≤D/2, B=D−a, O ordinary. E/F designate weak extras. Use s0=1/D, x=a/D, y=(-a^(-1) mod D)/D. Ordinary normalized costs 2−H(successor); strong A/B→O 1+y and 2−y; A↔B 1+s0; strong→extra m costs `1+m y−t_m` and `2−m y+t_m`, where t_m=floor(m y) on the chosen interval. Weak extra m cost `(2−H(successor))/m`; leaf cost 1/g for g=gcd(D,m). Here H(A)=x,H(B)=1−x,H(O)=s0,H(extra m)=m s0. Split y at all fractions j/m from the extras, and relax x∈[s0,1/2], y∈[s0,1−s0], s0∈[0,1/20]. All row factors positive affine on each branch, so log-concavity reduces product minima to fixed-s0 corners and then s0 endpoints. Include both affine extensions at y branch boundary; this is a valid lower relaxation.

Compress O runs in one/two paths; for K=2+#extras special roles and R ordinary runs, restore `(2−s0)^(D−1−K−R)` factors to normalized product. The relevant scaled motif product is `2^(4−K−R) M`. Generate all special permutations, distribute across one/two segments and insert one optional O into each gap, requiring each retained segment nonempty. Identical transition multisets and R can be grouped for product evaluation. Evaluate every possible leaf divisor g case (including harmless extra relaxations). Exact Fraction/integer common-denominator corner minima are:

| extras | compressed motifs | product signatures | minimum |
|---|---:|---:|---:|
|4|654|233|1/8|
|2+3|6,816|1,804|3300814881/40960000000 > .0805|
|2+2+2|13,980|1,509|3768014003481/65536000000000 > .057|

These minima are identical across respective possible g cases. They are exact corner values, not estimates of actual determinant candidates.

For pure weak cycles: extra2+3 two-cycle normalized lower `((2−3s0)/2)((2−2s0)/3)−s0²≥1/2`; remaining single strong-complement path with exponent −R has motif min1/4, so product scaled lower ≥1/8. Triple2 pure pair normalized lower `1−2s0≥9/10`; remainder A,B,E path with exponent −1−R min1/8, so ≥9/80. Triple2 pure triple positive factor ≥`(1−s0)^3`; remainder A,B path exponent −1−R min1/8, so ≥(19/20)^3/8>.057. Exact pure-remainder motif minima are separately verified, including both E leaf g. Thus every comparison has normalized lower >57/1000.

## 4. Universal large and exact finite comparison

The prior explicit parameter1 reference determinant for d=D−3 is `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`. The full diagonal product with D−1 rows is `D^(D−1)(2−s0)^(D−1−K−R)M` (or corresponding cycle factor and remaining path product). The resulting ratio includes factor `(2−s0)^(4−K−R)` with nonpositive exponent for all cases, hence bounded below by `2^(4−K−R)`. Drop denominator prefactor `(1−3s0)(1−2s0)^2≤1`. Therefore `det/R1 >(57/1000)[1+6/(2D−7)]^(D−5)`. At D101, the exact degree-six monotone binomial lower already exceeds 1000/57. All larger D therefore excluded without any adaptive inverse comparator.

For D≤100 evaluate exact finite products with every generic unit complementary pair satisfying the scope. Deduplicate transition signatures, scale weak costs by their denominators and restore ordinary factors Q exactly; minimize every one/two-path comparison and every pure weak cycle (all orders) times single-path remainder. The finite check covers 1,215 extra4 profiles, 1,282 extra2+3 profiles, and 1,375 triple2 profiles. No undershoot. Closest ratios respectively 3.429813960 at D33,a8; 2.033149849 at D9,a4; 1.530842239 at D9,a4. All are exact integer/rational comparisons to optimized previous minimum-denominator reference. The finite and universal pieces cover the entire declared generic scope.

## Appendix: complete normalized corner, pure remainder and exact finite comparison source/receipts

### probe.py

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

### results.json

```json
[
  {
    "sp": "ABF",
    "g": {
      "F": 1
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 7456,
    "minimum": "1/8",
    "float": 0.125,
    "witness": "(Fraction(1, 8), 4, (('O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
  },
  {
    "sp": "ABF",
    "g": {
      "F": 2
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 7456,
    "minimum": "1/8",
    "float": 0.125,
    "witness": "(Fraction(1, 8), 4, (('O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
  },
  {
    "sp": "ABF",
    "g": {
      "F": 4
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 7456,
    "minimum": "1/8",
    "float": 0.125,
    "witness": "(Fraction(1, 8), 4, (('O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 3
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "3300814881/40960000000",
    "float": 0.08058630080566406,
    "witness": "(Fraction(3300814881, 40960000000), 5, (('O', 'B', 'A', 'O', 'E', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEE",
    "g": {
      "E": 1
    },
    "power": -1,
    "blocks": 2,
    "motifs": 13980,
    "signatures": 1509,
    "corners": 24144,
    "minimum": "3768014003481/65536000000000",
    "float": 0.05749533086366272,
    "witness": "(Fraction(3768014003481, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEE",
    "g": {
      "E": 2
    },
    "power": -1,
    "blocks": 2,
    "motifs": 13980,
    "signatures": 1509,
    "corners": 24144,
    "minimum": "3768014003481/65536000000000",
    "float": 0.05749533086366272,
    "witness": "(Fraction(3768014003481, 65536000000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  }
]
```

### pure_probe.py

```python
from probe import run
import json
from fractions import Fraction as F
from math import comb
out=[run('AB',{}, {},0,1),run('AB',{}, {},-1,1),run('ABE',{'E':2},{'E':1},-1,1),run('ABE',{'E':2},{'E':2},-1,1)]
B=sum(F(comb(96,j)*6**j,195**j) for j in range(7));assert B>F(1000,57)
print(json.dumps({'remainders':out,'binomial_D101':str(B)},indent=2))
```

### pure_results.json

```json
{
  "remainders": [
    {
      "sp": "AB",
      "g": {},
      "power": 0,
      "blocks": 1,
      "motifs": 14,
      "signatures": 13,
      "corners": 104,
      "minimum": "1/4",
      "float": 0.25,
      "witness": "(Fraction(1, 4), 2, (('O', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    },
    {
      "sp": "AB",
      "g": {},
      "power": -1,
      "blocks": 1,
      "motifs": 14,
      "signatures": 13,
      "corners": 104,
      "minimum": "1/8",
      "float": 0.125,
      "witness": "(Fraction(1, 8), 2, (('O', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    },
    {
      "sp": "ABE",
      "g": {
        "E": 1
      },
      "power": -1,
      "blocks": 1,
      "motifs": 90,
      "signatures": 73,
      "corners": 1168,
      "minimum": "1/8",
      "float": 0.125,
      "witness": "(Fraction(1, 8), 1, (('E', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    },
    {
      "sp": "ABE",
      "g": {
        "E": 2
      },
      "power": -1,
      "blocks": 1,
      "motifs": 90,
      "signatures": 73,
      "corners": 1168,
      "minimum": "1/8",
      "float": 0.125,
      "witness": "(Fraction(1, 8), 1, (('E', 'B', 'A', 'O'),), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1))"
    }
  ],
  "binomial_D101": "103748545477/5801453125"
}
```

### finite.py

```python
import math,itertools,json
from fractions import Fraction as F
from probe import motifs

def signature(labels,blocks):return {(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))) for R,bs in motifs(labels,blocks)}
cache={}
def path(D,labels,extras,g,O,ha,hb,blocks):
 key=(labels,blocks);S=cache.get(key)
 if S is None:S=cache[key]=signature(labels,blocks)
 Rmax=max(r for r,_ in S);Q=2*D-1;H={'O':1,'A':ha,'B':hb,**extras};scale=math.prod(extras[k] for k in labels if k in extras);C={}
 for i in H:
  for j in (*H,'0'):
   if j=='0':z=F(D,g.get(i,1))
   elif i in extras:z=F(2*D-H[j],extras[i])
   else:z=F(D+(-H[j]*pow(H[i],-1,D))%D)
   if i in extras:z*=extras[i]
   C[i,j]=int(z);assert z.denominator==1
 Qp=[Q**k for k in range(Rmax+1)];best=min(math.prod(C[e] for e in sig)*Qp[Rmax-r] for r,sig in S if r<=O)
 return F(best*Q**(O-Rmax),scale) if O>=Rmax else F(best,scale*Q**(Rmax-O))
out=[]
for label,extras in (('ABF',{'F':4}),('ABEF',{'E':2,'F':3}),('ABEEE',{'E':2})):
 rows=[];bad=[]
 for D in range(2*(max(extras.values())+1),101):
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  for a in range(max(extras.values())+1,D//2+1):
   if math.gcd(a,D)>1:continue
   b=D-a
   if any((-k*pow(h,-1,D))%D>D-k for h in (a,b) for k in extras.values()):continue
   O=D-1-len(label);g={k:math.gcd(v,D) for k,v in extras.items()};z=path(D,label,extras,g,O,a,b,2);pure=[]
   weak=label[2:]
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(label)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);P=math.prod(F(2*D-extras[cyc[(i+1)%n]],extras[k]) for i,k in enumerate(cyc))+(-1)**(n-1)
     pure.append(P*path(D,rem,extras,g,O,a,b,1))
   val=min([z,*pure]);rows.append((float(val/ref),D,a,str(val),ref))
   if val<ref:bad.append(rows[-1])
 out.append({'label':label,'profiles':len(rows),'minimum':min(rows),'undershoots':bad});print(label,len(rows),min(rows),len(bad),flush=True)
open('math-radio-three-slack-generic/finite_results.json','w').write(json.dumps(out,indent=2))
```

### finite_results.json

```json
[
  {
    "label": "ABF",
    "profiles": 1215,
    "minimum": [
      3.4298139601616406,
      33,
      8,
      "119006682432630039484146335708601346103847026824951171875",
      34697707751770151529120437687753224321087390377725608290
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "profiles": 1282,
    "minimum": [
      2.033149848970392,
      9,
      4,
      "78764400",
      38740086
    ],
    "undershoots": []
  },
  {
    "label": "ABEEE",
    "profiles": 1375,
    "minimum": [
      1.5308422392247658,
      9,
      4,
      "59304960",
      38740086
    ],
    "undershoots": []
  }
]
```

## Next falsifiable question

Can the near/small complementary pairs excluded from generic inverse admissibility be handled by the positive-class marked-row machinery, or will a valid sparse primitive improvement appear at denominator D=d+3? Evidence required: parameter-exception classification, exact matching and local necessary row bounds and pure weak-cycle comparison, or a genuine improving cyclic lattice with primitive/dual proof. Next action: derive explicit congruences for inverse failures due extra4, distinguishing H=4, 2H≡4 and 3H≡4, and inspect the small complements for the extra2+3/triple2 cases. Noninteger lower-H slack-three profiles remain separate.
