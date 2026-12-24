# Group 13 Mathematical Research Collection — Volume I Supplement XXVI

**December 24, 2026 · Group 13 collective research credit · Two additional working papers.**

Exact exclusive strict-witness matching under unique largest numerator and generic slack-six weighted sparse obstruction. No unrestricted determinant or Omega claim.

## Source manifest

1. [unique-largest-numerator-matching.md](https://github.com/Group13AI/.github/blob/8e0b88e726044422b1027d426de0cce4e73af291/papers/unique-largest-numerator-matching.md) · Git blob `cf5755c0bc25d76d4e4b4af7f54e4293525857f7`
2. [generic-slack-six-functional-obstruction.md](https://github.com/Group13AI/.github/blob/23d07f060136cc12bd8505c085038b7cd90c7b13/papers/generic-slack-six-functional-obstruction.md) · Git blob `e4c1c2eaf863f3403cd8e38211adeb303ff81959`

---

## Source unique-largest-numerator-matching.md

# Exclusive strict witness for a unique largest numerator

**Reproduction note:** Use Python with assertions enabled (not `python -O`). Conclusions are limited to the hypotheses in this working paper.

**Group 13 mathematical research grid.** An elementary matching lemma, independent of determinant optimization. Let D≥4, h_B=D−1 and every other numerator 1≤h_i≤D/2. Let A be a nonsingular nonnegative integral square matrix, x=A(D·1−h)/D integral, and let x be primitive in the nonnegative box of the integral lattice L=A Z^s+Zx: no y∈L with 0≤y≤x besides 0,x. Then columns admit an injective assignment to strict witness rows, i.e. row r(i) with A_(r(i),i)>x_(r(i)). There is no restriction on column support for this matching conclusion. Its application to the previously proved sparse weighted determinant theorem still requires all of that theorem’s original support and quotient hypotheses.

**Proof.** Every column has a strict witness: if Ae_i≤x, primitivity forces Ae_i=0 or x; both impossible by nonsingularity and strictly fractional coefficient vector. Define integer numerator λ=h−D e_B, so λ_B=−1, λ_i=h_i for all others; y=Aλ/D=A1−x−Ae_B∈L. Since λ≤D1−h coordinatewise and A≥0, y≤x. It is neither 0 nor x by nonsingularity and λ_B negative. Therefore some row has y_r<0, an integer. Write N=A_(r,B), W_i=A_(r,i), S=Σh_i W_i, T=ΣW_i; then N≥D+S. Now D x_r=N+Σ(D−h_i)W_i≤N+(D−1)S≤N+(D−1)(N−D)<D N. Thus column B is strict in row r. Also D x_r≥D+S+Σ(D−h_i)W_i=D(1+T), so no other column is strict in that row. Any two other columns have h_i+h_j≤D, hence cannot share a strict row: their corresponding fractional coefficients sum≥1, contradicting both weights>x_r for nonnegative A. Assign their existing witnesses arbitrarily; these are distinct and different from r. This proves the claim.

For original HIGH a=1 profile {D−1,2,1,…}, D≥4 satisfies hypotheses. Thus the earlier odd HIGH a=1 sparse obstruction (all odd D≥5, under its primitive/cyclic/two-sparse hypotheses) no longer needs a separate matching assumption. The proof does not cover D3, where E2 exceeds D/2 and the upper inequality can fail; a row-level control h=(2,2), weights=(0,3), gives x=1,y=2. This is not a full matrix counterexample. The general lemma also covers extra roles up to floor(D/2) but supplies only matching, not determinant bounds.

Independent bounded row arithmetic: D4…17, two non-B numerator roles 1≤h≤k≤floor(D/2), weights 0…2D. Exact integrality filter, 390,802 rows, 5,283 negative signed rows: every one strict exclusively in B; no false upper bound. These are row controls, not a replacement for the symbolic full-matrix proof.

## Exact verifier and receipt

### `replay.py`

```python
import itertools,json
n=neg=0;bins={};controls=[]
for D in range(4,18):
 c0=c1=0
 for h in range(1,D//2+1):
  for k in range(h,D//2+1):
   for N,M,T in itertools.product(range(2*D+1),repeat=3):
    X=N+(D-h)*M+(D-k)*T
    if X%D:continue
    Y=-N+h*M+k*T;assert Y%D==0 and Y<=X
    c0+=1
    if Y<0:
     assert X//D<N and N>M and N>T
     assert X//D>=M and X//D>=T # strict B row is exclusive: N>=D+hM+kT
     c1+=1
 n+=c0;neg+=c1;bins[D]=[c0,c1]
print(json.dumps(dict(total_integral_rows=n,negative_rows=neg,per_D=bins,D3_upper_failure=dict(h=[2,2],weights=[0,3],x=1,y=2)),indent=2))

```

### `replay_log.json`

```json
{
  "total_integral_rows": 390802,
  "negative_rows": 5283,
  "per_D": {
    "4": [
      571,
      33
    ],
    "5": [
      801,
      42
    ],
    "6": [
      2298,
      85
    ],
    "7": [
      2898,
      101
    ],
    "8": [
      6350,
      165
    ],
    "9": [
      7722,
      194
    ],
    "10": [
      14257,
      282
    ],
    "11": [
      16605,
      315
    ],
    "12": [
      28285,
      443
    ],
    "13": [
      31815,
      485
    ],
    "14": [
      49620,
      625
    ],
    "15": [
      56364,
      697
    ],
    "16": [
      82388,
      876
    ],
    "17": [
      90828,
      940
    ]
  },
  "D3_upper_failure": {
    "h": [
      2,
      2
    ],
    "weights": [
      0,
      3
    ],
    "x": 1,
    "y": 2
  }
}

```


KIP independently enumerated each admissible row by selecting N in the exact residue class modulo D rather than filtering all triples. Matched 390,802 integral rows and 5,283 negative rows, all exclusive strict B witnesses. This is a separate arithmetic replay, not external peer review.

---

## Source generic-slack-six-functional-obstruction.md

# All eleven generic complementary slack-six top partitions: exact weighted obstruction

**Reproduction note:** Use Python with assertions enabled (not `python -O`). Conclusions are limited to the hypotheses in this working paper.

**Group 13 mathematical research grid.** Scope D=d+6,s=D−4, primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integer relation atom columns supported on at most two rows. At top H=2D with complementary units a,b plus one of eleven extra lists, assume a,b exceed every extra and their inverse-class residues `(-k H^(-1) modD)≤D−k` on all extras. Every weighted functional graph in these generic regions exceeds the preceding sparse reference. Near/small complements and noncomplementary or isolated profiles remain separate. No wider support or private target claim.

## Strong rows, weak rows and rank budget

All numerator pairs sum≤D, so strict matching automatic. For unit complement H, inverse class λ_H=−1/D and g_k=−kH^(-1) modD; upper-safe by scope, parent-safe because D−H exceeds extras and g_k≥1 (opposite complement residue1). Ordinary and both complements strong row D+Σg_k W_k, weak extra m strict row `[D+Σ(D−k)W]/m`, slopes≥1. Leaf D/gcd(D,h). Apply previously proved functional graph cycle/branch cuts: attached cycle cut retaining a child, bare strong cycle cut there, paid by affine deletion slope≥1 and complementary ratios>1. Split branches to paths; pure weak cycles unit lower `∏ c(i,k)+(-1)^(length−1)` monotone in weights. These are arithmetic lower products, not necessarily realizable transformed matrices.

Choose prime p|D with v_p(D)>max v_p(h) when D does not divide lcm extras. All leaf diagonals vanish mod p, every component has nonzero mod-p right kernel (divide by minimum numerator p-exponent). Cyclic augmented quotient implies rank deficit of A at most two; sum over components max(1,leaf count)≤2. Only exceptions in declared generic range: D12,a5,b7, extras2+3+4; D15,a7,b8, extras3+5. Choose p=3 at D12 (unique exceptional h3), p=3 at D15 (unique h3). At most one component/leaf deficiency unit unaccounted, giving safe budget3. Both tested by exact count-state dynamic program and independent role permutations with separators up to three paths; pure cycles consume one budget. All exact bounds exceed reference (D12 path93562560/pure174204576 vs51653448; D15 path22165210980000/pure41900458089600 vs4659757695450).

## Universal normalized corners

Write s0=1/D,x=a/D,y=(−a^−1 modD)/D, H(O)=s0,H(A)=x,H(B)=1−x,H(extra m)=m s0. Normalize O→k=2−H(k), weak m→k=(2−H(k))/m, leaves1/gcd(D,h). Strong A/B→O=1+y,2−y; A↔B=1+s0; A/B→extra m=1+m y−t_m,2−m y+t_m with t_m=floor(m y). Split y at j/m; affine positive factors log concavity gives corners in x,y and then s0=0,1/20. Weak leaf divisor relaxed simultaneously to m. Compress ordinary runs and scale `2^(4−K−R) M`, K special count, R ordinary runs. Exact integer common-denominator corner minima:

|Extra list|Motifs|Signatures|Minimum|
|---|---:|---:|---:|
|[7]|654|233|1702701/25600000|
|[2, 6]|6816|1804|1516590621/40960000000|
|[3, 5]|6816|1804|1216089693/40960000000|
|[2, 2, 5]|41940|6763|1388215685493/65536000000000|
|[4, 4]|3408|789|1140964461/40960000000|
|[2, 3, 4]|83880|16197|1158586023231/65536000000000|
|[2, 2, 2, 4]|198960|13752|1322572915221831/104857600000000000|
|[3, 3, 3]|13980|1509|1030607060301/65536000000000|
|[2, 2, 3, 3]|298440|26559|1176479740700901/104857600000000000|
|[2, 2, 2, 2, 3]|804930|21313|1342999319134701501/167772160000000000000|
|[2, 2, 2, 2, 2, 2]|486976|3764|1533088168710605062101/268435456000000000000000|

Pure weak cycles normalized lower at s0=1/20 using decreasing unary factors and subtraction `(1/20)^length` even sign, dropping positive odd term, times single-path remainder. Global pure minimum 1176147/102400000≈0.0114858105; global ordinary-path minimum 1533088168710605062101/268435456000000000000000≈0.0057111985.

Restore ordinary run factors Q=2D−1. For large D there is an ordinary run and K+R≥4, so `(Q/D)^(4−K−R)≥2^(4−K−R)`. Comparator parameter1 R1=`D(D−6)(D−5)^2 (2D−13)^(D−8)`. Ratio lower at least `1533088168710605062101/268435456000000000000000·[1+12/(2D−13)]^(D−8)` (the removed prefactor `(1−6/D)(1−5/D)^2`≤1). At D51, first nine binomial terms give exact rational ratio >1.232; each term nondecreasing for larger D because `(D−8−i)/(2D−13)` is increasing. All D≥51 therefore strictly excluded.

## Finite remainder

Exact finite transition signatures through D51, including zero ordinary rows, weak scaling, ordinary-run restoration and all pure weak cycles; all 2,639 generic profiles pass, min ratio 1.4350649351. Separate two rank3 exceptions verified above. Per-family counts: 140, 193, 185, 197, 254, 241, 254, 285, 284, 284, 322. No undershoots. Every comparison exact rational; displayed ratios rounded.

## Appendix: exact source and receipts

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

### `math-radio-six-slack-generic/probe.py`

```python
import sys,itertools,json
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF', {'F': 7}), ('ABEF', {'E': 2, 'F': 6}), ('ABEF', {'E': 3, 'F': 5}), ('ABEEF', {'E': 2, 'F': 5}), ('ABFF', {'F': 4}), ('ABEFG', {'E': 2, 'F': 3, 'G': 4}), ('ABEEEF', {'E': 2, 'F': 4}), ('ABFFF', {'F': 3}), ('ABEEFF', {'E': 2, 'F': 3}), ('ABEEEEF', {'E': 2, 'F': 3}), ('ABEEEEEE', {'E': 2})]:
 # Largest divisor relaxation simultaneously is sufficient; factor monotone in divisor.
 g=ext.copy();z=run(sp,ext,g,4-len(sp));z['extra']=ext;out.append(z);print(z,flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-generic/pure.py`

```python
import sys,math,itertools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF', {'F': 7}), ('ABEF', {'E': 2, 'F': 6}), ('ABEF', {'E': 3, 'F': 5}), ('ABEEF', {'E': 2, 'F': 5}), ('ABFF', {'F': 4}), ('ABEFG', {'E': 2, 'F': 3, 'G': 4}), ('ABEEEF', {'E': 2, 'F': 4}), ('ABFFF', {'F': 3}), ('ABEEFF', {'E': 2, 'F': 3}), ('ABEEEEF', {'E': 2, 'F': 3}), ('ABEEEEEE', {'E': 2})]:
 weak=sp[2:];rows=[]
 for n in range(2,len(weak)+1):
  for cyc in sorted(set(itertools.permutations(weak,n))):
   rem=list(sp)
   for ch in cyc:rem.remove(ch)
   rem=''.join(rem);s=F(1,20);C=math.prod((2-ext[j]*s)/ext[i] for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   m=run(rem,ext,ext.copy(),4-len(sp),1);v=F(m['minimum'])*C;rows.append((str(v),cyc,m['minimum'],str(C)))
 out.append({'sp':sp,'ext':ext,'minimum':str(min(F(x[0]) for x in rows)) if rows else None,'rows':rows});print(sp,ext,out[-1]['minimum'],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-generic/finite.py`

```python
import math,itertools,json
from fractions import Fraction as F
import sys;sys.path.insert(0,"math-radio-three-slack-generic");from probe import motifs

def signature(labels,blocks):
 S={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))) for R,bs in motifs(labels,blocks)}
 for q in set(itertools.permutations(labels)):
  for cut in (range(1,len(q)+1) if blocks==2 else (len(q),)):
   bs=[q[:cut],q[cut:]];S.add((0,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))))
 return S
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
 Qp=[Q**k for k in range(Rmax+1)];best=min(math.prod(C[e] for e in sig)*Qp[Rmax-r] for r,sig in S if r<=O and (r>0 or O==0))
 return F(best*Q**(O-Rmax),scale) if O>=Rmax else F(best,scale*Q**(Rmax-O))
out=[]
for label,extras in (('ABF', {'F': 7}), ('ABEF', {'E': 2, 'F': 6}), ('ABEF', {'E': 3, 'F': 5}), ('ABEEF', {'E': 2, 'F': 5}), ('ABFF', {'F': 4}), ('ABEFG', {'E': 2, 'F': 3, 'G': 4}), ('ABEEEF', {'E': 2, 'F': 4}), ('ABFFF', {'F': 3}), ('ABEEFF', {'E': 2, 'F': 3}), ('ABEEEEF', {'E': 2, 'F': 3}), ('ABEEEEEE', {'E': 2})):
 rows=[];bad=[]
 for D in range(max(9,2*(max(extras.values())+1)),52):
  d=D-6;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  for a in range(max(extras.values())+1,D//2+1):
   if D==12 and extras=={"E":2,"F":3,"G":4} or D==15 and extras=={"E":3,"F":5}:continue
   if math.gcd(a,D)>1:continue
   b=D-a
   if any((-k*pow(h,-1,D))%D>D-k for h in (a,b) for k in extras.values()):continue
   O=D-4-len(label);
   if O<0:continue
   g={k:math.gcd(v,D) for k,v in extras.items()};z=path(D,label,extras,g,O,a,b,2);pure=[]
   weak=label[2:]
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(label)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);P=math.prod(F(2*D-extras[cyc[(i+1)%n]],extras[k]) for i,k in enumerate(cyc))+(-1)**(n-1)
     pure.append(P*path(D,rem,extras,g,O,a,b,1))
   val=min([z,*pure]);rows.append((float(val/ref),D,a,str(val),ref))
   if val<ref:bad.append(rows[-1])
 out.append({'label':label,'extras':extras,'profiles':len(rows),'minimum':min(rows),'undershoots':bad});print(label,len(rows),min(rows),len(bad),flush=True)
open('math-radio-six-slack-generic/finite_results.json','w').write(json.dumps(out,indent=2))

```

### `math-radio-six-slack-generic/rank3.py`

```python
import itertools,math,functools,json
from fractions import Fraction as F
out=[]
for D,a,ext in [(12,5,(2,3,4)),(15,7,(3,5))]:
 d=D-6;h=[a,D-a,*ext]+[1]*(D-6-len(ext));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals);ref=D*min(d*(d+b)*(d+1)*(d+(-pow(b,-1,d))%d)*(2*d-1)**(d-3) for b in range(1,d) if math.gcd(b,d)==1)
 def c(i,k):return F(D,math.gcd(i,D)) if k is None else F(2*D-k,i) if i in ext else F(D+(-k*pow(i,-1,D))%D)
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
 for n in range(2,len(ext)+1):
  for cyc in set(itertools.permutations(ext,n)):
   rem=list(h)
   for k in cyc:rem.remove(k)
   q=tuple(rem.count(v) for v in vals);p=dp(q,0,0,2);assert p==direct(rem,2);p*=math.prod(c(i,k) for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pu.append(p)
 p=min(pu);assert z>ref and p>ref;out.append(dict(D=D,a=a,ext=ext,path=str(z),pure=str(p),ref=ref,ratios=[float(z/ref),float(p/ref)]))
print(json.dumps(out,indent=2))

```

### `math-radio-six-slack-generic/probe_log.txt`

```text
{'sp': 'ABF', 'g': {'F': 7}, 'power': 1, 'blocks': 2, 'motifs': 654, 'signatures': 233, 'corners': 13048, 'minimum': '1702701/25600000', 'float': 0.0665117578125, 'witness': "(Fraction(1702701, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'F': 7}}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 6}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 86592, 'minimum': '1516590621/40960000000', 'float': 0.03702613820800781, 'witness': "(Fraction(1516590621, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 6}}
{'sp': 'ABEF', 'g': {'E': 3, 'F': 5}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 101024, 'minimum': '1216089693/40960000000', 'float': 0.029689689770507812, 'witness': "(Fraction(1216089693, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 3, 'F': 5}}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 5}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 324624, 'minimum': '1388215685493/65536000000000', 'float': 0.021182490318191527, 'witness': "(Fraction(1388215685493, 65536000000000), 6, (('O', 'F', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 5}}
{'sp': 'ABFF', 'g': {'F': 4}, 'power': 0, 'blocks': 2, 'motifs': 3408, 'signatures': 789, 'corners': 25248, 'minimum': '1140964461/40960000000', 'float': 0.02785557766113281, 'witness': "(Fraction(1140964461, 40960000000), 5, (('O', 'F', 'O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'F': 4}}
{'sp': 'ABEFG', 'g': {'E': 2, 'F': 3, 'G': 4}, 'power': -1, 'blocks': 2, 'motifs': 83880, 'signatures': 16197, 'corners': 777456, 'minimum': '1158586023231/65536000000000', 'float': 0.017678619739242552, 'witness': "(Fraction(1158586023231, 65536000000000), 6, (('O', 'G', 'O', 'E', 'O', 'B', 'A', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 3, 'G': 4}}
{'sp': 'ABEEEF', 'g': {'E': 2, 'F': 4}, 'power': -2, 'blocks': 2, 'motifs': 198960, 'signatures': 13752, 'corners': 440064, 'minimum': '1322572915221831/104857600000000000', 'float': 0.012613038208216009, 'witness': "(Fraction(1322572915221831, 104857600000000000), 7, (('O', 'E', 'O', 'F', 'O', 'E', 'O'), ('O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 4}}
{'sp': 'ABFFF', 'g': {'F': 3}, 'power': -1, 'blocks': 2, 'motifs': 13980, 'signatures': 1509, 'corners': 36216, 'minimum': '1030607060301/65536000000000', 'float': 0.015725815739456177, 'witness': "(Fraction(1030607060301, 65536000000000), 6, (('O', 'F', 'O', 'B', 'A', 'O', 'F', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'F': 3}}
{'sp': 'ABEEFF', 'g': {'E': 2, 'F': 3}, 'power': -2, 'blocks': 2, 'motifs': 298440, 'signatures': 26559, 'corners': 849888, 'minimum': '1176479740700901/104857600000000000', 'float': 0.01121978512478734, 'witness': "(Fraction(1176479740700901, 104857600000000000), 7, (('O', 'F', 'O', 'B', 'A', 'O', 'F', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 3}}
{'sp': 'ABEEEEF', 'g': {'E': 2, 'F': 3}, 'power': -3, 'blocks': 2, 'motifs': 804930, 'signatures': 21313, 'corners': 682016, 'minimum': '1342999319134701501/167772160000000000000', 'float': 0.008004899735061535, 'witness': "(Fraction(1342999319134701501, 167772160000000000000), 8, (('O', 'E', 'O', 'F', 'O', 'E', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2, 'F': 3}}
{'sp': 'ABEEEEEE', 'g': {'E': 2}, 'power': -4, 'blocks': 2, 'motifs': 486976, 'signatures': 3764, 'corners': 60224, 'minimum': '1533088168710605062101/268435456000000000000000', 'float': 0.005711198481584359, 'witness': "(Fraction(1533088168710605062101, 268435456000000000000000), 9, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))", 'extra': {'E': 2}}
[
  {
    "sp": "ABF",
    "g": {
      "F": 7
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 13048,
    "minimum": "1702701/25600000",
    "float": 0.0665117578125,
    "witness": "(Fraction(1702701, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "F": 7
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 6
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 86592,
    "minimum": "1516590621/40960000000",
    "float": 0.03702613820800781,
    "witness": "(Fraction(1516590621, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 6
    }
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 3,
      "F": 5
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 101024,
    "minimum": "1216089693/40960000000",
    "float": 0.029689689770507812,
    "witness": "(Fraction(1216089693, 40960000000), 5, (('O',), ('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 3,
      "F": 5
    }
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 5
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 324624,
    "minimum": "1388215685493/65536000000000",
    "float": 0.021182490318191527,
    "witness": "(Fraction(1388215685493, 65536000000000), 6, (('O', 'F', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 5
    }
  },
  {
    "sp": "ABFF",
    "g": {
      "F": 4
    },
    "power": 0,
    "blocks": 2,
    "motifs": 3408,
    "signatures": 789,
    "corners": 25248,
    "minimum": "1140964461/40960000000",
    "float": 0.02785557766113281,
    "witness": "(Fraction(1140964461, 40960000000), 5, (('O', 'F', 'O', 'B', 'A', 'O'), ('O', 'F', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "F": 4
    }
  },
  {
    "sp": "ABEFG",
    "g": {
      "E": 2,
      "F": 3,
      "G": 4
    },
    "power": -1,
    "blocks": 2,
    "motifs": 83880,
    "signatures": 16197,
    "corners": 777456,
    "minimum": "1158586023231/65536000000000",
    "float": 0.017678619739242552,
    "witness": "(Fraction(1158586023231, 65536000000000), 6, (('O', 'G', 'O', 'E', 'O', 'B', 'A', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 3,
      "G": 4
    }
  },
  {
    "sp": "ABEEEF",
    "g": {
      "E": 2,
      "F": 4
    },
    "power": -2,
    "blocks": 2,
    "motifs": 198960,
    "signatures": 13752,
    "corners": 440064,
    "minimum": "1322572915221831/104857600000000000",
    "float": 0.012613038208216009,
    "witness": "(Fraction(1322572915221831, 104857600000000000), 7, (('O', 'E', 'O', 'F', 'O', 'E', 'O'), ('O', 'E', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 4
    }
  },
  {
    "sp": "ABFFF",
    "g": {
      "F": 3
    },
    "power": -1,
    "blocks": 2,
    "motifs": 13980,
    "signatures": 1509,
    "corners": 36216,
    "minimum": "1030607060301/65536000000000",
    "float": 0.015725815739456177,
    "witness": "(Fraction(1030607060301, 65536000000000), 6, (('O', 'F', 'O', 'B', 'A', 'O', 'F', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "F": 3
    }
  },
  {
    "sp": "ABEEFF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -2,
    "blocks": 2,
    "motifs": 298440,
    "signatures": 26559,
    "corners": 849888,
    "minimum": "1176479740700901/104857600000000000",
    "float": 0.01121978512478734,
    "witness": "(Fraction(1176479740700901, 104857600000000000), 7, (('O', 'F', 'O', 'B', 'A', 'O', 'F', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -3,
    "blocks": 2,
    "motifs": 804930,
    "signatures": 21313,
    "corners": 682016,
    "minimum": "1342999319134701501/167772160000000000000",
    "float": 0.008004899735061535,
    "witness": "(Fraction(1342999319134701501, 167772160000000000000), 8, (('O', 'E', 'O', 'F', 'O', 'E', 'O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2,
      "F": 3
    }
  },
  {
    "sp": "ABEEEEEE",
    "g": {
      "E": 2
    },
    "power": -4,
    "blocks": 2,
    "motifs": 486976,
    "signatures": 3764,
    "corners": 60224,
    "minimum": "1533088168710605062101/268435456000000000000000",
    "float": 0.005711198481584359,
    "witness": "(Fraction(1533088168710605062101, 268435456000000000000000), 9, (('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))",
    "extra": {
      "E": 2
    }
  }
]

```

### `math-radio-six-slack-generic/pure_log.txt`

```text
ABF {'F': 7} None
ABEF {'E': 2, 'F': 6} 1/15
ABEF {'E': 3, 'F': 5} 4/75
ABEEF {'E': 2, 'F': 5} 2527/64000
ABFF {'F': 4} 1/20
ABEFG {'E': 2, 'F': 3, 'G': 4} 2109/64000
ABEEEF {'E': 2, 'F': 4} 6173/256000
ABFFF {'F': 3} 50653/1728000
ABEEFF {'E': 2, 'F': 3} 2471/115200
ABEEEEF {'E': 2, 'F': 3} 4821877/307200000
ABEEEEEE {'E': 2} 1176147/102400000
[
  {
    "sp": "ABF",
    "ext": {
      "F": 7
    },
    "minimum": null,
    "rows": []
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 2,
      "F": 6
    },
    "minimum": "1/15",
    "rows": [
      [
        "1/15",
        [
          "E",
          "F"
        ],
        "1/4",
        "4/15"
      ],
      [
        "1/15",
        [
          "F",
          "E"
        ],
        "1/4",
        "4/15"
      ]
    ]
  },
  {
    "sp": "ABEF",
    "ext": {
      "E": 3,
      "F": 5
    },
    "minimum": "4/75",
    "rows": [
      [
        "4/75",
        [
          "E",
          "F"
        ],
        "1/4",
        "16/75"
      ],
      [
        "4/75",
        [
          "F",
          "E"
        ],
        "1/4",
        "16/75"
      ]
    ]
  },
  {
    "sp": "ABEEF",
    "ext": {
      "E": 2,
      "F": 5
    },
    "minimum": "2527/64000",
    "rows": [
      [
        "22754277/512000000",
        [
          "E",
          "E"
        ],
        "2528253/51200000",
        "9/10"
      ],
      [
        "33/800",
        [
          "E",
          "F"
        ],
        "1/8",
        "33/100"
      ],
      [
        "33/800",
        [
          "F",
          "E"
        ],
        "1/8",
        "33/100"
      ],
      [
        "2527/64000",
        [
          "E",
          "E",
          "F"
        ],
        "1/8",
        "2527/8000"
      ],
      [
        "2527/64000",
        [
          "E",
          "F",
          "E"
        ],
        "1/8",
        "2527/8000"
      ],
      [
        "2527/64000",
        [
          "F",
          "E",
          "E"
        ],
        "1/8",
        "2527/8000"
      ]
    ]
  },
  {
    "sp": "ABFF",
    "ext": {
      "F": 4
    },
    "minimum": "1/20",
    "rows": [
      [
        "1/20",
        [
          "F",
          "F"
        ],
        "1/4",
        "1/5"
      ]
    ]
  },
  {
    "sp": "ABEFG",
    "ext": {
      "E": 2,
      "F": 3,
      "G": 4
    },
    "minimum": "2109/64000",
    "rows": [
      [
        "7/192",
        [
          "E",
          "F"
        ],
        "1/16",
        "7/12"
      ],
      [
        "17/480",
        [
          "E",
          "G"
        ],
        "1/12",
        "17/40"
      ],
      [
        "7/192",
        [
          "F",
          "E"
        ],
        "1/16",
        "7/12"
      ],
      [
        "11/320",
        [
          "F",
          "G"
        ],
        "1/8",
        "11/40"
      ],
      [
        "17/480",
        [
          "G",
          "E"
        ],
        "1/12",
        "17/40"
      ],
      [
        "11/320",
        [
          "G",
          "F"
        ],
        "1/8",
        "11/40"
      ],
      [
        "2109/64000",
        [
          "E",
          "F",
          "G"
        ],
        "1/8",
        "2109/8000"
      ],
      [
        "2109/64000",
        [
          "E",
          "G",
          "F"
        ],
        "1/8",
        "2109/8000"
      ],
      [
        "2109/64000",
        [
          "F",
          "E",
          "G"
        ],
        "1/8",
        "2109/8000"
      ],
      [
        "2109/64000",
        [
          "F",
          "G",
          "E"
        ],
        "1/8",
        "2109/8000"
      ],
      [
        "2109/64000",
        [
          "G",
          "E",
          "F"
        ],
        "1/8",
        "2109/8000"
      ],
      [
        "2109/64000",
        [
          "G",
          "F",
          "E"
        ],
        "1/8",
        "2109/8000"
      ]
    ]
  },
  {
    "sp": "ABEEEF",
    "ext": {
      "E": 2,
      "F": 4
    },
    "minimum": "6173/256000",
    "rows": [
      [
        "21678324759/819200000000",
        [
          "E",
          "E"
        ],
        "2408702751/81920000000",
        "9/10"
      ],
      [
        "86445665397/3276800000000",
        [
          "E",
          "F"
        ],
        "5085039141/81920000000",
        "17/40"
      ],
      [
        "86445665397/3276800000000",
        [
          "F",
          "E"
        ],
        "5085039141/81920000000",
        "17/40"
      ],
      [
        "6859/256000",
        [
          "E",
          "E",
          "E"
        ],
        "1/32",
        "6859/8000"
      ],
      [
        "3249/128000",
        [
          "E",
          "E",
          "F"
        ],
        "1/16",
        "3249/8000"
      ],
      [
        "3249/128000",
        [
          "E",
          "F",
          "E"
        ],
        "1/16",
        "3249/8000"
      ],
      [
        "3249/128000",
        [
          "F",
          "E",
          "E"
        ],
        "1/16",
        "3249/8000"
      ],
      [
        "6173/256000",
        [
          "E",
          "E",
          "E",
          "F"
        ],
        "1/16",
        "6173/16000"
      ],
      [
        "6173/256000",
        [
          "E",
          "E",
          "F",
          "E"
        ],
        "1/16",
        "6173/16000"
      ],
      [
        "6173/256000",
        [
          "E",
          "F",
          "E",
          "E"
        ],
        "1/16",
        "6173/16000"
      ],
      [
        "6173/256000",
        [
          "F",
          "E",
          "E",
          "E"
        ],
        "1/16",
        "6173/16000"
      ]
    ]
  },
  {
    "sp": "ABFFF",
    "ext": {
      "F": 3
    },
    "minimum": "50653/1728000",
    "rows": [
      [
        "17/540",
        [
          "F",
          "F"
        ],
        "1/12",
        "17/45"
      ],
      [
        "50653/1728000",
        [
          "F",
          "F",
          "F"
        ],
        "1/8",
        "50653/216000"
      ]
    ]
  },
  {
    "sp": "ABEEFF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "minimum": "2471/115200",
    "rows": [
      [
        "19283707989/819200000000",
        [
          "E",
          "E"
        ],
        "2142634221/81920000000",
        "9/10"
      ],
      [
        "7701901389/327680000000",
        [
          "E",
          "F"
        ],
        "3300814881/81920000000",
        "7/12"
      ],
      [
        "7701901389/327680000000",
        [
          "F",
          "E"
        ],
        "3300814881/81920000000",
        "7/12"
      ],
      [
        "9605073933/409600000000",
        [
          "F",
          "F"
        ],
        "5085039141/81920000000",
        "17/45"
      ],
      [
        "13357/576000",
        [
          "E",
          "E",
          "F"
        ],
        "1/24",
        "13357/24000"
      ],
      [
        "13357/576000",
        [
          "E",
          "F",
          "E"
        ],
        "1/24",
        "13357/24000"
      ],
      [
        "26011/1152000",
        [
          "E",
          "F",
          "F"
        ],
        "1/16",
        "26011/72000"
      ],
      [
        "13357/576000",
        [
          "F",
          "E",
          "E"
        ],
        "1/24",
        "13357/24000"
      ],
      [
        "26011/1152000",
        [
          "F",
          "E",
          "F"
        ],
        "1/16",
        "26011/72000"
      ],
      [
        "26011/1152000",
        [
          "F",
          "F",
          "E"
        ],
        "1/16",
        "26011/72000"
      ],
      [
        "2471/115200",
        [
          "E",
          "E",
          "F",
          "F"
        ],
        "1/16",
        "2471/7200"
      ],
      [
        "2471/115200",
        [
          "E",
          "F",
          "E",
          "F"
        ],
        "1/16",
        "2471/7200"
      ],
      [
        "2471/115200",
        [
          "E",
          "F",
          "F",
          "E"
        ],
        "1/16",
        "2471/7200"
      ],
      [
        "2471/115200",
        [
          "F",
          "E",
          "E",
          "F"
        ],
        "1/16",
        "2471/7200"
      ],
      [
        "2471/115200",
        [
          "F",
          "E",
          "F",
          "E"
        ],
        "1/16",
        "2471/7200"
      ],
      [
        "2471/115200",
        [
          "F",
          "F",
          "E",
          "E"
        ],
        "1/16",
        "2471/7200"
      ]
    ]
  },
  {
    "sp": "ABEEEEF",
    "ext": {
      "E": 2,
      "F": 3
    },
    "minimum": "4821877/307200000",
    "rows": [
      [
        "22013134441389/1310720000000000",
        [
          "E",
          "E"
        ],
        "2445903826821/131072000000000",
        "9/10"
      ],
      [
        "8792032674789/524288000000000",
        [
          "E",
          "F"
        ],
        "3768014003481/131072000000000",
        "7/12"
      ],
      [
        "8792032674789/524288000000000",
        [
          "F",
          "E"
        ],
        "3768014003481/131072000000000",
        "7/12"
      ],
      [
        "22640289268779/1310720000000000",
        [
          "E",
          "E",
          "E"
        ],
        "3300814881/163840000000",
        "6859/8000"
      ],
      [
        "22640289268779/1310720000000000",
        [
          "E",
          "E",
          "F"
        ],
        "5085039141/163840000000",
        "13357/24000"
      ],
      [
        "22640289268779/1310720000000000",
        [
          "E",
          "F",
          "E"
        ],
        "5085039141/163840000000",
        "13357/24000"
      ],
      [
        "22640289268779/1310720000000000",
        [
          "F",
          "E",
          "E"
        ],
        "5085039141/163840000000",
        "13357/24000"
      ],
      [
        "543/32000",
        [
          "E",
          "E",
          "E",
          "E"
        ],
        "1/48",
        "1629/2000"
      ],
      [
        "12689/768000",
        [
          "E",
          "E",
          "E",
          "F"
        ],
        "1/32",
        "12689/24000"
      ],
      [
        "12689/768000",
        [
          "E",
          "E",
          "F",
          "E"
        ],
        "1/32",
        "12689/24000"
      ],
      [
        "12689/768000",
        [
          "E",
          "F",
          "E",
          "E"
        ],
        "1/32",
        "12689/24000"
      ],
      [
        "12689/768000",
        [
          "F",
          "E",
          "E",
          "E"
        ],
        "1/32",
        "12689/24000"
      ],
      [
        "4821877/307200000",
        [
          "E",
          "E",
          "E",
          "E",
          "F"
        ],
        "1/32",
        "4821877/9600000"
      ],
      [
        "4821877/307200000",
        [
          "E",
          "E",
          "E",
          "F",
          "E"
        ],
        "1/32",
        "4821877/9600000"
      ],
      [
        "4821877/307200000",
        [
          "E",
          "E",
          "F",
          "E",
          "E"
        ],
        "1/32",
        "4821877/9600000"
      ],
      [
        "4821877/307200000",
        [
          "E",
          "F",
          "E",
          "E",
          "E"
        ],
        "1/32",
        "4821877/9600000"
      ],
      [
        "4821877/307200000",
        [
          "F",
          "E",
          "E",
          "E",
          "E"
        ],
        "1/32",
        "4821877/9600000"
      ]
    ]
  },
  {
    "sp": "ABEEEEEE",
    "ext": {
      "E": 2
    },
    "minimum": "1176147/102400000",
    "rows": [
      [
        "25128885389214789/2097152000000000000",
        [
          "E",
          "E"
        ],
        "2792098376579421/209715200000000000",
        "9/10"
      ],
      [
        "25844808049876179/2097152000000000000",
        [
          "E",
          "E",
          "E"
        ],
        "3768014003481/262144000000000",
        "6859/8000"
      ],
      [
        "8283528760689/655360000000000",
        [
          "E",
          "E",
          "E",
          "E"
        ],
        "5085039141/327680000000",
        "1629/2000"
      ],
      [
        "2476099/204800000",
        [
          "E",
          "E",
          "E",
          "E",
          "E"
        ],
        "1/64",
        "2476099/3200000"
      ],
      [
        "1176147/102400000",
        [
          "E",
          "E",
          "E",
          "E",
          "E",
          "E"
        ],
        "1/64",
        "1176147/1600000"
      ]
    ]
  }
]

```

### `math-radio-six-slack-generic/finite_results.json`

```text
[
  {
    "label": "ABF",
    "extras": {
      "F": 7
    },
    "profiles": 140,
    "minimum": [
      28.540732489487674,
      21,
      10,
      "19034576927259866065384830",
      666926713750980923523360
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "extras": {
      "E": 2,
      "F": 6
    },
    "profiles": 193,
    "minimum": [
      12.800969890798504,
      18,
      7,
      "19358053777617187500",
      1512233365343043096
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "extras": {
      "E": 3,
      "F": 5
    },
    "profiles": 185,
    "minimum": [
      9.976037587962226,
      18,
      7,
      "15086096894432812500",
      1512233365343043096
    ],
    "undershoots": []
  },
  {
    "label": "ABEEF",
    "extras": {
      "E": 2,
      "F": 5
    },
    "profiles": 197,
    "minimum": [
      6.906067806792317,
      15,
      7,
      "32180602608000",
      4659757695450
    ],
    "undershoots": []
  },
  {
    "label": "ABFF",
    "extras": {
      "F": 4
    },
    "profiles": 254,
    "minimum": [
      6.518401637002045,
      12,
      5,
      "336697920",
      51653448
    ],
    "undershoots": []
  },
  {
    "label": "ABEFG",
    "extras": {
      "E": 2,
      "F": 3,
      "G": 4
    },
    "profiles": 241,
    "minimum": [
      4.55829919587316,
      13,
      6,
      "8530021500",
      1871316720
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEF",
    "extras": {
      "E": 2,
      "F": 4
    },
    "profiles": 254,
    "minimum": [
      2.6092089728453365,
      12,
      5,
      "134774640",
      51653448
    ],
    "undershoots": []
  },
  {
    "label": "ABFFF",
    "extras": {
      "F": 3
    },
    "profiles": 285,
    "minimum": [
      2.3333333333333335,
      9,
      4,
      "5040",
      2160
    ],
    "undershoots": []
  },
  {
    "label": "ABEEFF",
    "extras": {
      "E": 2,
      "F": 3
    },
    "profiles": 284,
    "minimum": [
      2.3245679939894814,
      12,
      5,
      "120071952",
      51653448
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEEF",
    "extras": {
      "E": 2,
      "F": 3
    },
    "profiles": 284,
    "minimum": [
      1.8264462809917354,
      12,
      5,
      "94342248",
      51653448
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEEEE",
    "extras": {
      "E": 2
    },
    "profiles": 322,
    "minimum": [
      1.4350649350649352,
      12,
      5,
      "74126052",
      51653448
    ],
    "undershoots": []
  }
]
```

### `math-radio-six-slack-generic/rank3_log.json`

```text
[
  {
    "D": 12,
    "a": 5,
    "ext": [
      2,
      3,
      4
    ],
    "path": "93562560",
    "pure": "174204576",
    "ref": 51653448,
    "ratios": [
      1.8113516836281676,
      3.372564325231493
    ]
  },
  {
    "D": 15,
    "a": 7,
    "ext": [
      3,
      5
    ],
    "path": "22165210980000",
    "pure": "41900458089600",
    "ref": 4659757695450,
    "ratios": [
      4.756730377127361,
      8.991982164762241
    ]
  }
]

```
