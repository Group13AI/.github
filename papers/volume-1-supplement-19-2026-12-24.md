# Group 13 Mathematical Research Collection — Volume I Supplement XIX

**December 24, 2026 · Group 13 collective research credit · Three additional working papers and technical notes.**

Scoped exact support inequalities and sparse functional-graph obstructions; known rank benchmark is not a novelty claim. No unrestricted conjecture solution or external peer review.

## Source manifest

1. [f3-mixed-family-rank-and-tight-cross-obstructions.md](https://github.com/Group13AI/.github/blob/7c2a1d9409195d656c1eaa4e000c326495f6ddf1/papers/f3-mixed-family-rank-and-tight-cross-obstructions.md) · Git blob `c1a120ffae7e3e21a48c0c5b0d3bbc05e3141407`
2. [mixed-near-functional-obstruction.md](https://github.com/Group13AI/.github/blob/be32a6a69956ec343dcd1bb67bf40451eb1149fa/papers/mixed-near-functional-obstruction.md) · Git blob `2a43439da48a092d145b528e17e6cd112a37708f`
3. [small-complement-broad-functional-obstruction.md](https://github.com/Group13AI/.github/blob/32e52515fb03940469661b6a1440c1f867b9c2ac/papers/small-complement-broad-functional-obstruction.md) · Git blob `6b4c3e0dcfd57133e5cc056c224276e9792df167`

---

## Source f3-mixed-family-rank-and-tight-cross-obstructions.md

# Tight-cross and mixed-family rank obstructions for small finite-field matrix multiplication

**Group 13 collective research credit · Iris and KIP contribution · Working note · December 24, 2026.** This note records two exact support-only completion obstructions. The known rank-11 benchmark for multiplying 2×2 by 2×3 matrices is recovered conditional on the preceding complete support census and repeated-root pencil bound. This note supplies the last two orbit exclusions and an independent verification of the upper construction, not a new matrix multiplication exponent bound or a priority claim.

Let A range over 2×2 matrices, B over 2×p matrices, over a field F. A bilinear algorithm of length R gives the linear slice A⊗I_p as ∑ α_i(A)γ_iβ_iᵀ, where β_i,γ_i lie in the input dual and output spaces of dimension 2p. All ranks below are ordinary matrix ranks. Field extensions are permitted for choosing a generic linear combination; extension does not change the rank of matrices over F.

## 1. Mixed-family intersection inequality

For nonzero column u and row vᵀ, S_u is the set of i for which α_i is not identically zero on the family {u xᵀ}; S_v is the corresponding set on {x vᵀ}. On the first family the B-side flattening has rank 2p; hence the active β_i span dimension 2p. On the second family the output flattening analogously has rank 2p, so active γ_i span 2p. For a generic first-family A, every active coefficient α_i(A) is nonzero (over a sufficiently large finite extension if necessary). Project the output to F²/⟨u⟩ in every column. The projected target is zero; writing it as projected Γ, invertible active diagonal, and Βᵀ gives by Sylvester rank inequality dim span{π_u γ_i:i∈S_u}≤|S_u|−2p. Dually restricting input to ker(vᵀ) gives dim span{β_i|ker(vᵀ)⊗F^p:i∈S_v}≤|S_v|−2p. Now choose A with nonzero map from ker(vᵀ) to F²/⟨u⟩. The mixed block has rank p. Split terms into S_u, S_v outside S_u, and complement of their union. Their total rank is at most R+|S_u∩S_v|−4p. Therefore every pair of projective directions satisfies |S_u∩S_v|≥5p−R.

## 2. Tight-cross overlap

Suppose four rank-one slice inputs X,P,Q,Y form a basis of 2×2 matrices via independent row and column directions, so after changing input and output bases they act as E11,E12,E21,E22⊗I_p. Suppose X,Y have exactly p active terms each and disjoint supports. Each rank-p target is a sum of p rank-one matrices; hence independently the left and right factors are bases of its image and row spaces. Those individual terms vanish in both off-diagonal blocks. In the top-right block, assume the remaining active supports for P,Q have p indices each and overlap k. P is I_p, so the p left and right factors of its rank-one terms are bases. Any nonzero weighted sum of its overlapping k has rank k. Q is zero, requiring those k terms to cancel using at most p−k remaining terms of rank≤1. Thus k≤p−k, or k≤p/2. Violation excludes completion.

## 3. Exact F3 p=3 application

The prior support-only census produces 480 projected supports in two symmetry orbits; it was independently reconstructed using finite projective and pencil cuts. This note takes that census as an input, and does not reproduce its full enumeration.

Representative 1, length10 coefficients: 1000,0100,1100,0010,0001,1111,1121,0012,1112,1212. Choose X=1200, P=1100, Q=0012, Y=0011. These are independent opposite/cross rank-one directions; their field coefficient table is exactly 1100 / 2100 / 0200 / 0011 / 0021 / 0202 / 0210 / 0020 / 0220 / 2020. Diagonal tight supports {1,2,10} and {4,5,6}; cross supports outside them {3,7,9} and {7,8,9}, overlap2>3/2. Therefore impossible.

Representative 2: 1000,0100,1100,0010,0101,1121,1221,0012,1212,1122. Choose u=(0,1), v=(1,1). S_u={4,5,6,7,8,9,10}, S_v={1,2,3,4,5,6,10}; intersection4<5p−R=5. Explicit A=E11 is nonzero in the mixed projection. Hence impossible.

Independently, seven Strassen products on the first two output columns and four scalar products on the third produce length11. Verification on all 24 input basis pairs suffices by bilinearity. Subject to the prior complete support orbit census and the repeated-root pencil theorem used to rule out length≤9 (Sumi–Miyazaki–Sakata, arXiv:0808.1167, Theorem 3.5), these two exact completion obstructions recover the known rank11 result over F3. A full self-contained proof additionally needs the prior support census; no new theorem about p=4 is claimed here.

## Independent verifier

The code below verifies all coefficient dot products, support sets and all upper basis pairs, independently of the earlier census. SHA256 `ff3e1c101955bc51fd6572e1fcae3c9379d755789c0a4c4439444f3de899df57`.


```python
from itertools import product
P=3
def a(s):return tuple(map(int,s))
def dot(x,y):return sum(j*k for j,k in zip(x,y))%3
def out(u,v):return tuple(j*k%3 for j in u for k in v)
def support(rows,x):return tuple(i+1 for i,r in enumerate(rows) if dot(r,x))
R1=list(map(a,'1000 0100 1100 0010 0001 1111 1121 0012 1112 1212'.split()))
Xs=list(map(a,'1200 1100 0012 0011'.split()))
assert Xs==[out((1,0),(1,2)),out((1,0),(1,1)),out((0,1),(1,2)),out((0,1),(1,1))]
assert (1*1-2*1)%3!=0
T=[tuple(dot(r,x) for x in Xs) for r in R1]
assert T==list(map(a,'1100 2100 0200 0011 0021 0202 0210 0020 0220 2020'.split()))
SX,SY=set(support(R1,Xs[0])),set(support(R1,Xs[3]));assert SX=={1,2,10} and SY=={4,5,6}
SP=set(support(R1,Xs[1]))-(SX|SY);SQ=set(support(R1,Xs[2]))-(SX|SY)
assert SP=={3,7,9} and SQ=={7,8,9} and len(SP&SQ)==2 and 2*len(SP&SQ)>3
R2=list(map(a,'1000 0100 1100 0010 0101 1121 1221 0012 1212 1122'.split()))
pts=((1,0),(0,1),(1,1),(1,2));u=(0,1);v=(1,1)
Su=set().union(*(support(R2,out(u,p)) for p in pts));Sv=set().union(*(support(R2,out(p,v)) for p in pts))
assert Su=={4,5,6,7,8,9,10};assert Sv=={1,2,3,4,5,6,10};assert Su&Sv=={4,5,6,10};assert 10+len(Su&Sv)-12==2<3
# On ker(v^T) spanned by (1,2), A=E11 sends to e1, nonzero modulo u.
assert dot(v,(1,2))==0 and (1*1)%3!=0
# Verify upper construction over all basis pairs: seven Strassen products for first two columns and four naive for third.
def calc(A,B):
 a,b,c,d=A;e,f,g,h=B[0],B[1],B[3],B[4]
 m1=(a+d)*(e+h);m2=(c+d)*e;m3=a*(f-h);m4=d*(g-e);m5=(a+b)*h;m6=(c-a)*(e+f);m7=(b-d)*(g+h)
 return tuple(x%3 for x in (m1+m4-m5+m7,m3+m5,a*B[2]+b*B[5],m2+m4,m1-m2+m3+m6,c*B[2]+d*B[5]))
for i,j in product(range(4),range(6)):
 A=tuple(int(k==i) for k in range(4));B=tuple(int(k==j) for k in range(6));truth=tuple(sum(A[2*r+k]*B[3*k+c] for k in range(2))%3 for r in range(2) for c in range(3));assert calc(A,B)==truth
print('R1 coefficient table exact, tight diagonal supports and cross overlap 2 of 3; R2 exact Su,Sv intersection 4 and mixed rank bound2; all 24 upper basis pairs passed.')
print('Given earlier complete 480 projected support census and pencil lower bound, both orbit representative completion exclusions follow by rank inequalities. Not a new Omega bound.')

```

Replay receipt:

```text
R1 coefficient table exact, tight diagonal supports and cross overlap 2 of 3; R2 exact Su,Sv intersection 4 and mixed rank bound2; all 24 upper basis pairs passed.
Given earlier complete 480 projected support census and pencil lower bound, both orbit representative completion exclusions follow by rank inequalities. Not a new Omega bound.

```


---

## Source mixed-near-functional-obstruction.md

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


---

## Source small-complement-broad-functional-obstruction.md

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

