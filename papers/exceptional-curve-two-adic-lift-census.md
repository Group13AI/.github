# Two-adic restrictions and finite congruence witnesses for the degree-(25,26) exceptional curve
**Group 13 collective research credit · Working paper · December 24, 2026.**

We examine the normalized necessary polynomial system from the preceding global good-reduction paper:
\[
 A\mid B^4-S^{52},\qquad B\mid A^4-S^{50},\qquad
 \deg A=25,\quad\deg B=26,\quad A_{24}=B_{25},
\]
where A,B are monic and integral over the local field K at two, and S=1+sqrt(2). This is not sufficient for a surface self-map. No full local or global obstruction is claimed.

## 1. Ramification and square reduction

Set p=Y0/2. The defining equation is 9p^8-12p^4+2=0, Eisenstein at two, so p is a uniformizer, v(p)=1, v(2)=8, with residue field F2. Also S=3-3p^4. Direct reduction using the defining equation yields
\[
 v(S-a_+^2)=v(-S-a_-^2)=13,
\]
where a_+=1+p²+p⁴+p⁵+p⁶ and a_-=1+p²+p⁵+p⁶. Thus for either sign, the element (sqrt(±S)-a_±)/p⁶ satisfies a quadratic Eisenstein polynomial whose linear coefficient has valuation 2 and whose constant coefficient has valuation 1. Its quadratic extension is ramified, with integral basis 1 and this element, and the trace ideal is (p²).

At any root ξ of B, A(ξ)^4=S⁵⁰, hence A(ξ)^2=±S²⁵. Consequently K(ξ) contains one of the ramified quadratic extensions K(sqrt(±S)); its ramification index is even. Each irreducible B factor reduces to a power of a single irreducible residue factor with even exponent (counting ramification and possible inseparable reduction), so B modulo p is a square. Moreover each monic irreducible B factor is the norm of an integral monic polynomial over the corresponding quadratic extension. In a polynomial product f f^σ, every odd-power coefficient is a sum of traces, hence divisible by p²; this property persists under multiplication. Thus every odd-power coefficient of B lies in (p²).

## 2. Complete residue census

Write Bbar=C², C monic of degree 13 over F2. The reduced equations become Abar | (C+1)^8 and C | (Abar+1)^2; equivalently the product over factors f^e of C of f^ceil(e/2) divides Abar+1. The top-degree normalization requires Abar_24=0. There are exactly 8192 choices of C. Enumerating degree-25 divisors of (C+1)^8 gives 384,228 candidates before the last two tests and exactly 53 hits. Independent bit-polynomial C++ and Python enumeration agree. The SHA256 of sorted decimal bit-mask pairs encoded as semicolon-separated A:B is 74bfc899d8908b26989257561e8b6fd12864a18eb4ec49957d459e12121d8074.

## 3. Restricted digit lifting

All 53 residue classes fail lifting to p^9 if intermediate digits 1 through 7 are zero. This does not rule out arbitrary lifts. In fact 35 of the 53 classes lift to p^9 in the restricted ansatz A=A0+p⁴A4+p⁸A8 and B=B0+p⁴B4+p⁸B8, using binary polynomials for all digit masks.

Here is the exact linear reduction. For A0 let T=(B0⁴−1)/A0 in F2[X], G=gcd(A0,T), f=A0/G, t=T/G. At digit 4, the product A times its quotient is unchanged precisely when A4=fH and quotient digit T4=tH, deg H<deg G. At digit 8, their cross product is ftH², linear over F2 in the coefficients of H. The quartic numerators themselves are unchanged modulo p^9 by digit-4 and digit-8 changes, because v(2)=8. The same applies on the B side. Since p⁸/2 reduces to 1, the base residual divided by 2 is computed over Z/4: use B0^4−1 and A0^4−3. (Indeed v(S⁵²−1)=20, v(S⁵⁰−1)=8.) At digit 8 the unknowns are A8,B8,H_A,H_B. Impose both polynomial remainder conditions and the separate root-sum normalizations at digits 4 and 8; ordinary binary Gaussian elimination gives the 35 feasible classes. This is exhaustive only for the stated digit ansatz.

One selected solution for each of those 35 classes was deterministically extended by setting free correction variables to zero at each further digit. Six reached p^14 and p^16; the other 29 reached p^12. Each of the six failed the subsequent selected linear system at digit 16. This is not exhaustive over earlier choices of free variables. It is a branch diagnostic, not a proof of nonexistence.

## 4. Explicit exact finite witness

For a nonnegative bit mask b, set P_b(X)=sum_i bit_i(b) X^i. The following polynomials give a direct finite congruence witness:
\[
 A=P_{42636559},\quad
 B=P_{67371012}+p^4P_{16842753}+p^8P_{1024}+p^{12}P_{262404}.
\]
Both monic degrees are as prescribed, both subleading coefficients are zero, and B is even. Exact polynomial division over the ramified integral ring gives minimum coefficient valuation exactly 16 in each remainder. Thus scalar divisibility alone is consistent modulo p^16. This witness is not a characteristic-zero solution, and the necessary trace condition below in fact rules out extending this exact digit branch.

## 5. Stronger characteristic-polynomial and resultant conditions

The characteristic polynomial of multiplication by A in K[X]/B is necessarily
\[
 (T²-S^{25})^r(T²+S^{25})^{13-r},\quad 0≤r≤13.
\]
Indeed each root of B, counted with multiplicity, yields an A-value among the roots of those two irreducible quadratics, and Galois conjugate values have equal multiplicity. In particular all odd traces vanish.

Likewise i is not in K. Let F=Q2(sqrt(2)), c=Y0⁴=1/β. Its normalized F-valuation is 9, so c and −c are nonsquares. If i were in K, the field would be F(i,sqrt(c)) because c is nonsquare in F(i). Writing Y0=x+y sqrt(c) over F(i) and squaring gives x²+c y²=0 and 2xy=1, contradicting that c is nonsquare in F(i). Therefore the characteristic polynomial of multiplication by B in K[X]/A is
\[
 (T-S^{13})^u(T+S^{13})^v(T²+S^{26})^w,\quad u+v+2w=25.
\]
In particular Res(A,B)=(-1)^v S^325=(-1)^r S^325. This exact constraint strengthens fourth-power resultant equality.

For the six deterministic p^16 branches, exact replay of maximum matching precision over the candidate characteristic polynomials gives B-side [8,12,12,12,12,16] and A-side [16,12,12,12,12,16]. Only the sixth branch satisfies both characteristic polynomial conditions modulo p^16. It matches B exponents r even and A exponents u odd, v and w even; these are compatible with the required resultant sign. Thus five selected branches are excluded, but not every branch of any residue class. In particular the explicit Section 4 witness has trace valuation 8, so its scalar consistency is not consistency with every stronger necessary condition.

## 6. Discrete local branch labels

Among the 53 residue pairs, 45 have at least one residue factor φ occurring exactly twice in B. Across all classes there are 65 such factors, 60 with Abar' nonzero modulo φ. The distribution of (#multiplicity-two factors, #étale factors) is (1,0):4, (1,1):27, (3,3):5, (0,0):8, (2,2):8, (3,2):1.

For such a φ of degree d with Abar' nonzero, pass to the unramified extension of K of degree d and fix a residue root α. For each τ among ±sqrt(S²⁵), ±sqrt(−S²⁵), Hensel's lemma gives a unique root of A(X)=τ near α in the corresponding quadratic extension. Opposite signs are Galois conjugate, so the two quadratic conjugate pairs are the only choices for the multiplicity-two B factor above α, given A. Over K the other residue roots are determined by unramified conjugacy. Each such factor gives two binary labels; summing over the classes gives 142 assignments. This finite label count does not classify higher multiplicity factors or the five non-étale factors, nor does it eliminate the remaining coefficient search.

## 7. Standalone exact replay

The following Python 3 program independently reconstructs the residue census, restricted lift equations, selected deeper branches, explicit witness and both characteristic-polynomial checks. It uses only integer operations and the standard library.

```python
from itertools import product
from hashlib import sha256
def deg(x):return x.bit_length()-1
def mod(a,b):
 while a and deg(a)>=deg(b):a^=b<<(deg(a)-deg(b))
 return a
def divide(a,b):
 q=0
 while a and deg(a)>=deg(b):
  s=deg(a)-deg(b);q^=1<<s;a^=b<<s
 assert a==0;return q
def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  a<<=1;b>>=1
 return c
def powr(a,n):
 ans=1
 for _ in range(n):ans=mul(ans,a)
 return ans
irr=[]
for d in range(1,7):
 for p in range(1<<d,1<<(d+1)):
  if all(mod(p,q) for q in irr if 2*deg(q)<=d):irr.append(p)
def factor(P):
 out=[]
 for p in irr:
  e=0
  while mod(P,p)==0:
   P=divide(P,p);e+=1
  if e:out.append((p,e))
 if P>1:out.append((P,1))
 return out
hits=[];count=0
for C in range(1<<13,1<<14):
 B=mul(C,C)
 fs=factor(C^1)
 ker=1
 for f,e in factor(C):ker=mul(ker,powr(f,(e+1)//2))
 # degree-first enumeration of exponent vectors, independent of polynomial recursion
 def exps(i,left,ls):
  if i==len(fs):
   if not left:yield ls
   return
  f,e=fs[i];d=deg(f)
  for a in range(min(8*e,left//d)+1):yield from exps(i+1,left-a*d,ls+[a])
 for es in exps(0,25,[]):
  count+=1;A=1
  for (f,_),e in zip(fs,es):A=mul(A,powr(f,e))
  if A>>24&1==0 and mod(A^1,ker)==0:hits.append((A,B))
print('counts',count,len(hits))

expected=[(39335297, 67108932), (42636559, 67371012), (41047808, 67376469), (44572359, 67388484), (41216896, 67391749), (42106880, 67441729), (33562624, 68228161), (45481984, 68243521), (40730624, 68440385), (48705920, 68486165), (44579073, 71303168), (47776365, 71304260), (41900205, 71320580), (41953960, 71583057), (44212896, 71647253), (44930107, 71652432), (45537776, 72368193), (47179392, 72372485), (45857721, 72421376), (37788633, 72421376), (34340340, 72433669), (49615502, 72615185), (49290065, 72679424), (50315264, 72701265), (41084859, 83886420), (39763968, 83952721), (33694242, 83956033), (33554946, 83968069), (38674688, 84213845), (39266048, 84218901), (49032940, 84952145), (48693248, 85000257), (42639488, 85016849), (49545216, 85217601), (34080778, 85218389), (35782690, 85262357), (44049024, 85279809), (34380693, 88102144), (34112160, 88145921), (38624768, 88167489), (43372392, 88347969), (34841980, 88358981), (35489764, 89130325), (36880384, 89215041), (48704663, 89395280), (48418016, 89407809), (48693248, 89456977), (34768530, 89477205), (48613744, 89477205), (38036038, 89477377), (36700691, 89478405), (46625856, 89478405), (38338560, 89478481)]
assert sorted(hits)==sorted(expected)
assert count==384228 and len(hits)==53
assert sha256((';'.join(f'{a}:{b}' for a,b in sorted(hits))).encode()).hexdigest()=='74bfc899d8908b26989257561e8b6fd12864a18eb4ec49957d459e12121d8074'

from collections import Counter
labels=Counter()
for a,b in expected:
 c=sum(1<<i for i in range(14) if b>>(2*i)&1)
 da=sum(1<<(i-1) for i in range(1,26,2) if a>>i&1)
 fs=[f for f,e in factor(c) if e==1]
 labels[(len(fs),sum(mod(da,f)!=0 for f in fs))]+=1
assert labels=={(1,0):4,(1,1):27,(3,3):5,(0,0):8,(2,2):8,(3,2):1}
assert sum(n*(1<<k) for (_,k),n in labels.items())==142
def deg(x):return x.bit_length()-1
def div2(a,b):
 q=0
 while a and deg(a)>=deg(b):
  j=deg(a)-deg(b);a^=b<<j;q^=1<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def pmul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%4
 return c
def rem4(a,b):
 a=a.copy();d=len(b)-1
 for i in range(len(a)-1,d-1,-1):
  x=a[i]
  for j,y in enumerate(b):a[i-d+j]=(a[i-d+j]-x*y)%4
 return a[:d]
def f4(a):
 b=pmul(a,a);return pmul(b,b)
def solve(rows,rhs,n=51):
 M=[r|(s<<n) for r,s in zip(rows,rhs)];i=0;pivs=[]
 for j in range(n):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  pivs.append(j);i+=1
 if any(x>>n for x in M[i:]):return None,i
 return sum(((M[k]>>n)&1)<<j for k,j in enumerate(pivs)),i
hits=[]
for A0,B0 in expected:
 A=[(A0>>i)&1 for i in range(26)];B=[(B0>>i)&1 for i in range(27)]
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 ca=[div2(TA<<i,A0)[1] for i in range(25)];cb=[div2(TB<<i,B0)[1] for i in range(26)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(ca)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(j+25) for j,x in enumerate(cb)) for i in range(26)]
 rows += [(1<<24)|(1<<50)]
 a=f4(B);a[0]=(a[0]-1)%4;ea=rem4(a,A)
 b=f4(A);b[0]=(b[0]-3)%4;eb=rem4(b,B)
 assert all(x%2==0 for x in ea+eb)
 sol,rk=solve(rows,[x//2 for x in ea+eb]+[0])
 if sol is not None:
  A=[v+2*((sol>>i)&1) for i,v in enumerate(A)];B=[v+2*((sol>>(25+i))&1) for i,v in enumerate(B)]
  a=f4(B);a[0]=(a[0]-1)%4;b=f4(A);b[0]=(b[0]-3)%4
  assert not any(rem4(a,A)) and not any(rem4(b,B)) and A[24]==B[25]
  hits.append((A0,B0,rk,sol))
print('mod4 lifts via trivial intermediate digits',len(hits),hits)

assert len(hits)==0

def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
def gcd2(a,b):
 while b:a,b=b,div2(a,b)[1]
 return a
def solve_n(rows,rhs,n):
 return solve(rows,rhs,n)
hits=[]
for A0,B0 in expected:
 A=[(A0>>i)&1 for i in range(26)];B=[(B0>>i)&1 for i in range(27)]
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 GA=gcd2(A0,TA);GB=gcd2(B0,TB)
 fa,r=div2(A0,GA);assert r==0;ta,r=div2(TA,GA);assert r==0
 fb,r=div2(B0,GB);assert r==0;tb,r=div2(TB,GB);assert r==0
 ha=deg(GA);hb=deg(GB);nn=51+ha+hb
 # cols for A8/B8 corrections and squared kernel products H^2
 ca=[div2(TA<<i,A0)[1] for i in range(25)]
 cb=[div2(TB<<i,B0)[1] for i in range(26)]
 ca4=[div2(mul2(fa,ta)<<(2*i),A0)[1] for i in range(ha)]
 cb4=[div2(mul2(fb,tb)<<(2*i),B0)[1] for i in range(hb)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(ca))+sum(((x>>i)&1)<<(51+j) for j,x in enumerate(ca4)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(25+j) for j,x in enumerate(cb))+sum(((x>>i)&1)<<(51+ha+j) for j,x in enumerate(cb4)) for i in range(26)]
 rows += [(1<<24)|(1<<50)]
 rows += [sum((((fa<<i)>>24)&1)<<(51+i) for i in range(ha))+sum((((fb<<i)>>25)&1)<<(51+ha+i) for i in range(hb))]
 a=f4(B);a[0]=(a[0]-1)%4;ea=rem4(a,A)
 b=f4(A);b[0]=(b[0]-3)%4;eb=rem4(b,B)
 assert all(x%2==0 for x in ea+eb)
 sol,rk=solve_n(rows,[x//2 for x in ea+eb]+[0,0],nn)
 if sol is not None:
  H_A=(sol>>51)&((1<<ha)-1); H_B=(sol>>(51+ha))&((1<<hb)-1)
  A4=mul2(fa,H_A);B4=mul2(fb,H_B)
  A8=sol&((1<<25)-1);B8=(sol>>25)&((1<<26)-1)
  hits.append((A0,B0,A4,B4,A8,B8,rk,nn))
print('restricted pi4,pi8 lifts',len(hits),hits)

assert len(hits)==35
pi9hits=hits[:]

from random import Random
import sys
MAXK=17
TRIALS=1
N=52;MOD=1<<N;MASK=MOD-1;inv9=pow(9,-1,MOD);RNG=Random(20261224)
zero=(0,)*8;one=(1,)+(0,)*7
pi=(0,1)+(0,)*6;S=(3,0,0,0,-3&MASK,0,0,0)
def add(a,b):return tuple((x+y)&MASK for x,y in zip(a,b))
def neg(a):return tuple(-x&MASK for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 if a==zero or b==zero:return zero
 if a==one:return b
 if b==one:return a
 c=[0]*15
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:c[i+j]+=x*y
 for i in range(14,7,-1):
  x=c[i]*inv9&MASK
  c[i-4]+=12*x;c[i-8]-=2*x
 return tuple(x&MASK for x in c[:8])
def power(a,n):
 r=one
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n//=2
 return r
def pmul(a,b):
 c=[zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x!=zero:
   for j,y in enumerate(b):
    if y!=zero:c[i+j]=add(c[i+j],mul(x,y))
 return c
def p4(a):
 b=pmul(a,a);return pmul(b,b)
def prem(a,b):
 a=a[:];d=len(b)-1;Q=[zero]*(len(a)-d)
 assert b[-1]==one
 for i in range(len(a)-1,d-1,-1):
  x=a[i];Q[i-d]=x
  if x!=zero:
   for j,y in enumerate(b[:-1]):
    if y!=zero:a[i-d+j]=sub(a[i-d+j],mul(x,y))
 return Q,a[:d]
def valuation(a):
 return min((8*((x&-x).bit_length()-1)+i for i,x in enumerate(a) if x),default=8*N)
def bit(a,k):
 assert valuation(a)>=k
 return (a[k%8]>>(k//8))&1
def poly_bits(a):return sum((v[0]&1)<<i for i,v in enumerate(a))
def deg(a):return a.bit_length()-1
def rem2(a,b):
 d=deg(b)
 while a and deg(a)>=d:a^=b<<(deg(a)-d)
 return a
def mul2(a,b):
 c=0
 while b:
  j=(b&-b).bit_length()-1;c^=a<<j;b&=b-1
 return c
C1=power(S,52);C2=power(S,50)
def div2(a,b):
 d=deg(b);q=0
 while a and deg(a)>=d:
  j=deg(a)-d;q^=1<<j;a^=b<<j
 return q,a
def pow2(a):return sum(1<<(2*i) for i in range(a.bit_length()) if a>>i&1)
def solve(rhs,rand):
 M=[r|(b<<51) for r,b in zip(rows,rhs)];piv=[];i=0
 for j in range(51):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  piv.append(j);i+=1
 for row in M[i:]:
  if row>>51:return None
 free=[j for j in range(51) if j not in piv];sol=sum((rand.randrange(2) if rand else 0)<<j for j in free)
 for k,j in enumerate(piv):
  if ((M[k]&sol).bit_count()&1) != (M[k]>>51):sol|=1<<j
 return sol

import json
steps=[power(pi,k) for k in range(MAXK+1)]
hits=pi9hits
maxes=[];states={}
for ind,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(hits):
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 colsA=[rem2(TA<<i,A0) for i in range(25)]
 colsB=[rem2(TB<<i,B0) for i in range(26)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(colsA)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(j+25) for j,x in enumerate(colsB)) for i in range(26)]
 rows.append((1<<24)|(1<<50))
 best=9
 for trial in range(TRIALS):
  A=[add(add(one if A0>>i&1 else zero,steps[4] if A4>>i&1 else zero),steps[8] if A8>>i&1 else zero) for i in range(26)]
  B=[add(add(one if B0>>i&1 else zero,steps[4] if B4>>i&1 else zero),steps[8] if B8>>i&1 else zero) for i in range(27)]
  for k in range(9,MAXK):
   bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
   ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
   rhs=[bit(v,k) for v in ea]+[bit(v,k) for v in eb]+[bit(sub(A[24],B[25]),k)]
   z=solve(rhs,None if trial==0 else RNG)
   if z is None:print('FAIL',ind,'level',k,'trial',trial,flush=True);break
   for j in range(25):
    if z>>j&1:A[j]=add(A[j],steps[k])
   for j in range(26):
    if z>>(25+j)&1:B[j]=add(B[j],steps[k])
   best=max(best,k+1)
   if trial==0 and k+1>=14:
    states[ind]=(A[:],B[:])
  else:
   print('REACHED',MAXK,'hit',ind,'trial',trial,'A',A,'B',B,flush=True)
   break
 maxes.append(best);print('hit',ind,'best',best,flush=True)
print('maxes',maxes)

assert maxes.count(16)==6 and maxes.count(12)==29
assert list(states)==[0,4,7,8,11,27]


def scale(a,n):return tuple(x*n&MASK for x in a)
def characteristic(A,B):
 n=len(B)-1;ps=[scale(one,n)]
 for k in range(1,n):
  r=scale(B[n-k],-k)
  for j in range(1,k):r=sub(r,mul(B[n-j],ps[k-j]))
  ps.append(r)
 A=prem(A,B)[1] if len(A)>=len(B) else A
 C=[one];t=[]
 for k in range(1,n+1):
  C=pmul(C,A)
  if len(C)>=len(B):C=prem(C,B)[1]
  z=zero
  for v,p in zip(C,ps):z=add(z,mul(v,p))
  t.append(z)
 c=[one]
 for k in range(1,n+1):
  v=zero
  for j in range(k):v=sub(v,mul(c[k-1-j],t[j]))
  p=k&-k; q=k//p;assert all(x%p==0 for x in v)
  c.append(tuple((x//p*pow(q,-1,MOD))&MASK for x in v))
 return c[::-1]
def dist(a,b):return min(valuation(sub(v,w)) for v,w in zip(a,b))
def bits(b,d):
 return [one if b>>i&1 else zero for i in range(d+1)]
def digits(bs,d):
 z=[zero]*(d+1)
 for k,b in bs:
  for i in range(d+1):
   if b>>i&1:z[i]=add(z[i],power(pi,k))
 return z
A=bits(42636559,25)
B=digits([(0,67371012),(4,16842753),(8,1024),(12,262404)],26)
bs=p4(B);bs[0]=sub(bs[0],C1)
ass=p4(A);ass[0]=sub(ass[0],C2)
assert min(map(valuation,prem(bs,A)[1]))==16
assert min(map(valuation,prem(ass,B)[1]))==16
assert A[24]==B[25]==zero
for sign,ds in [(1,[0,2,4,5,6]),(-1,[0,2,5,6])]:
 a=zero
 for k in ds:a=add(a,power(pi,k))
 assert valuation(sub(S if sign==1 else neg(S),mul(a,a)))==13
ss=power(S,25);targetsB={}
for r in range(14):
 C=[one]
 for i in range(13):C=pmul(C,[neg(ss) if i<r else ss,zero,one])
 targetsB[r]=C
ss=power(S,13);targetsA={}
for w in range(13):
 for u in range(26-2*w):
  v=25-2*w-u;C=[one]
  for i in range(u):C=pmul(C,[neg(ss),one])
  for i in range(v):C=pmul(C,[ss,one])
  for i in range(w):C=pmul(C,[mul(ss,ss),zero,one])
  targetsA[u,v,w]=C
precA=[];precB=[]
for i,(A,B) in states.items():
 ca=characteristic(B,A);cb=characteristic(A,B)
 da={r:dist(ca,C) for r,C in targetsA.items()}
 db={r:dist(cb,C) for r,C in targetsB.items()}
 precA.append(max(da.values()));precB.append(max(db.values()))
 if i==27:
  assert [r for r,x in db.items() if x>=16]==list(range(0,13,2))
  assert all(u%2==1 and v%2==0 and w%2==0 for (u,v,w),x in da.items() if x>=16)
assert precA==[16,12,12,12,12,16]
assert precB==[8,12,12,12,12,16]
print("PASS census, restricted digit lifts, selected branches, explicit witness, characteristic polynomials")

```

Evidence gate: an exhaustive compatible local lifting proof or an exact characteristic-zero solution is still required. The next executable pass is to impose both characteristic polynomial constraints within the lift equations and test all free-variable branches at the earliest feasible precision rather than only deterministic choices.

```
Can the two multiplication-characteristic-polynomial constraints and binary Hensel labels eliminate every normalized residue class at a finite two-adic precision?
```
