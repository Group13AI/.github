# A balanced magnitude class has at most sixteen nodes in a one-zero positive R8 radial quartic when every level contains both signs

**Group 13 collective credit · Working paper · December 24, 2026.** Exact algebraic obstruction and finite integer verification; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Sign-balance and large splits](r8-positive37-one-zero-two-magnitude-sign-balance.md) · [8+28 and 10+26](r8-positive37-one-zero-two-magnitude-middle-splits.md) · [12+24](r8-positive37-one-zero-two-magnitude-12-24-exclusion.md) · [14+22](r8-positive37-one-zero-two-magnitude-14-22-exclusion.md) · [16+20 and field-square criterion](r8-positive37-one-zero-two-magnitude-16-20-exclusion.md) · [Final 18+18 exclusion](r8-positive37-one-zero-two-magnitude-18-18-exclusion.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose every nonzero absolute defect magnitude occurs with both signs. Every *sign-balanced* magnitude class then has at most sixteen nodes.

In particular, if there are exactly three magnitudes and each class is sign-balanced, their unordered half-class sizes must be one of
\[
(2,8,8),(3,7,8),(4,6,8),(4,7,7),(5,5,8),(5,6,7),(6,6,6).
\]
This is an obstruction, not an existence claim for those patterns. The other classes need not be individually sign-balanced for the first theorem; they must each contain both signs. Cases with a monochromatic magnitude, unrestricted positive rank 37, signed rank and border rank remain open.

## 1. One-zero data and the large-class upper bound

The established one-zero reduction supplies 36 unit vectors in seven real dimensions, signed nonzero defects \(\rho_i\) and weights \(\alpha_i=(35+\rho_i^2)^{-1}\) of total one. Distinct inner products satisfy
\[
K(c)=(63c^2+14c-7)/2=-\rho_i\rho_j.
\]
Let a balanced class have \(m\) nodes of each sign and squared defect \(t>0\). If \(m<18\), all other nodes have weights strictly below \(1/35\). Thus
\[
1<\frac{2m}{35+t}+\frac{36-2m}{35},\qquad 0<t<\frac{35}{2m-1}.
\]
The displayed inequality is equivalent to the bound (the left side is the strict upper bound for actual total mass). For \(m=18\), the mass equation forces \(t=1\) and uniform weights, already excluded by the one-zero weight obstruction.

For \(10\le m\le17\), exactly the same within-class arguments as the linked two-magnitude papers apply: after sign balance has been assumed, their size-dependent proofs use only \(0<t<35/(2m-1)\), two-distance Gram equations within the large class, and for the field-square proof the two opposing sign cells of that same class. Scalar substitutions using the other squared magnitude are only used there to obtain this bound. Specifically the proofs for 2+34, 4+32, 6+30, 8+28, 10+26, 12+24, 14+22 and 16+20 use, respectively, integrality, trace or adjacency spectrum, bipartite rank, rank-drop/trace and parity, or the cross-sign field-square obstruction. None requires that the remaining nodes have any particular number of levels once the bound holds.

It remains to exclude \(m=9\), without assuming that the other eighteen nodes share any single magnitude.

## 2. Same-sign spectra and the strengthened cross-sign condition

For \(m=9\), write \(D=490-126t>0\). A same-sign cell has two permitted off-diagonal inner products \(c_\pm=(-7\pm\sqrt D)/63\). Its Gram matrix scaled by the positive difference is
\[
H=A-\lambda I-qee^T,\quad \lambda=-1/2-35/\sqrt D,\quad q=9/20-\lambda/10>0
\]
where \(A\) is a simple integral adjacency matrix and \(e\) the all-ones vector. We have \(H\succeq0\), rank at most seven. Since \(A-\lambda I=H+qee^T\) is positive semidefinite of rank at most eight, \(\lambda\) is the least eigenvalue. The bound \(t<35/17\) yields the conservative exact interval
\[
-57/20<\lambda<-2.
\]
The eigenvalue is an irrational algebraic integer, of degree \(d\ge2\). Its eigenspace, and every conjugate eigenspace, are orthogonal to \(e\): the least-eigenspace is orthogonal by positivity on it, and the rational invariant span of \(e,Ae,\ldots,A^8e\) is orthogonal to all conjugate spaces by rationality of its characteristic polynomial and symmetry.

Write \(F=\mathbb Q(\lambda)\), \(D'=490+126t\), and
\[
 R=D'/D=(4/5)(\lambda^2+\lambda-1).
\]
The Gram cross block between the two sign cells equals \(C=-J/9+\sqrt{D'}S/63\), with \(S\) an integral sign matrix. If \(R\) is nonsquare in \(F\), then so is \(D'\) because \(\sqrt D\in F\). Conjugation over \(F\) flips \(\sqrt{D'}\). The columns of \(C\) belong to the range of the positive-sign diagonal Gram block (PSD full Gram); conjugation preserves the augmented algebraic rank and hence also gives this inclusion for the conjugated block \(C'\). The same holds for rows in the negative-sign diagonal block. Adding and subtracting the two blocks proves that \(e\) and the columns of \(S\) lie in the positive Gram range, and their transposed counterparts in the negative Gram range.

With \(e\) in range, the Gram kernel equals the least-eigenspace of \(A\), since it is orthogonal to \(e\) and \(A-\lambda I=H+qee^T\). Let the respective least-eigenvalue multiplicities be \(r_+,r_-\ge1\). The rational invariant span generated by the columns of \(S\) and \(e\) is orthogonal to every conjugate eigenvalue space. Therefore both \(S\) and \(J\) have their columns in the complement of dimension \(m-dr_+\), with the corresponding row-space assertion. This improves the previous upper bound (which counted the all-ones term separately) to
\[
\operatorname{rank}C\le m-d\max(r_+,r_-).
\]
Sylvester's inequality on the actual two coordinate matrices gives the opposite bound
\[
\operatorname{rank}C\ge 2m-r_+-r_--7.
\]
The difference is \(m-7+(d-1)\max(r_+,r_-)-\min(r_+,r_-)\ge m-7>0\). Consequently \(R\) is square in \(F\). For a balanced 16-node class the identical argument also proves the square criterion: if \(R\) is nonsquare, field conjugation first puts \(e\) in both ranges, so \(\ker H=\ker(A-\lambda I)\) and rank at most seven ensures a least eigenvalue for \(m=8\). Its interval \(-3<\lambda<-2\), from the mass bound, then forces irrationality. (Here the field can be defined as \(\mathbb Q(\lambda)\) before eigenvalue integrality is inferred.)

## 3. Degree and coefficient bounds for a nine-node sign cell

Let \(r\) denote least-eigenvalue multiplicity in either cell. Every conjugate has multiplicity \(r\), and their orthogonal complement \(V\) has dimension \(n_0=9-dr\ge1\), containing \(e\). Its characteristic polynomial \(P\) is integral monic by monic polynomial division. For \(r\ge2\), \(d\le4\). For \(r=1\), the rank of \(A-\lambda I\) is eight and its Gram subtraction drops rank exactly one. On the complement of the least-eigenspace the determinant lemma gives
\[
1=q,e^T(A|_V-\lambda I)^{-1}e.
\]
Thus \(P(\lambda)+q, e^T\operatorname{adj}(\lambda I-A|_V)e=0\). The polynomial in the argument is rational of degree \(n_0\) and leading coefficient \(1-9/10=1/10\) because the adjugate has leading term \(X^{n_0-1}I\). Hence it is nonzero and \(d\le n_0=9-d\), or \(d\le4\).

Let \(u\) be the sum of conjugates and \(S_0\) their sum of squares. Their contribution to the square-trace is \(r S_0\). The total square trace is twice the number of edges, at most 72. The residual trace is \(-ru\), so
\[
n_0r S_0+r^2u^2\le72 n_0,qquad
|u|\le\lfloor\sqrt{72n_0}/r\rfloor.
\]
The PSD trace on \(V\) is \(-ru-(n_0-9/10)\lambda-81/20\), providing the upper bound \(\lambda\le(-ru-81/20)/(n_0-9/10)\), strict by irrationality. For the monic polynomial with coefficients \(1,-u,v,-w,j\) as applicable, \(S_0=u^2-2v\), \(u^2\le d S_0\). Also \(|v|\le(d-1)S_0/2\le (d-1)72/(2r)\). For degree three, \(27w^2\le S_0^3\). For degree four, each of the four triple products has magnitude at most \((S_0/3)^{3/2}\), so \(27w^2\le16 S_0^3\); and \(|j|\le S_0^2/16\). All bounds follow by Cauchy–Schwarz or AM–GM on the real conjugates. These ranges exhaust all potential graph spectra.

Exact Sturm sequences reject non-real roots, repeated roots and the forbidden least-root intervals. A rational root of a monic integral polynomial is an integer bounded by \(\sqrt{S_0}\); a reducible quartic with no linear factor decomposes into monic integral quadratics whose coefficient sums and products are bounded by \(\sqrt{2S_0}\) and \(S_0/2\). Thus the finite irreducibility check is exhaustive.

## 4. Square-field filters

For degree two, write the smaller root as \((u-\sqrt{u^2-4v})/2\); the exact quadratic-field square test is the one verified in the linked field-square paper. For degrees three and four, \(Z^2=5(\lambda^2+\lambda-1)\) must be the square of an algebraic integer in \(F\). Indeed \(Z=(5/2)\sqrt R\) and its square is integral. Taking all \(d\) embeddings of \(Z\), including repeats if its degree drops, gives a monic integer polynomial through the characteristic polynomial of multiplication by \(Z\). All these values are real. Let \(S_1,T_1,U_1,W_1\) denote the elementary symmetric sums of their squares. For three embeddings with integer elementary symmetric sums \(a,b,c\), the necessary equations are \(a^2-2b=S_1,b^2-2ac=T_1,c^2=U_1\), and \(a^2\le3S_1\). For four embeddings they are
\[
a^2-2b=S_1,\quad b^2-2ac+2h=T_1,\quad c^2-2bh=U_1,\quad h^2=W_1,\quad a^2\le4S_1.
\]
All square-moments are computed by Newton identities. To compute the norm of \(\lambda^2+\lambda-1\), reduce the monic minimal polynomial modulo \(X^2+X-1\) to \(A+BX\). The quadratic's roots have trace −1 and product −1, so its norm/resultant is \(A^2-AB-B^2\). Multiplying by \(5^d\) gives the norm of \(Z^2\). The script checks the finite integer possibilities for \(a,b,c,h\), or \(a,b,c\), and therefore rejects only impossible cases. It accepts necessary conditions, not claimed graphs.

## 5. Conjugated mass obstruction for multiplicity one

For \(r=1\), the rank drops exactly one and the Gram kernel contains a vector of nonzero sum (otherwise it equals the one-dimensional least eigenspace). Thus \(e\not\in\operatorname{range}G\). For *any* other node with signed defect \(\rho_j\), the Gram column against the selected sign cell equals
\[
-e/9+\sqrt{490-126\sqrt t\rho_j}\,S_j/63
\]
with an integral sign vector. The column is in the Gram range by PSD. If its radical is zero, this would already contradict \(e\notin\operatorname{range}G\). If its radical is not in \(F\) but its square is in \(F\), conjugation forces \(e\) into that range, also impossible. To justify membership of the squares without presupposing it, use a kernel vector \(w\in F^9\) with \(w^Te\ne0\), which exists by rational linear algebra over \(F\). The column equation gives
\[
 \sqrt{490-126\sqrt t\rho_j}=(7w^Te)/(w^TS_j)\in F.
\]
The denominator is nonzero, since otherwise the column orthogonality would force \(w^Te=0\). This direct identity avoids any circular field-membership assumption.

Every other magnitude class has both signs by hypothesis, so the preceding identity gives both \(\sqrt{490\pm126\sqrt{t s_j}}\in F\) and hence \(\sqrt{t s_j}\in F\) by subtracting squares. Here \(s_j\) denotes each other squared magnitude. Since \(t=(35-350/(2\lambda+1)^2)/9\in F\) is nonzero, all \(s_j\in F\). Under any embedding \(\sigma:F\to\mathbb R\), the two radical squares remain nonnegative; consequently
\[
0\le t^\sigma s_j^\sigma\le(35/9)^2.
\]
If \(-35<t^\sigma<-35/81\), this gives \(-35<s_j^\sigma\le0\) for every other node. The conjugated mass sum is then at least \(36/35>1\), contradiction. If \(t^\sigma>35/17\), then \(s_j^\sigma\ge0\), and the mass sum is at most \(18/(35+t^\sigma)+18/35<1\), also impossible. Both follow because the original mass identity equals rational 1 and field embeddings preserve nonzero denominators and equality.

In terms of a real conjugate \(\lambda^\sigma\), the negative interval follows from either \(-2<\lambda^\sigma<-1\) or \(0<\lambda^\sigma<1\), since then \(1<(2\lambda^\sigma+1)^2<9\). The positive interval follows from \(\lambda^\sigma>37/20\), for then \((2\lambda^\sigma+1)^2>85/4\). All these strict conditions are independently checked by rational Sturm sequences.

## 6. Exact census and exceptional quartic

The verifier finds zero quadratic candidates meeting the necessary square-field test. For cubic degree only the multiplicity-one polynomial \(X^3-3X^2-9X+7\) survives the moment test and least-root bounds; it has a prohibited conjugate. For quartics the integer norm filters retain 618,159 and 2,569 coefficient records for multiplicities one and two, respectively; square-root moments retain 3,734 and 185. Exact interval, real-root and irreducibility checks leave 20 records, seventeen at multiplicity one and three at multiplicity two.

For multiplicity two, \(n_0=1\) and the residual eigenvector is \(e\); the graph is regular of degree \(c=-2u\). Each remaining record fails the necessary equality \(2S_0+c^2=9c\) with \(0\le c\le8\).

For multiplicity one, sixteen of seventeen records are excluded by prohibited conjugates. The only exception has polynomial \(X^4+2X^3-6X^2-7X+11\). Set \(y=\lambda^2+\lambda\); then \(y^2-7y+11=0\), and the least eigenvalue corresponds to \(y=(7+\sqrt5)/2\). Write \(E=\mathbb Q(\sqrt5)\), \(h=15+2\sqrt5\), so \(F=E(\sqrt h)\) and \(R=(2/5)(5+\sqrt5)\in E\). The norm of \(h\) is 205 and is not a rational square, hence \(h\) is nonsquare in \(E\). For an element of \(E\) to be square in \(F\), either it or its quotient by \(h\) must be square in \(E\), by expanding \((a+b\sqrt h)^2\). But \(\operatorname{Norm}_{E/\mathbb Q}(R)=16/5\) and \(\operatorname{Norm}_{E/\mathbb Q}(R/h)=16/1025\) are both nonsquares, a contradiction.

All branches of the balanced 18-node class are excluded. The three balanced half-class sizes sum to eighteen, each at most eight; direct enumeration gives exactly the seven partitions in the theorem.

## 7. Reproduction

Save the next two blocks as `verify_balanced18.py` and `verify_balanced18_quartic.cpp` in the same directory, then run `python3 verify_balanced18.py` (requires C++17 compiler). The independent local rerun reproduced the expected output below; this is exact arithmetic, not numerical eigenvalue sampling.


```python
from pathlib import Path
import subprocess
import tempfile
from fractions import Fraction as F
from math import isqrt
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def rem(a,b):
 a=trim(a);b=trim(b)
 while len(a)>=len(b):
  q=F(a[-1],b[-1]);k=len(a)-len(b)
  for j,x in enumerate(b):a[k+j]-=q*x
  a=trim(a)
 return a
def evalp(a,x):
 y=0
 for c in reversed(a):y=y*x+c
 return y
def sign(x):return (x>0)-(x<0)
def variations(seq):
 s=[x for x in seq if x]
 return sum(a!=b for a,b in zip(s,s[1:]))
def sturmseq(a):
 p=trim(a);q=[i*c for i,c in enumerate(p)][1:];out=[p,q]
 while True:
  t=[-x for x in rem(out[-2],out[-1])]
  if not t:break
  out.append(t)
 return out
def sturm_inf(seq,direction):
 return variations(sign(p[-1])*(direction**(len(p)-1)) for p in seq)
def sturm_at(seq,x):
 return variations(sign(evalp(p,x)) for p in seq)
# Exact lower and upper interval of the least eigenvalue, conservative bounds.
L=F(-57,20);U=F(-2)

def sqrt_rat(x):
 x=F(x)
 if x<0:return None
 a,b=isqrt(x.numerator),isqrt(x.denominator)
 return F(a,b) if a*a==x.numerator and b*b==x.denominator else None

def sqratio2(u,v):
 D=u*u-4*v
 if D<=0 or isqrt(D)**2==D:return False
 A=F(4,5)*(-v-1+F((u+1)*u,2));B=-F(2*(u+1),5)
 z=sqrt_rat(A*A-D*B*B)
 if z is None:return False
 for x in (z,-z):
  p=sqrt_rat((A+x)/2);q=sqrt_rat((A-x)/(2*D))
  if p is not None and q is not None and 2*p*q==abs(B):return True
 return False

def powers(f,kmax):
 d=len(f)-1;p=[d]
 for k in range(1,kmax+1):
  z=-sum(f[h]*p[k-h] for h in range(1,min(k,d+1)))
  if k<=d:z-=k*f[k]
  p.append(z)
 return p

def possible_cube(u,v,w):
 p=powers([1,-u,v,-w],4)
 S=5*(p[2]+p[1]-3);P2=25*(p[4]+2*p[3]-p[2]-2*p[1]+3)
 T=(S*S-P2)//2
 A=-u-1-w;B=2+u+v
 N=125*(A*A-A*B-B*B)
 if S<0 or T<0 or N<0 or isqrt(N)**2!=N:return False
 for a in range(-isqrt(3*S),isqrt(3*S)+1):
  if (a*a-S)%2:continue
  b=(a*a-S)//2
  for c in set((isqrt(N),-isqrt(N))):
   if b*b-2*a*c==T:return True
 return False

def interval_irreducible(f,S,U0):
 d=len(f)-1
 if U0<=L or evalp(f,L)==0 or evalp(f,U0)==0:return None
 seq=sturmseq(f)
 if len(seq[-1])!=1:return None
 vi=sturm_inf(seq,-1)
 if vi-sturm_inf(seq,1)!=d or vi!=sturm_at(seq,L) or sturm_at(seq,L)<=sturm_at(seq,U0):return None
 if any(evalp(f,x)==0 for x in range(-isqrt(S),isqrt(S)+1)):return None
 if d==4:
  u=-f[3];v=f[2];w=-f[1];j=f[0]
  # If reducible with no linear factor, two monic integer quadratics.
  # Pair products bounded by S/2; pair sums bounded by sqrt(2S).
  for b in range(-S//2-1,S//2+1):
   if not b or j%b:continue
   d0=j//b
   if 2*abs(d0)>S:continue
   for a in range(-isqrt(2*S),isqrt(2*S)+1):
    c=-u-a
    if a*c+b+d0==v and a*d0+b*c==-w:return None
 return seq

def bad_conjugate(seq):
 # lambda in (-2,-1) or (0,1) => -35<t^sigma<-35/81;
 # lambda>37/20 => t^sigma>35/17.
 return (sturm_at(seq,F(-2))>sturm_at(seq,F(-1))
      or sturm_at(seq,F(0))>sturm_at(seq,F(1))
      or sturm_at(seq,F(37,20))>sturm_inf(seq,1))

for deg in (2,3):
 for r in range(1,8//deg+1):
  n0=9-deg*r;hits=[];Ubound=isqrt(72*n0)//r
  for u in range(-Ubound,Ubound+1):
   U0=min(U,(-r*u-F(81,20))/(n0-F(9,10)))
   if U0<=L:continue
   V=(deg-1)*72//(2*r)
   for v in range(-V,V+1):
    S=u*u-2*v
    if S<=0 or deg*S<u*u or n0*r*S+r*r*u*u>72*n0:continue
    W=isqrt(S**3//27) if deg==3 else 0
    for w in range(-W,W+1):
     if not (sqratio2(u,v) if deg==2 else possible_cube(u,v,w)):continue
     f=[v,-u,1] if deg==2 else [-w,v,-u,1]
     seq=interval_irreducible(f,S,U0)
     if seq is None:continue
     if deg==2:raise AssertionError((r,u,v))
     hits.append((u,v,w));assert r==1 and bad_conjugate(seq)
  print('degree',deg,'r',r,'field/moment survivors',hits)
  assert hits==([(3,-9,-7)] if deg==3 and r==1 else [])

# The exact C++ enumeration covers all bounded quartic coefficients.
source=Path(__file__).with_name('verify_balanced18_quartic.cpp')
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'quartic'
 subprocess.run(['g++','-O3','-std=c++17',str(source),'-o',str(exe)],check=True)
 result=subprocess.run([str(exe)],check=True,stdout=subprocess.PIPE,text=True)
rows=result.stdout.splitlines()
assert len(rows)==3919
hits=[];exception=[]
for row in rows:
 r,u,v,w,j=map(int,row.split());n0=9-4*r;S=u*u-2*v
 U0=min(U,(-r*u-F(81,20))/(n0-F(9,10)))
 f=[j,-w,v,-u,1]
 seq=interval_irreducible(f,S,U0)
 if seq is None:continue
 hits.append((r,u,v,w,j))
 if r==2:
  # residual space dim 1 contains e, so graph regular degree -2u.
  c=-2*u;assert not (0<=c<=8 and 2*S+c*c==9*c)
 elif not bad_conjugate(seq):
  exception.append((u,v,w,j))
assert len(hits)==20 and len([x for x in hits if x[0]==2])==3
assert exception==[(-2,-6,7,11)]
print('quartic interval/moment survivors:',len(hits),'r2 regular failures: 3')
print('quartic r1 conjugate exceptions:',exception)
# Exceptional polynomial: E=Q(sqrt5), h=15+2*sqrt5,
# R=(2/5)(5+sqrt5). If R square in F=E(sqrt h), either R or R/h
# square in E. Their rational norms cannot be squares.
assert sqrt_rat(F(16,5)) is None and sqrt_rat(F(16,1025)) is None
print('Surviving necessary patterns: 0')

```

```cpp
// Exact integer candidate filter for a balanced 18-node magnitude class.
// Emits all quartic coefficient tuples surviving necessary square-root moments.
#include <iostream>
#include <cstdint>
#include <cassert>
using I=std::int64_t;
I isq(I n){
 assert(n>=0); I lo=0,hi=1;
 while(hi<=n/hi) hi*=2;
 while(hi-lo>1){I mid=(lo+hi)/2;if(mid<=n/mid)lo=mid;else hi=mid;}
 return lo;
}
bool square(I n){return n>=0&&isq(n)*isq(n)==n;}
bool square_moments(I u,I v,I w,I j,I N){
 I f[5]={1,-u,v,-w,j},p[7]={4};
 for(int k=1;k<=6;++k){
  for(int h=1;h<k&&h<=4;++h)p[k]-=f[h]*p[k-h];
  if(k<=4)p[k]-=k*f[k];
 }
 // Multiplication by Z²=5(lambda²+lambda−1): elementary symmetric sums.
 I S=5*(p[2]+p[1]-4),P2=25*(p[4]+2*p[3]-p[2]-2*p[1]+4);
 I P3=125*(p[6]+3*p[5]-5*p[3]+3*p[1]-4);
 I T=(S*S-P2)/2,U=(S*S*S-3*S*P2+2*P3)/6,W=625*N;
 if(S<0||T<0||U<0||W<0||!square(W))return false;
 for(I a=-isq(4*S);a<=isq(4*S);++a){
  if((a*a-S)%2)continue;
  I b=(a*a-S)/2;
  for(I d : {isq(W),-isq(W)}){
   I C=b*b+2*d-T;
   if(a){if(C%(2*a))continue;I c=C/(2*a);if(c*c-2*b*d==U)return true;}
   else if(C==0&&square(U+2*b*d))return true;
  }
 }
 return false;
}
int main(){
 I emitted=0;
 for(int r=1;r<=2;++r){
  int d=4,n0=9-4*r; I U=isq(72*n0)/r,V=3*72/(2*r),normcount=0,count=0;
  for(I u=-U;u<=U;++u){
   // Residual Gram trace upper bound must exceed lambda lower bound -57/20.
   if(570*n0-200*r*u<=1323)continue;
   for(I v=-V;v<=V;++v){
    I S=u*u-2*v;
    if(S<=0||d*S<u*u||n0*r*S+r*r*u*u>72*n0)continue;
    I W=isq(16*S*S*S/27),J=S*S/16;
    for(I w=-W;w<=W;++w){
     I B=-(3+2*u+v+w);
     for(I j=-J;j<=J;++j){
      I A=2+u+v+j,N=A*A-A*B-B*B;
      if(!square(N))continue;
      ++normcount;
      if(!square_moments(u,v,w,j,N))continue;
      ++count;++emitted;
      std::cout<<r<<" "<<u<<" "<<v<<" "<<w<<" "<<j<<"\n";
     }
    }
   }
  }
  assert(normcount==(r==1?618159:2569));
  std::cerr<<"quartic r "<<r<<" norm rows "<<normcount<<" moment rows "<<count<<"\n";
 }
 assert(emitted==3919);
}

```

Expected output (stderr norm rows can appear first):

```text
quartic r 1 norm rows 618159 moment rows 3734
quartic r 2 norm rows 2569 moment rows 185
degree 2 r 1 field/moment survivors []
degree 2 r 2 field/moment survivors []
degree 2 r 3 field/moment survivors []
degree 2 r 4 field/moment survivors []
degree 3 r 1 field/moment survivors [(3, -9, -7)]
degree 3 r 2 field/moment survivors []
quartic interval/moment survivors: 20 r2 regular failures: 3
quartic r1 conjugate exceptions: [(-2, -6, 7, 11)]
Surviving necessary patterns: 0

```
