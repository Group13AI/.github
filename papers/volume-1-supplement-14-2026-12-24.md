# Group 13 Mathematical Research Collection — Volume I Supplement XIV

**December 24, 2026 · Group 13 collective research credit · 3 additional working papers.**

Scoped exact working papers, not unrestricted conjecture solutions or external peer review.

## Source manifest

1. [exceptional-even-B-local-trace-obstruction.md](https://github.com/Group13AI/.github/blob/ca7738a1b1975442aefbad17c3e994f38a1d802e/papers/exceptional-even-B-local-trace-obstruction.md) · Git blob `988943340d5d253a6899ed4958ea04aff6503bac`
2. [exceptional-forced-evenness-trace-obstruction.md](https://github.com/Group13AI/.github/blob/7575c28adacfe474a2ab664c6e78e9a2818eebe3/papers/exceptional-forced-evenness-trace-obstruction.md) · Git blob `ce04c85678a39ab45079adcbe9d3fa6ba2b4e731`
3. [tiny-extra4-functional-obstruction.md](https://github.com/Group13AI/.github/blob/9df12081e427d2072092431a30011d798da40cf1/papers/tiny-extra4-functional-obstruction.md) · Git blob `c575ce5509ed2baa8adfc724fa7a8c2b24898f0c`


---

## Source exceptional-even-B-local-trace-obstruction.md

# Exact A-side trace obstruction for even-B selected two-adic lifts
**Group 13 collective research credit · Working paper · December 24, 2026.**

The preceding mod-four study finds scalar and étale branch witnesses modulo p^24 for all ten sign assignments on three selected fixed modulo-p^8 states, with B-side characteristic conditions passing but A-side characters failing. We now prove a complete obstruction within the explicit **even-B modulo p^24** subfamily: imposing only the necessary first trace at every A Hensel cluster makes all ten exact mod-four linear systems inconsistent. Each rejection has an independently checked row-combination certificate. This does not exclude lifts with odd B coefficients at this precision, other selected earlier states, or a full characteristic-zero surface map.

## 1. Necessary trace labels and ramification of K(i)

In prior papers, K=F(Y0), F=Q2(sqrt(2)), Y0^4=c=β^-1 with odd F-valuation 9. The quartic extension K/F is not Galois because i is not in K, as previously proved. Its only quadratic subfield over F is F(sqrt(c)): if there were two different quadratic subfields their composite would have degree four and make K/F biquadratic, hence Galois.

The extension K(i)/K is ramified. Otherwise it would be the unique unramified quadratic K(sqrt(−3)), so 3 would be a square in K. But 3 is not a square in F (3 and 3/2 are nonsquares over Q2), and 3/c has odd F-valuation, hence is not a square in F either. This precludes sqrt(3) in the unique quadratic subfield F(sqrt(c)). Contradiction.

At an A residue cluster phi of degree d, exponent e, multiplication by B has characteristic polynomial

    (T−S^13)^u (T+S^13)^v (T²+S^26)^w,  u+v+2w=de.

The prior residue conjugacy argument gives d|u,v. Since K(i)/K is ramified and stays so after unramified scalar extension, the same argument for the quadratic target branch gives d|w. Thus the necessary first trace is

    tr(B mod F_A) = d(e−2j) S^13,  0≤j≤e,

where j=(v+w)/d. Conversely every such trace label is realized by some admissible multiplicity counts (take w=0). All A clusters in the three selected states have e≥3. Since v_p(8)=24, the values of j modulo 4 already cover the full trace-label alternatives modulo p^24. Introduce one variable j in Z/4 rather than branching manually.

## 2. Exact additive trace variation in the even-polynomial subfamily

For an integral matrix C and positive integer m, the identity

    tr(C^(2m)) = tr(C^m)^2 − 2 e2(C^m)

expresses the even-power trace using the second elementary symmetric polynomial of C^m. Consider a correction C'=C+p^8 Δ. Expand C'^m=C^m+p^8 L+p^16 M modulo p^24, with L linear in Δ. In its trace square, only 2p^8 tr(C^m)tr(L) and p^16 tr(L)^2 survive modulo p^24. The change in 2e2 is 2p^8 times the linear differential at C^m; all later terms vanish. Thus the entire even-power trace change is additive-linear over the underlying Z/4 coefficient representatives, since the squared term only uses reduction modulo p^8, characteristic two. Moreover a further correction of order p^16 in C changes the even-power trace only at order p^24.

Let the base B be even and impose its later correction V even modulo p^16, so B'=B+p^8 V is even modulo p^24. The multiplier correction contributes p^8 tr(V(C)) linearly. Its cross with the companion correction vanishes modulo p^24 because V uses only even powers and their derivative gains another p^8. Therefore tr(B' mod F') varies additively in U,V for each A Hensel factor F'.

For the Hensel factor companion, fix its base representative F at precision p^24 and complementary G. The first eight digits of its factor correction under A'=A+p^8 U are Z=U G^(-1) mod F,p^8. Their linear expression follows from coprime residue factors. The approximate factor F+p^8 Z differs from the true factor by order p^16; the even trace identity just proved makes the difference invisible modulo p^24. Hence direct basis-wise evaluation at the approximated factors gives exact additive trace derivative columns.

For each cluster append the equation tr(B' mod F')=de S^13−2d S^13 j modulo p^24. Divide by p^8 to express it as eight mod-four rows. These linear equations, the even-B coefficient restrictions, and the full scalar/étale mod-four system exhaust every later choice in this even-B subfamily of a fixed earlier state.

## 3. Exact obstruction results

All ten binary étale signs on states 4,7,8 are now inconsistent.

| State | Sign assignments rejected | Unit / even pivots |
|---:|---:|:---|
| 4 | 2 | 346 / 360 |
| 7 | 4 | 363 / 519 |
| 8 | 4 | 377 / 297 |

The mod-four solver tracks all row operations with their original row combinations. A contradiction consists of either an even-coefficient equation with odd right side or a zero-coefficient equation with nonzero right side. Each is independently checked by reconstructing its linear combination of original exact equations. This is a complete bounded obstruction on the even-B modulo-p^24 coefficient subfamily for the three selected modulo-p^8 states, independent of intermediate free digits. Odd later B coefficients are not constrained by this theorem.

## 4. Standalone integer replay

The code below includes the exact selected earlier states, unit-pivot gcd checks, scalar and étale equations, even-B constraints and A-local first-trace columns from the exact additive variation. The ten independent contradiction certificates are verified directly. Source SHA256: 778ac384f4ff5f9f23865637946b10b0ed9fe720dd081318ee4700ac27ec8dbd.

```python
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


pi9hits=[[42636559, 67371012, 0, 16842753, 0, 1024, 33, 78], [41047808, 67376469, 0, 2289, 10608, 0, 32, 88], [44572359, 67388484, 0, 21845, 3756, 0, 31, 82], [41216896, 67391749, 0, 5936, 56, 0, 28, 96], [42106880, 67441729, 0, 69633, 40, 16704, 34, 80], [33562624, 68228161, 0, 476019, 2, 1109, 30, 88], [45481984, 68243521, 0, 4864, 864, 0, 26, 92], [41953960, 71583057, 0, 273, 0, 16, 28, 94], [44212896, 71647253, 0, 65553, 650, 16644, 36, 76], [44930107, 71652432, 0, 15968, 41, 1, 27, 92], [45857721, 72421376, 0, 438272, 0, 321, 37, 74], [37788633, 72421376, 0, 4096, 323, 1089, 31, 80], [34340340, 72433669, 0, 90486, 0, 1105, 35, 76], [49615502, 72615185, 0, 629001, 183, 261, 31, 78], [49290065, 72679424, 0, 1572864, 0, 21589, 31, 86], [39763968, 83952721, 0, 21031, 704, 64, 34, 82], [33694242, 83956033, 0, 908765, 0, 4096, 31, 86], [33554946, 83968069, 0, 153383, 8704, 20, 45, 66], [39266048, 84218901, 0, 7072, 112, 0, 29, 94], [42639488, 85016849, 0, 299081, 0, 1, 30, 90], [49545216, 85217601, 0, 7680, 2880, 0, 27, 90], [34080778, 85218389, 0, 6827, 2, 0, 31, 86], [35782690, 85262357, 0, 7043, 0, 0, 27, 102], [44049024, 85279809, 0, 6317670, 162, 262229, 33, 74], [34380693, 88102144, 0, 3840, 516, 5, 32, 84], [34112160, 88145921, 0, 7400, 2594, 0, 27, 90], [38624768, 88167489, 0, 3343155, 0, 70736, 33, 82], [43372392, 88347969, 0, 4472900, 0, 86289, 32, 82], [34841980, 88358981, 0, 6891, 2794, 0, 30, 90], [36880384, 89215041, 0, 2032111, 12, 4436, 30, 82], [48704663, 89395280, 0, 9344, 0, 1, 28, 98], [48418016, 89407809, 0, 5412, 197, 0, 27, 94], [48693248, 89456977, 0, 74530, 38656, 65, 38, 78], [38036038, 89477377, 0, 107171, 0, 0, 29, 94], [38338560, 89478481, 0, 7168, 55552, 0, 31, 86]]


K=8;h=9;steps=[power(pi,i) for i in range(18)]
def dividep(a,k,h):
 r=zero
 for j in range(h):
  if bit(a,k+j):a=sub(a,steps[k+j]);r=add(r,steps[j])
 return r
def inv(a):
 assert valuation(a)==0
 z=one
 for _ in range(4):z=mul(z,sub(add(one,one),mul(a,z)))
 assert valuation(sub(mul(a,z),one))>=h
 return z
def gcd2(a,b):
 while b:a,b=b,rem2(a,b)
 return a
def rrem(P,D):
 n=len(D)-1
 return prem(P,D)[1] if len(P)>=len(D) else P+[zero]*(n-len(P))
def solveR(rows,rhs):
 M=[r[:]+[b] for r,b in zip(rows,rhs)];n=len(rows[0]);m=len(M);pivs=[];i=0
 W=[[one if a==b else zero for b in range(m)] for a in range(m)]
 def cert(j):
  a=[zero]*(n+1)
  for w,row,r in zip(W[j],rows,rhs):
   if valuation(w)<h:
    a=[add(x,mul(w,y)) for x,y in zip(a,row+[r])]
  assert all(valuation(sub(x,y))>=h for x,y in zip(a,M[j]))
  assert valuation(a[-1])<min(h,min(map(valuation,a[:-1])))
 for _ in range(min(n,m)):
  used={v[1] for v in pivs}
  cand=[(valuation(M[a][b]),a,b) for a in range(i,m) for b in range(n) if b not in used and valuation(M[a][b])<h]
  if not cand:break
  v,a,b=min(cand);M[i],M[a]=M[a],M[i];W[i],W[a]=W[a],W[i]
  p=M[i][b];ip=inv(dividep(p,v,h-v))
  if valuation(M[i][-1])<v:cert(i);return None,i
  for j in range(i+1,m):
   if valuation(M[j][b])>=h:continue
   t=mul(dividep(M[j][b],v,h-v),ip)
   M[j]=[sub(u,mul(t,w)) if valuation(w)<h else u for u,w in zip(M[j],M[i])]
   W[j]=[sub(u,mul(t,w)) if valuation(w)<h else u for u,w in zip(W[j],W[i])]
   assert valuation(M[j][b])>=h
  pivs.append((v,b));i+=1
 for j in range(i,m):
  if valuation(M[j][-1])<h:cert(j);return None,i
 z=[zero]*n
 for j in reversed(range(i)):
  v,b=pivs[j];a=M[j][-1]
  for k,x in enumerate(z):
   if valuation(x)<h:a=sub(a,mul(M[j][k],x))
  assert valuation(a)>=v
  z[b]=mul(dividep(a,v,h-v),inv(dividep(M[j][b],v,h-v)))
 for row,r in zip(rows,rhs):
  a=r
  for c,x in zip(row,z):
   if valuation(c)<h and valuation(x)<h:a=sub(a,mul(c,x))
  assert valuation(a)>=h
 return z,i
def side(D,Q,R,u0):
 n=len(D)-1;D0=poly_bits(D);Q0=poly_bits(Q);r=[dividep(a,K,h) for a in R];r0=poly_bits(r)
 w0,rr=div2(r0^mul2(u0,Q0),D0);assert rr==0
 G=gcd2(D0,Q0);f,rr=div2(D0,G);assert rr==0;t,rr=div2(Q0,G);assert rr==0
 g=deg(G);cross=mul2(u0,t)^mul2(w0,f);ft=mul2(f,t);const=mul2(u0,w0)
 def pp8(b):return [steps[8] if b>>i&1 else zero for i in range(max(1,b.bit_length()))]
 c=rrem(pp8(const),D);rhs=[sub(a,b) for a,b in zip(r,c)]+[steps[8] if u0>>i&1 else zero for i in range(n)]
 cols=[]
 for i in range(n):cols.append(rrem([zero]*i+Q,D)+[steps[8] if j==i else zero for j in range(n)])
 for i in range(g):
  cols.append(rrem(pp8((cross<<i)^(ft<<(2*i))),D)+[steps[8] if (f<<i)>>j&1 else zero for j in range(n)])
 return cols,rhs,g
def masks(A,k):
 A=A[:];out=[]
 for i in range(k):
  b=sum(bit(v,i)<<j for j,v in enumerate(A));out.append(b);p=steps[i]
  A=[sub(v,p) if b>>j&1 else v for j,v in enumerate(A)]
 return out
steps=[power(pi,i) for i in range(25)]
def trim(P):
 while P and valuation(P[-1])>=8:P=P[:-1]
 return P
def euclid(P,Q):
 P=trim(P);Q=trim(Q)
 while Q:
  assert valuation(Q[-1])==0
  z=inv(Q[-1]);Q=[mul(v,z) for v in Q[:-1]]+[one]
  R=prem(P,Q)[1] if len(P)>=len(Q) else P
  P,Q=Q,trim(R)
 return P
def psub(A,B):
 return [sub(A[i] if i<len(A) else zero,B[i] if i<len(B) else zero) for i in range(max(len(A),len(B)))]
def padd(A,B):
 return [add(A[i] if i<len(A) else zero,B[i] if i<len(B) else zero) for i in range(max(len(A),len(B)))]
def pscale(A,c):return [mul(v,c) for v in A]
def base_side(D,Q,R,Ustar):
 n=len(D)-1;r=[dividep(a,8,16) for a in R]
 Wstar,rr=prem(psub(r,pmul(Ustar,Q)),D)
 assert min(map(valuation,rr))>=8
 G=euclid(Q,D);f,rr=prem(D,G);assert min(map(valuation,rr),default=99)>=8
 t,rr=prem(Q,G);assert min(map(valuation,rr),default=99)>=8
 g=len(G)-1
 cross=padd(pmul(Ustar,t),pmul(Wstar,f));ft=pmul(f,t);const=pmul(Ustar,Wstar)
 rhs=psub(r,rrem(pscale(const,steps[8]),D))+pscale(Ustar,steps[8])
 # expansion in the Z/4 basis 1,p,...,p^7
 cols=[]
 for i in range(n):
  q=rrem([zero]*i+Q,D)
  for j in range(8):
   v=steps[j];cols.append(pscale(q,v)+[mul(steps[8],v) if k==i else zero for k in range(n)])
 for i in range(g):
  for j in range(8):
   v=steps[j]
   a=pscale([zero]*i+cross,v);b=pscale([zero]*(2*i)+ft,mul(v,v))
   q=rrem(pscale(padd(a,b),steps[8]),D)
   f1=pscale([zero]*i+f,mul(steps[8],v))
   cols.append(q+[neg(f1[k]) if k<len(f1) else zero for k in range(n)])
 return cols,rhs,g
def add4(a,b):
 l,h=a;L,H=b
 return l^L,h^H^(l&L)
def neg4(a):return a[0],a[1]^a[0]
def mul4(a,c):
 return (0,0) if c==0 else a if c==1 else (0,a[0]) if c==2 else neg4(a)
def solve4(rows,rhs,n):
 m=len(rows);M=[];W=[]
 for i,(r,b) in enumerate(zip(rows,rhs)):
  M.append((sum((v&1)<<j for j,v in enumerate(r+[b])),sum((v>>1&1)<<j for j,v in enumerate(r+[b]))));W.append((1<<i,0))
 orig=M[:];piv=[];i=0
 def cert(k):
  z=(0,0)
  for j,a in enumerate(orig):
   c=((W[k][0]>>j)&1)+2*((W[k][1]>>j)&1)
   z=add4(z,mul4(a,c))
  assert z==M[k]
  mask=(1<<n)-1
  assert ((z[0]&mask)==0 and (z[0]>>n&1)) or ((z[0]&mask)==0 and (z[1]&mask)==0 and z[1]>>n&1)
 for j in range(n):
  p=next((k for k in range(i,m) if M[k][0]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i];W[i],W[p]=W[p],W[i]
  if M[i][1]>>j&1:M[i]=neg4(M[i]);W[i]=neg4(W[i])
  for k in range(m):
   if k==i:continue
   c=(M[k][0]>>j&1)+2*(M[k][1]>>j&1)
   if c:M[k]=add4(M[k],neg4(mul4(M[i],c)));W[k]=add4(W[k],neg4(mul4(W[i],c)))
  piv.append(j);i+=1
 for k in range(i,m):
  if M[k][0]>>n&1:cert(k);return None,(i,0)
 r=i;piv2=[]
 for j in range(n):
  if j in piv:continue
  p=next((k for k in range(r,m) if M[k][1]>>j&1),None)
  if p is None:continue
  M[r],M[p]=M[p],M[r];W[r],W[p]=W[p],W[r]
  for k in range(i,m):
   if k!=r and M[k][1]>>j&1:M[k]=add4(M[k],M[r]);W[k]=add4(W[k],W[r])
  piv2.append(j);r+=1
 for k in range(r,m):
  if M[k][1]>>n&1:cert(k);return None,(i,r-i)
 z=[0]*n
 for k,j in enumerate(piv2):z[j]=M[i+k][1]>>n&1
 for k,j in enumerate(piv):
  v=(M[k][0]>>n&1)+2*(M[k][1]>>n&1)
  for l,x in enumerate(z):v-=x*((M[k][0]>>l&1)+2*(M[k][1]>>l&1))
  z[j]=v%4
 assert all(sum(x*y for x,y in zip(row,z))%4==b for row,b in zip(rows,rhs))
 return z,(i,r-i)

def hensel(D,F0,kmax=16):
 D0=poly_bits(D);G0,r=div2(D0,F0);assert not r
 d=deg(F0);e=deg(G0)
 cols=[G0<<i for i in range(d)]+[F0<<i for i in range(e)]
 rows=[sum(((v>>i)&1)<<j for j,v in enumerate(cols)) for i in range(d+e)]
 def solver(rhs):
  n=d+e;M=[r|(s<<n) for r,s in zip(rows,rhs)]
  for j in range(n):
   p=next(k for k in range(j,n) if M[k]>>j&1);M[j],M[p]=M[p],M[j]
   for k in range(n):
    if k!=j and M[k]>>j&1:M[k]^=M[j]
  return sum((r>>n)<<j for j,r in enumerate(M))
 F=bits(F0,d);G=bits(G0,e)
 for k in range(1,kmax):
  err=[sub(a,b) for a,b in zip(D,pmul(F,G))]
  z=solver([bit(v,k) for v in err[:-1]]);p=power(pi,k)
  F=[add(a,p) if i<d and z>>i&1 else a for i,a in enumerate(F)]
  G=[add(a,p) if i<e and z>>(d+i)&1 else a for i,a in enumerate(G)]
 assert min(valuation(sub(a,b)) for a,b in zip(D,pmul(F,G)))>=kmax
 return F
def ppow2(x,e):
 r=1
 for _ in range(e):r=mul2(r,x)
 return r
factor_data={42106880:[(3,10),(2,15)],67441729:[(25,4),(41,2)],41953960:[(2,3),(3,10),(11,4)],71583057:[(7,4),(13,2),(117,2)],44212896:[(2,5),(7,10)],71647253:[(3,2),(25,2),(19,4)],37788633:[(3,13),(7,1),(41,2)],72421376:[(2,12),(13,2),(25,2)],43372392:[(3,1),(2,3),(247,3)],88347969:[(13,2),(59,4)]}
def factors(b):
 z=1
 for f,e in factor_data[b]:
  d=deg(f)
  assert all(rem2(f,q) for k in range(1,d//2+1) for q in range(1<<k,1<<(k+1)))
  z=mul2(z,ppow2(f,e))
 assert z==b and len({f for f,e in factor_data[b]})==len(factor_data[b])
 return [(f,e,deg(f)) for f,e in factor_data[b]]

import itertools
def invmod(a,b):
 x,y=0,1;modulus=b
 while a:
  q,r=div2(b,a);b,a=a,r;x,y=y,x^mul2(q,y)
 assert b==1
 return rem2(x,modulus)
def invpoly(Q,F):
 z=bits(invmod(poly_bits(Q),poly_bits(F)),len(F)-2)
 for _ in range(3):
  q=rrem(pmul(Q,z),F);q=psub([add(one,one)],q);z=rrem(pmul(z,q),F)
 assert min(map(valuation,psub(rrem(pmul(Q,z),F),[one])))>=8
 return z
def branch_cols(A,B,F0,sign,ca,cb):
 F=hensel(B,F0,8);G,rb=prem(B,F)
 N=pmul(A,A);N[0]=sub(N[0],power(S,25) if sign==1 else neg(power(S,25)))
 Q,r=prem(N,F)
 assert min(map(valuation,rb))>=8
 if min(map(valuation,r))<8:return None
 rr=[dividep(v,8,16) for v in r];n=len(F)-1
 uf=rrem(pmul(rr,invpoly(Q,F)),F)
 Ft=padd(F,pscale(uf,steps[8]));assert Ft[-1]==one
 cols=[];ca0=len(ca);cb0=len(cb)
 for j in range(ca0+cb0):
  if j<25*8:
   k,l=divmod(j,8);v=steps[l]
   p=pscale([zero]*k+A,neg(mul(add(one,one),v)))
   q=[zero]*(2*k)+[neg(mul(steps[8],mul(v,v)))]
   cols.append(rrem(padd(p,q),Ft)+[zero]*n)
  elif ca0<=j<ca0+26*8:
   k,l=divmod(j-ca0,8);v=steps[l]
   cols.append([zero]*n+rrem([zero]*k+[neg(v)],Ft))
  else:cols.append([zero]*(2*n))
 for j in range(n):
  for l in range(8):
   v=steps[l];cols.append(pscale(rrem([zero]*j+Q,Ft),v)+pscale(rrem([zero]*j+G,Ft),v))
 rhs=rrem(rr,Ft)+rrem([dividep(v,8,16) for v in rb],Ft)
 return cols,rhs,n*8
def all_local(A,B,k):
 Rs={0};UVWs={(0,0,0)};bad=[]
 ssB=power(S,25);ssA=power(S,13)
 for f,e,d in factors(poly_bits(B)):
  D=hensel(B,ppow2(f,e),k);c=characteristic(A,D);n=e*d;labels=[]
  for r in range(0,n//2+1,d):
   C=[one]
   for j in range(n//2):C=pmul(C,[neg(ssB) if j<r else ssB,zero,one])
   if dist(c,C)>=k:labels.append(r)
  if not labels:bad.append(('B',d,e))
  Rs={a+b for a in Rs for b in labels}
 for f,e,d in factors(poly_bits(A)):
  D=hensel(A,ppow2(f,e),k);c=characteristic(B,D);n=e*d;labels=[]
  for w in range(n//2+1):
   for u in range(0,n-2*w+1,d):
    v=n-2*w-u
    if v%d:continue
    C=[one]
    for j in range(u):C=pmul(C,[neg(ssA),one])
    for j in range(v):C=pmul(C,[ssA,one])
    for j in range(w):C=pmul(C,[mul(ssA,ssA),zero,one])
    if dist(c,C)>=k:labels.append((u,v,w))
  if not labels:bad.append(('A',d,e))
  UVWs={(a+u,b+v,c+w) for a,b,c in UVWs for u,v,w in labels}
 return any(v%2==r%2 for u,v,w in UVWs for r in Rs),bad

def trpoly(P,D):
 n=len(D)-1
 ps=[tuple(n if i==0 else 0 for i in range(8))]
 for k in range(1,len(P)):
  r=tuple((-k*v)%MOD for v in D[n-k]) if k<=n else zero
  for j in range(1,min(k,n+1)):r=sub(r,mul(D[n-j],ps[k-j]))
  ps.append(r)
 tr=zero
 for v,w in zip(P,ps):tr=add(tr,mul(v,w))
 return tr
def trace_constraints(A,B,ca,cb):
 old=len(ca)+len(cb);clusters=factors(poly_bits(A))
 assert all(e>=3 for f,e,d in clusters)
 assert all(valuation(B[j])>=24 for j in range(1,27,2))
 extra=[];rhs=[];m=len(clusters)
 for k,(f,e,d) in enumerate(clusters):
  F=hensel(A,ppow2(f,e),24);G,rr=prem(A,F);assert min(map(valuation,rr))>=24
  invG=invpoly(G,F);tr=trpoly(B,F)
  target=tuple((d*e*v)%MOD for v in power(S,13));rt=dividep(sub(target,tr),8,16)
  jcol=dividep(tuple((2*d*v)%MOD for v in power(S,13)),8,16)
  cols=[]
  for i in range(old):
   if i<25*8:
    j,l=divmod(i,8);Z=pscale(rrem([zero]*j+invG,F),steps[l])
    FF=padd(F,pscale(Z,steps[8]));assert FF[-1]==one
    x=dividep(sub(trpoly(B,FF),tr),8,16)
   elif len(ca)<=i<len(ca)+26*8:
    j,l=divmod(i-len(ca),8)
    x=trpoly([zero]*j+[steps[l]],F) if j%2==0 else zero
   else:x=zero
   cols.append(x)
  cols += [jcol if j==k else zero for j in range(m)]
  for l in range(8):extra.append([v[l]%4 for v in cols]);rhs.append(rt[l]%4)
 return extra,rhs,m
u0={4:(166440,22298624,4416),7:(32930,1118224,0),8:(526978,1327184,17744)}
rejected=[]
for i,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 if i not in u0:continue
 A=digits([(0,A0),(4,A4)],25);B=digits([(0,B0),(4,B4)],26)
 UU,VV,V4=u0[i];U=digits([(0,UU)],24);V=digits([(0,VV),(4,V4)],25)
 bs=p4(B);bs[0]=sub(bs[0],C1);QA,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);QB,eb=prem(ass,B)
 ca,ra,ga=base_side(A,QA,ea,U);cb,rb,gb=base_side(B,QB,eb,V)
 cols=[]
 for j,c in enumerate(ca):cols.append(c+[zero]*52+[steps[j%8] if j//8==24 else zero])
 for j,c in enumerate(cb):cols.append([zero]*50+c+[neg(steps[j%8]) if j//8==25 else zero])
 rr=ra+rb+[neg(dividep(sub(A[24],B[25]),8,16))]

 da=sum(1<<(j-1) for j in range(1,26,2) if A0>>j&1)
 fs=[ppow2(f,e) for f,e,d in factors(B0) if e==2 and rem2(da,f)!=0]
 traceR,traceT,traceVars=trace_constraints(A,B,ca,cb)
 print('STATE',i,'clusters',fs,'trace constraints',len(traceR),flush=True)
 for signs in itertools.product([1,-1],repeat=len(fs)):
  R=[list(r) for r in zip(*cols)];T=rr[:];newvars=0;good=True
  for F0,sg in zip(fs,signs):
   v=branch_cols(A,B,F0,sg,ca,cb)
   if v is None:good=False;break
   cc,rr0,n=v
   R=[r+[zero]*n for r in R]
   for r in zip(*cc):R.append(list(r[:len(cols)])+[zero]*newvars+list(r[len(cols):]))
   T+=rr0;newvars+=n
  if not good:print(signs,'BASE IMPOSSIBLE',flush=True);continue
  rows=[[c[j]%4 for c in r] for r in R for j in range(8)]
  rhs=[a[j]%4 for a in T for j in range(8)]
  rows=[r+[0]*traceVars for r in rows]
  for r in traceR:rows.append(r[:len(cols)]+[0]*newvars+r[len(cols):])
  rhs+=traceT
  for j in range(1,26,2):
   for k in range(8):
    row=[0]*len(rows[0]);row[len(ca)+8*j+k]=1;rows.append(row);rhs.append(0)
  z,rank=solve4(rows,rhs,len(rows[0]))
  assert z is None
  rejected.append((i,signs))
  print(signs,'INFEASIBLE CERTIFIED',rank,flush=True);continue
  AA=A[:];BB=B[:]
  for j in range(25):
   Uj=tuple(z[8*j+k] for k in range(8));AA[j]=add(AA[j],mul(steps[8],Uj))
  for j in range(26):
   Vj=tuple(z[len(ca)+8*j+k] for k in range(8));BB[j]=add(BB[j],mul(steps[8],Vj))
  bs=p4(BB);bs[0]=sub(bs[0],C1);_,ea=prem(bs,AA)
  ass=p4(AA);ass[0]=sub(ass[0],C2);_,eb=prem(ass,BB)
  assert min(map(valuation,ea+eb+[sub(AA[24],BB[25])]))>=24
  for F0,sg in zip(fs,signs):
   F=hensel(BB,F0,24);P=pmul(AA,AA);P[0]=sub(P[0],power(S,25) if sg==1 else neg(power(S,25)))
   assert min(map(valuation,prem(P,F)[1]))>=24
  assert all(valuation(BB[j])>=24 for j in range(1,27,2))
  for f,e,d in factors(A0):
   F=hensel(AA,ppow2(f,e),24);tr=trpoly(BB,F)
   assert any(valuation(sub(tr,tuple((d*(e-2*j)*v)%MOD for v in power(S,13))))>=24 for j in range(e+1))
  print(signs,'FEASIBLE',rank,'FULL LOCAL',all_local(AA,BB,24),'A masks',masks(AA,24),'B masks',masks(BB,24),flush=True)

assert len(rejected)==10
assert {i:sum(j==i for j,_ in rejected) for i in [4,7,8]}=={4:2,7:4,8:4}
print('PASS all ten even-B trace-augmented exact contradiction certificates')

```

Evidence gate: determine whether odd later B coefficients are forced by actual characteristic compatibility, or can be eliminated by additional structural constraints. No unrestricted claim.

```
Can odd B coefficients be treated by a controlled quadratic correction system or a further ramification constraint, to decide the remaining non-even lifts of the three selected modulo-p^8 states?
```


---

## Source exceptional-forced-evenness-trace-obstruction.md

# Forced low-digit evenness and complete selected-state A-trace obstruction
**Group 13 collective research credit · Working paper · December 24, 2026.**

The preceding paper proves an exact obstruction in the even-B modulo-p^24 subfamily of the three selected fixed modulo-p^8 states 4,7,8. We remove that subfamily restriction. First, exact mod-four linear implication certificates show that every scalar and étale branch lift of those fixed states already forces all odd B coefficients to vanish modulo p^16. This is strong enough to extend the additive A-local trace formula to arbitrary remaining high odd digits. After including those contributions, all ten full sign-assignment systems are inconsistent. This is a complete modulo-p^24 obstruction for these fixed selected earlier states under necessary local divisibility and trace conditions. Together with the earlier scalar exclusions, all 35 selected modulo-p^8 states are excluded through p^24. We do not exclude other modulo-p^8 states or all earlier digit parameters.

## 1. Exact parity implication certificates

Use the complete additive Z/4 scalar and étale branch systems from the preceding mod-four paper (k=8, h=16). With a base B polynomial even and correction B'=B+p^8 V, write V coefficient representatives in the additive basis 1,p,...,p^7 over Z/4. Odd-index V has 13×8=104 basis coordinates. The claim is that every one of their parities is necessarily zero.

The exact mod-four solver first eliminates unit pivots, then reduces the remaining even equations. For each original coordinate j, the parity equation associated with a unit pivot is twice its pivot row; an even pivot row is already a parity equation. Clear even pivot variables in each doubled unit pivot row. For each odd-index V coordinate, the resulting equation isolates exactly 2 x_j=0 modulo 4, with zero right side.

Every row operation is tracked in the original mod-four equations. The verifier independently reconstructs the linear combination certifying each 2 x_j=0 and checks its coefficient vector and right side. This proves the implication for **all** solutions, not just a particular solution or numerical rank. All 104 certificates pass in each of ten systems, giving 1040 independently checked parity implications. Since reduction of an additive coefficient modulo p^8 is its eight parities, the implication is exactly V_odd=0 mod p^8 and hence B'_odd=0 mod p^16.

## 2. Removing the even-B restriction from the trace theorem

The A-cluster first-trace parameterization and the ramification of K(i) are established in the preceding even-B trace paper. We retain the same exact target tr(B' mod F')=d(e−2j)S^13, j arbitrary Z/4 (all relevant exponents e≥3).

The even-power part of B changes additively through p^24 by the trace-square identity from that paper. The previous trace proof assumed V odd coefficients vanish modulo p^16. We now have the weaker but sufficient implication V_odd divisible by p^8. Its contribution to B' is p^8 V_odd, of order at least p^16. Evaluating this part on the perturbed factor companion rather than the base companion changes it only at order p^(16+8)=p^24. Consequently for all solutions of the scalar/étale system, the additional odd multiplier trace equals its exact evaluation at the base companion through p^24. This is linear in the odd high digits. Include the trace evaluation of every multiplier coefficient, even and odd, rather than imposing an even-polynomial restriction.

The Hensel factor companion perturbation remains controlled by the first eight digits of U. As before, the base even multiplier and the even part of the correction have an additive trace variation, and any second-order companion effect vanishes at p^24 due to the factor 2 in the trace-square identity. Thus the modified equations are exact necessary additive Z/4-linear A-local trace constraints for every scalar/étale lift of the fixed earlier state.

## 3. Complete bounded obstruction

There are two sign branches on state 4, four on state 7, four on state 8. All their complete mod-four systems, augmented by these necessary trace equations but **no even-B restrictions**, are inconsistent:

| State | Sign assignments rejected | Unit / even pivots |
|---:|---:|:---|
| 4 | 2 | 346 / 344 |
| 7 | 4 | 363 / 503 |
| 8 | 4 | 377 / 281 |

Each contradiction row is independently checked by its original row combination (even coefficients with odd right side, or zero coefficients with nonzero right side). In every case, the preceding scalar/étale base solve succeeds and all 104 parity implication certificates are checked before the augmented solve. Thus every subsequent digit choice for each fixed earlier state and sign branch is covered.

The 29 other selected modulo-p^8 states had already been excluded by scalar constraints through p^16; three further selected states (0,11,27) were excluded by scalar constraints through p^17. The remaining three (4,7,8) are now excluded under necessary local divisibility and trace constraints through p^24. This closes the selected fixed-state family but does not eliminate alternate choices of p^4 correction parameters or arbitrary intermediate digits modulo p^8. No unrestricted local or characteristic-zero impossibility claim is made.

## 4. Standalone exact replay

The code below includes the selected earlier states, complete scalar and étale systems, independent mod-four parity implication certificates for all 104 odd coefficient basis coordinates in each base system, the full A-local trace constraints, and the independent contradiction-row checks. Source SHA256: d876e7d8478004c91d37ee30afe6064da71f63374063a490067d542cf889a4ff.

```python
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


pi9hits=[[42636559, 67371012, 0, 16842753, 0, 1024, 33, 78], [41047808, 67376469, 0, 2289, 10608, 0, 32, 88], [44572359, 67388484, 0, 21845, 3756, 0, 31, 82], [41216896, 67391749, 0, 5936, 56, 0, 28, 96], [42106880, 67441729, 0, 69633, 40, 16704, 34, 80], [33562624, 68228161, 0, 476019, 2, 1109, 30, 88], [45481984, 68243521, 0, 4864, 864, 0, 26, 92], [41953960, 71583057, 0, 273, 0, 16, 28, 94], [44212896, 71647253, 0, 65553, 650, 16644, 36, 76], [44930107, 71652432, 0, 15968, 41, 1, 27, 92], [45857721, 72421376, 0, 438272, 0, 321, 37, 74], [37788633, 72421376, 0, 4096, 323, 1089, 31, 80], [34340340, 72433669, 0, 90486, 0, 1105, 35, 76], [49615502, 72615185, 0, 629001, 183, 261, 31, 78], [49290065, 72679424, 0, 1572864, 0, 21589, 31, 86], [39763968, 83952721, 0, 21031, 704, 64, 34, 82], [33694242, 83956033, 0, 908765, 0, 4096, 31, 86], [33554946, 83968069, 0, 153383, 8704, 20, 45, 66], [39266048, 84218901, 0, 7072, 112, 0, 29, 94], [42639488, 85016849, 0, 299081, 0, 1, 30, 90], [49545216, 85217601, 0, 7680, 2880, 0, 27, 90], [34080778, 85218389, 0, 6827, 2, 0, 31, 86], [35782690, 85262357, 0, 7043, 0, 0, 27, 102], [44049024, 85279809, 0, 6317670, 162, 262229, 33, 74], [34380693, 88102144, 0, 3840, 516, 5, 32, 84], [34112160, 88145921, 0, 7400, 2594, 0, 27, 90], [38624768, 88167489, 0, 3343155, 0, 70736, 33, 82], [43372392, 88347969, 0, 4472900, 0, 86289, 32, 82], [34841980, 88358981, 0, 6891, 2794, 0, 30, 90], [36880384, 89215041, 0, 2032111, 12, 4436, 30, 82], [48704663, 89395280, 0, 9344, 0, 1, 28, 98], [48418016, 89407809, 0, 5412, 197, 0, 27, 94], [48693248, 89456977, 0, 74530, 38656, 65, 38, 78], [38036038, 89477377, 0, 107171, 0, 0, 29, 94], [38338560, 89478481, 0, 7168, 55552, 0, 31, 86]]


K=8;h=9;steps=[power(pi,i) for i in range(18)]
def dividep(a,k,h):
 r=zero
 for j in range(h):
  if bit(a,k+j):a=sub(a,steps[k+j]);r=add(r,steps[j])
 return r
def inv(a):
 assert valuation(a)==0
 z=one
 for _ in range(4):z=mul(z,sub(add(one,one),mul(a,z)))
 assert valuation(sub(mul(a,z),one))>=h
 return z
def gcd2(a,b):
 while b:a,b=b,rem2(a,b)
 return a
def rrem(P,D):
 n=len(D)-1
 return prem(P,D)[1] if len(P)>=len(D) else P+[zero]*(n-len(P))
def solveR(rows,rhs):
 M=[r[:]+[b] for r,b in zip(rows,rhs)];n=len(rows[0]);m=len(M);pivs=[];i=0
 W=[[one if a==b else zero for b in range(m)] for a in range(m)]
 def cert(j):
  a=[zero]*(n+1)
  for w,row,r in zip(W[j],rows,rhs):
   if valuation(w)<h:
    a=[add(x,mul(w,y)) for x,y in zip(a,row+[r])]
  assert all(valuation(sub(x,y))>=h for x,y in zip(a,M[j]))
  assert valuation(a[-1])<min(h,min(map(valuation,a[:-1])))
 for _ in range(min(n,m)):
  used={v[1] for v in pivs}
  cand=[(valuation(M[a][b]),a,b) for a in range(i,m) for b in range(n) if b not in used and valuation(M[a][b])<h]
  if not cand:break
  v,a,b=min(cand);M[i],M[a]=M[a],M[i];W[i],W[a]=W[a],W[i]
  p=M[i][b];ip=inv(dividep(p,v,h-v))
  if valuation(M[i][-1])<v:cert(i);return None,i
  for j in range(i+1,m):
   if valuation(M[j][b])>=h:continue
   t=mul(dividep(M[j][b],v,h-v),ip)
   M[j]=[sub(u,mul(t,w)) if valuation(w)<h else u for u,w in zip(M[j],M[i])]
   W[j]=[sub(u,mul(t,w)) if valuation(w)<h else u for u,w in zip(W[j],W[i])]
   assert valuation(M[j][b])>=h
  pivs.append((v,b));i+=1
 for j in range(i,m):
  if valuation(M[j][-1])<h:cert(j);return None,i
 z=[zero]*n
 for j in reversed(range(i)):
  v,b=pivs[j];a=M[j][-1]
  for k,x in enumerate(z):
   if valuation(x)<h:a=sub(a,mul(M[j][k],x))
  assert valuation(a)>=v
  z[b]=mul(dividep(a,v,h-v),inv(dividep(M[j][b],v,h-v)))
 for row,r in zip(rows,rhs):
  a=r
  for c,x in zip(row,z):
   if valuation(c)<h and valuation(x)<h:a=sub(a,mul(c,x))
  assert valuation(a)>=h
 return z,i
def side(D,Q,R,u0):
 n=len(D)-1;D0=poly_bits(D);Q0=poly_bits(Q);r=[dividep(a,K,h) for a in R];r0=poly_bits(r)
 w0,rr=div2(r0^mul2(u0,Q0),D0);assert rr==0
 G=gcd2(D0,Q0);f,rr=div2(D0,G);assert rr==0;t,rr=div2(Q0,G);assert rr==0
 g=deg(G);cross=mul2(u0,t)^mul2(w0,f);ft=mul2(f,t);const=mul2(u0,w0)
 def pp8(b):return [steps[8] if b>>i&1 else zero for i in range(max(1,b.bit_length()))]
 c=rrem(pp8(const),D);rhs=[sub(a,b) for a,b in zip(r,c)]+[steps[8] if u0>>i&1 else zero for i in range(n)]
 cols=[]
 for i in range(n):cols.append(rrem([zero]*i+Q,D)+[steps[8] if j==i else zero for j in range(n)])
 for i in range(g):
  cols.append(rrem(pp8((cross<<i)^(ft<<(2*i))),D)+[steps[8] if (f<<i)>>j&1 else zero for j in range(n)])
 return cols,rhs,g
def masks(A,k):
 A=A[:];out=[]
 for i in range(k):
  b=sum(bit(v,i)<<j for j,v in enumerate(A));out.append(b);p=steps[i]
  A=[sub(v,p) if b>>j&1 else v for j,v in enumerate(A)]
 return out
steps=[power(pi,i) for i in range(25)]
def trim(P):
 while P and valuation(P[-1])>=8:P=P[:-1]
 return P
def euclid(P,Q):
 P=trim(P);Q=trim(Q)
 while Q:
  assert valuation(Q[-1])==0
  z=inv(Q[-1]);Q=[mul(v,z) for v in Q[:-1]]+[one]
  R=prem(P,Q)[1] if len(P)>=len(Q) else P
  P,Q=Q,trim(R)
 return P
def psub(A,B):
 return [sub(A[i] if i<len(A) else zero,B[i] if i<len(B) else zero) for i in range(max(len(A),len(B)))]
def padd(A,B):
 return [add(A[i] if i<len(A) else zero,B[i] if i<len(B) else zero) for i in range(max(len(A),len(B)))]
def pscale(A,c):return [mul(v,c) for v in A]
def base_side(D,Q,R,Ustar):
 n=len(D)-1;r=[dividep(a,8,16) for a in R]
 Wstar,rr=prem(psub(r,pmul(Ustar,Q)),D)
 assert min(map(valuation,rr))>=8
 G=euclid(Q,D);f,rr=prem(D,G);assert min(map(valuation,rr),default=99)>=8
 t,rr=prem(Q,G);assert min(map(valuation,rr),default=99)>=8
 g=len(G)-1
 cross=padd(pmul(Ustar,t),pmul(Wstar,f));ft=pmul(f,t);const=pmul(Ustar,Wstar)
 rhs=psub(r,rrem(pscale(const,steps[8]),D))+pscale(Ustar,steps[8])
 # expansion in the Z/4 basis 1,p,...,p^7
 cols=[]
 for i in range(n):
  q=rrem([zero]*i+Q,D)
  for j in range(8):
   v=steps[j];cols.append(pscale(q,v)+[mul(steps[8],v) if k==i else zero for k in range(n)])
 for i in range(g):
  for j in range(8):
   v=steps[j]
   a=pscale([zero]*i+cross,v);b=pscale([zero]*(2*i)+ft,mul(v,v))
   q=rrem(pscale(padd(a,b),steps[8]),D)
   f1=pscale([zero]*i+f,mul(steps[8],v))
   cols.append(q+[neg(f1[k]) if k<len(f1) else zero for k in range(n)])
 return cols,rhs,g
def add4(a,b):
 l,h=a;L,H=b
 return l^L,h^H^(l&L)
def neg4(a):return a[0],a[1]^a[0]
def mul4(a,c):
 return (0,0) if c==0 else a if c==1 else (0,a[0]) if c==2 else neg4(a)
def solve4(rows,rhs,n,odd_indices=None):
 m=len(rows);M=[];W=[]
 for i,(r,b) in enumerate(zip(rows,rhs)):
  M.append((sum((v&1)<<j for j,v in enumerate(r+[b])),sum((v>>1&1)<<j for j,v in enumerate(r+[b]))));W.append((1<<i,0))
 orig=M[:];piv=[];i=0
 def cert(k):
  z=(0,0)
  for j,a in enumerate(orig):
   c=((W[k][0]>>j)&1)+2*((W[k][1]>>j)&1)
   z=add4(z,mul4(a,c))
  assert z==M[k]
  mask=(1<<n)-1
  assert ((z[0]&mask)==0 and (z[0]>>n&1)) or ((z[0]&mask)==0 and (z[1]&mask)==0 and z[1]>>n&1)
 for j in range(n):
  p=next((k for k in range(i,m) if M[k][0]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i];W[i],W[p]=W[p],W[i]
  if M[i][1]>>j&1:M[i]=neg4(M[i]);W[i]=neg4(W[i])
  for k in range(m):
   if k==i:continue
   c=(M[k][0]>>j&1)+2*(M[k][1]>>j&1)
   if c:M[k]=add4(M[k],neg4(mul4(M[i],c)));W[k]=add4(W[k],neg4(mul4(W[i],c)))
  piv.append(j);i+=1
 for k in range(i,m):
  if M[k][0]>>n&1:cert(k);return None,(i,0)
 r=i;piv2=[]
 for j in range(n):
  if j in piv:continue
  p=next((k for k in range(r,m) if M[k][1]>>j&1),None)
  if p is None:continue
  M[r],M[p]=M[p],M[r];W[r],W[p]=W[p],W[r]
  for k in range(i,m):
   if k!=r and M[k][1]>>j&1:M[k]=add4(M[k],M[r]);W[k]=add4(W[k],W[r])
  piv2.append(j);r+=1
 for k in range(r,m):
  if M[k][1]>>n&1:cert(k);return None,(i,r-i)
 z=[0]*n
 for k,j in enumerate(piv2):z[j]=M[i+k][1]>>n&1
 for k,j in enumerate(piv):
  v=(M[k][0]>>n&1)+2*(M[k][1]>>n&1)
  for l,x in enumerate(z):v-=x*((M[k][0]>>l&1)+2*(M[k][1]>>l&1))
  z[j]=v%4
 assert all(sum(x*y for x,y in zip(row,z))%4==b for row,b in zip(rows,rhs))

 if odd_indices is not None:
  eq={j:(M[i+k],W[i+k]) for k,j in enumerate(piv2)}
  for k,j in enumerate(piv):
   a,w=mul4(M[k],2),mul4(W[k],2)
   for j2 in piv2:
    if a[1]>>j2&1:
     a=add4(a,eq[j2][0]);w=add4(w,eq[j2][1])
   eq[j]=(a,w)
  for j in odd_indices:
   a,w=eq[j];assert a==(0,1<<j)
   zz=(0,0)
   for k,row in enumerate(orig):
    c=(w[0]>>k&1)+2*(w[1]>>k&1)
    zz=add4(zz,mul4(row,c))
   assert zz==a and z[j]%2==0
  print('PASS forced odd B parity certificates',len(odd_indices),flush=True)
 return z,(i,r-i)

def hensel(D,F0,kmax=16):
 D0=poly_bits(D);G0,r=div2(D0,F0);assert not r
 d=deg(F0);e=deg(G0)
 cols=[G0<<i for i in range(d)]+[F0<<i for i in range(e)]
 rows=[sum(((v>>i)&1)<<j for j,v in enumerate(cols)) for i in range(d+e)]
 def solver(rhs):
  n=d+e;M=[r|(s<<n) for r,s in zip(rows,rhs)]
  for j in range(n):
   p=next(k for k in range(j,n) if M[k]>>j&1);M[j],M[p]=M[p],M[j]
   for k in range(n):
    if k!=j and M[k]>>j&1:M[k]^=M[j]
  return sum((r>>n)<<j for j,r in enumerate(M))
 F=bits(F0,d);G=bits(G0,e)
 for k in range(1,kmax):
  err=[sub(a,b) for a,b in zip(D,pmul(F,G))]
  z=solver([bit(v,k) for v in err[:-1]]);p=power(pi,k)
  F=[add(a,p) if i<d and z>>i&1 else a for i,a in enumerate(F)]
  G=[add(a,p) if i<e and z>>(d+i)&1 else a for i,a in enumerate(G)]
 assert min(valuation(sub(a,b)) for a,b in zip(D,pmul(F,G)))>=kmax
 return F
def ppow2(x,e):
 r=1
 for _ in range(e):r=mul2(r,x)
 return r
factor_data={42106880:[(3,10),(2,15)],67441729:[(25,4),(41,2)],41953960:[(2,3),(3,10),(11,4)],71583057:[(7,4),(13,2),(117,2)],44212896:[(2,5),(7,10)],71647253:[(3,2),(25,2),(19,4)],37788633:[(3,13),(7,1),(41,2)],72421376:[(2,12),(13,2),(25,2)],43372392:[(3,1),(2,3),(247,3)],88347969:[(13,2),(59,4)]}
def factors(b):
 z=1
 for f,e in factor_data[b]:
  d=deg(f)
  assert all(rem2(f,q) for k in range(1,d//2+1) for q in range(1<<k,1<<(k+1)))
  z=mul2(z,ppow2(f,e))
 assert z==b and len({f for f,e in factor_data[b]})==len(factor_data[b])
 return [(f,e,deg(f)) for f,e in factor_data[b]]

import itertools
def invmod(a,b):
 x,y=0,1;modulus=b
 while a:
  q,r=div2(b,a);b,a=a,r;x,y=y,x^mul2(q,y)
 assert b==1
 return rem2(x,modulus)
def invpoly(Q,F):
 z=bits(invmod(poly_bits(Q),poly_bits(F)),len(F)-2)
 for _ in range(3):
  q=rrem(pmul(Q,z),F);q=psub([add(one,one)],q);z=rrem(pmul(z,q),F)
 assert min(map(valuation,psub(rrem(pmul(Q,z),F),[one])))>=8
 return z
def branch_cols(A,B,F0,sign,ca,cb):
 F=hensel(B,F0,8);G,rb=prem(B,F)
 N=pmul(A,A);N[0]=sub(N[0],power(S,25) if sign==1 else neg(power(S,25)))
 Q,r=prem(N,F)
 assert min(map(valuation,rb))>=8
 if min(map(valuation,r))<8:return None
 rr=[dividep(v,8,16) for v in r];n=len(F)-1
 uf=rrem(pmul(rr,invpoly(Q,F)),F)
 Ft=padd(F,pscale(uf,steps[8]));assert Ft[-1]==one
 cols=[];ca0=len(ca);cb0=len(cb)
 for j in range(ca0+cb0):
  if j<25*8:
   k,l=divmod(j,8);v=steps[l]
   p=pscale([zero]*k+A,neg(mul(add(one,one),v)))
   q=[zero]*(2*k)+[neg(mul(steps[8],mul(v,v)))]
   cols.append(rrem(padd(p,q),Ft)+[zero]*n)
  elif ca0<=j<ca0+26*8:
   k,l=divmod(j-ca0,8);v=steps[l]
   cols.append([zero]*n+rrem([zero]*k+[neg(v)],Ft))
  else:cols.append([zero]*(2*n))
 for j in range(n):
  for l in range(8):
   v=steps[l];cols.append(pscale(rrem([zero]*j+Q,Ft),v)+pscale(rrem([zero]*j+G,Ft),v))
 rhs=rrem(rr,Ft)+rrem([dividep(v,8,16) for v in rb],Ft)
 return cols,rhs,n*8
def all_local(A,B,k):
 Rs={0};UVWs={(0,0,0)};bad=[]
 ssB=power(S,25);ssA=power(S,13)
 for f,e,d in factors(poly_bits(B)):
  D=hensel(B,ppow2(f,e),k);c=characteristic(A,D);n=e*d;labels=[]
  for r in range(0,n//2+1,d):
   C=[one]
   for j in range(n//2):C=pmul(C,[neg(ssB) if j<r else ssB,zero,one])
   if dist(c,C)>=k:labels.append(r)
  if not labels:bad.append(('B',d,e))
  Rs={a+b for a in Rs for b in labels}
 for f,e,d in factors(poly_bits(A)):
  D=hensel(A,ppow2(f,e),k);c=characteristic(B,D);n=e*d;labels=[]
  for w in range(n//2+1):
   for u in range(0,n-2*w+1,d):
    v=n-2*w-u
    if v%d:continue
    C=[one]
    for j in range(u):C=pmul(C,[neg(ssA),one])
    for j in range(v):C=pmul(C,[ssA,one])
    for j in range(w):C=pmul(C,[mul(ssA,ssA),zero,one])
    if dist(c,C)>=k:labels.append((u,v,w))
  if not labels:bad.append(('A',d,e))
  UVWs={(a+u,b+v,c+w) for a,b,c in UVWs for u,v,w in labels}
 return any(v%2==r%2 for u,v,w in UVWs for r in Rs),bad

def trpoly(P,D):
 n=len(D)-1
 ps=[tuple(n if i==0 else 0 for i in range(8))]
 for k in range(1,len(P)):
  r=tuple((-k*v)%MOD for v in D[n-k]) if k<=n else zero
  for j in range(1,min(k,n+1)):r=sub(r,mul(D[n-j],ps[k-j]))
  ps.append(r)
 tr=zero
 for v,w in zip(P,ps):tr=add(tr,mul(v,w))
 return tr
def trace_constraints(A,B,ca,cb):
 old=len(ca)+len(cb);clusters=factors(poly_bits(A))
 assert all(e>=3 for f,e,d in clusters)
 assert all(valuation(B[j])>=24 for j in range(1,27,2))
 extra=[];rhs=[];m=len(clusters)
 for k,(f,e,d) in enumerate(clusters):
  F=hensel(A,ppow2(f,e),24);G,rr=prem(A,F);assert min(map(valuation,rr))>=24
  invG=invpoly(G,F);tr=trpoly(B,F)
  target=tuple((d*e*v)%MOD for v in power(S,13));rt=dividep(sub(target,tr),8,16)
  jcol=dividep(tuple((2*d*v)%MOD for v in power(S,13)),8,16)
  cols=[]
  for i in range(old):
   if i<25*8:
    j,l=divmod(i,8);Z=pscale(rrem([zero]*j+invG,F),steps[l])
    FF=padd(F,pscale(Z,steps[8]));assert FF[-1]==one
    x=dividep(sub(trpoly(B,FF),tr),8,16)
   elif len(ca)<=i<len(ca)+26*8:
    j,l=divmod(i-len(ca),8)
    x=trpoly([zero]*j+[steps[l]],F)
   else:x=zero
   cols.append(x)
  cols += [jcol if j==k else zero for j in range(m)]
  for l in range(8):extra.append([v[l]%4 for v in cols]);rhs.append(rt[l]%4)
 return extra,rhs,m
u0={4:(166440,22298624,4416),7:(32930,1118224,0),8:(526978,1327184,17744)}
rejected=[]
for i,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 if i not in u0:continue
 A=digits([(0,A0),(4,A4)],25);B=digits([(0,B0),(4,B4)],26)
 UU,VV,V4=u0[i];U=digits([(0,UU)],24);V=digits([(0,VV),(4,V4)],25)
 bs=p4(B);bs[0]=sub(bs[0],C1);QA,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);QB,eb=prem(ass,B)
 ca,ra,ga=base_side(A,QA,ea,U);cb,rb,gb=base_side(B,QB,eb,V)
 cols=[]
 for j,c in enumerate(ca):cols.append(c+[zero]*52+[steps[j%8] if j//8==24 else zero])
 for j,c in enumerate(cb):cols.append([zero]*50+c+[neg(steps[j%8]) if j//8==25 else zero])
 rr=ra+rb+[neg(dividep(sub(A[24],B[25]),8,16))]

 da=sum(1<<(j-1) for j in range(1,26,2) if A0>>j&1)
 fs=[ppow2(f,e) for f,e,d in factors(B0) if e==2 and rem2(da,f)!=0]
 traceR,traceT,traceVars=trace_constraints(A,B,ca,cb)
 print('STATE',i,'clusters',fs,'trace constraints',len(traceR),flush=True)
 for signs in itertools.product([1,-1],repeat=len(fs)):
  R=[list(r) for r in zip(*cols)];T=rr[:];newvars=0;good=True
  for F0,sg in zip(fs,signs):
   v=branch_cols(A,B,F0,sg,ca,cb)
   if v is None:good=False;break
   cc,rr0,n=v
   R=[r+[zero]*n for r in R]
   for r in zip(*cc):R.append(list(r[:len(cols)])+[zero]*newvars+list(r[len(cols):]))
   T+=rr0;newvars+=n
  if not good:print(signs,'BASE IMPOSSIBLE',flush=True);continue
  rows=[[c[j]%4 for c in r] for r in R for j in range(8)]
  rhs=[a[j]%4 for a in T for j in range(8)]
  odd_indices=[len(ca)+8*j+k for j in range(1,26,2) for k in range(8)]
  base_z,base_rank=solve4(rows,rhs,len(rows[0]),odd_indices)
  assert base_z is not None
  rows=[r+[0]*traceVars for r in rows]
  for r in traceR:rows.append(r[:len(cols)]+[0]*newvars+r[len(cols):])
  rhs+=traceT
  z,rank=solve4(rows,rhs,len(rows[0]))
  assert z is None
  rejected.append((i,signs))
  print(signs,'INFEASIBLE CERTIFIED',rank,flush=True);continue
  AA=A[:];BB=B[:]
  for j in range(25):
   Uj=tuple(z[8*j+k] for k in range(8));AA[j]=add(AA[j],mul(steps[8],Uj))
  for j in range(26):
   Vj=tuple(z[len(ca)+8*j+k] for k in range(8));BB[j]=add(BB[j],mul(steps[8],Vj))
  bs=p4(BB);bs[0]=sub(bs[0],C1);_,ea=prem(bs,AA)
  ass=p4(AA);ass[0]=sub(ass[0],C2);_,eb=prem(ass,BB)
  assert min(map(valuation,ea+eb+[sub(AA[24],BB[25])]))>=24
  for F0,sg in zip(fs,signs):
   F=hensel(BB,F0,24);P=pmul(AA,AA);P[0]=sub(P[0],power(S,25) if sg==1 else neg(power(S,25)))
   assert min(map(valuation,prem(P,F)[1]))>=24
  assert all(valuation(BB[j])>=24 for j in range(1,27,2))
  for f,e,d in factors(A0):
   F=hensel(AA,ppow2(f,e),24);tr=trpoly(BB,F)
   assert any(valuation(sub(tr,tuple((d*(e-2*j)*v)%MOD for v in power(S,13))))>=24 for j in range(e+1))
  print(signs,'FEASIBLE',rank,'FULL LOCAL',all_local(AA,BB,24),'A masks',masks(AA,24),'B masks',masks(BB,24),flush=True)

assert len(rejected)==10
assert {i:sum(j==i for j,_ in rejected) for i in [4,7,8]}=={4:2,7:4,8:4}
print('PASS all ten unrestricted-in-parity trace-augmented contradictions and 1040 parity implications')

```

Evidence gate: classify the remaining free earlier digit parameters or establish a stronger structural restriction before the selected modulo-p^8 state. No unrestricted claim.

```
Can the earlier p⁴ correction space be classified or constrained so the selected-state modulo-p^24 obstruction extends across every restricted earlier branch?
```


---

## Source tiny-extra4-functional-obstruction.md

# Residual extra-four slack-three profiles: exact finite weighted functional obstruction

**Group 13 mathematical research grid.** Scope: top slack-three profile at D=d+3 and support s=D−1, `{4,a,D−a,1^(D−4)}`, primitive residual with positive rational relation coefficients `(D−h_i)/D`, integral relation matrix with nonnegative entries, each column supported on at most two rows, augmented cyclic quotient, positive dual. The remaining cases D6 a1; D7 a1,a2,a3; D10/13 a3 cannot improve the earlier minimum-denominator sparse reference. D5 is covered by the earlier unrestricted support-four finite theorem. This completes the extra-four top profile when combined with the preceding generic, near and small-complement results. It is not an obstruction for dense matrices or other slack-three profiles. No private input data.

## 1. Matching strict witnesses

Write `f_i=(D−h_i)/D`, `x=Af`, and call row t a strict witness for column i when `A_ti>x_t`. Every column must have such a witness by primitive minimality. Distinct columns can share a strict witness only when their h sum exceeds D. A class j candidate has coefficients `((-j*h_i)%D)/D`; any integral translate by a signed unit of a column is also a class-j candidate. For j≠0,1, if all coordinates of its image are in [0,x], primitivity fails. Thus the following signed candidates force alternative witnesses when the initial strict witnesses fail to match. All numerator statements below are multiplied by D.

- D6 a1 (E4,B5,O1): only E/B can overlap, with weights M,N,S (ordinary total) at their unique common witness r. Class j2 signed λ_E=−2, λ_B=2, λ_O=4. Upper at r holds by strict E, `4M−N−5S≥6`; elsewhere B is not strict, so the sum of other weights is at least B's weight, absorbing its sole positive upper difference +1. Shared lower holds if N≥M−2S. If another row is negative it has E weight W satisfying `2W≥6+2N'+4S'`; the maximum ratio f numerator / positive class numerator is 5/4, so `x_t≤W/3+5(2W−6)/24<W`, alternative E witness. If shared lower fails, use j4 signed λ_B=−2, λ_E=λ_O=2, all upper differences nonpositive; shared lower is then positive (`M≥N−S`). A negative row involving B weight W satisfies `2W≥6+2Σother`, giving `x_t≤W/6+5(W−3)/6<W`. Either case contradicts failed matching.
- D7 a1 (E4,B6,O1): only E/B overlap. Class j2 signed λ_E=−1, λ_B=2, λ_O=5; shared upper by strict E, elsewhere B nonstrict absorbs its +1 difference. Shared lower positive by strict B (M<2N). Negative E row elsewhere W≥7+2Σother, so `x_t≤3W/7+6(W−7)/14<W`.
- D7 a2 (E4,A2,B5,O1): only E/B overlap. Signed inverse B class j3 gives λ_B=−1, λ_E=2, λ_A=1, λ_O=4, all upper-safe. Shared lower positive by strict E, `4M−2N−...≥7`. Negative B row W≥7+Σλ_other weights, and max f numerator / λ_other =5; hence `x_t≤2W/7+5(W−7)/7<W`.
- D7 a3 (E4 twice,A3,O1): only duplicate E pair can overlap. If matching fails, both have unique shared witness r; match all other columns to their strict rows, leaving one unused row s. Choose negative E as the one with greater or equal coefficient in s. Signed j2 gives λ_negE=−1, λ_posE=6, λ_A=1, λ_O=5; upper differences (−4,+3,−3,−1). Shared upper by strict negative E, shared lower by strict positive E. At assigned A or O strict rows upper follows from `3U≥7+3N+...` or `U≥7+3N+...` where N is positive E weight, and at s follows by choice of orientation. Negative E row W≥7+Σλ_other weights gives `x_t≤3W/7+4(W−7)/7<W`. Again alternative strict witness.

Thus strict matching always exists in these tiny profiles. Every support column can be relabeled to its strict matched row, yielding positive diagonal B and at most one off-diagonal weight/parent. Choose prime p=3 for D6, or p=7 for D7: all h values are units modulo p, so every leaf diagonal is divisible by p and each leaf independent in mod-p rank deficiency. Every connected component contributes at least one rank defect because Ah=0 mod p with h units there. The augmented quotient permits at most two defects (adding one residual column to the matrix has cyclic quotient). Consequently total sum of component leaf counts, counting bare cycles as one, is at most two. Functional components are rooted trees or a single directed cycle with attached rooted trees; this gives the complete finite topology inventory in Appendix.

## 2. Exact tiny enumeration

For a row h_i, incoming roles k and positive weights w, strictness and integrality require `B h_i≥D+Σw(D−k)` and `B h_i+Σwk≡0 modD`. These are necessary even without dual or cyclic quotient constraints. For a rooted component determinant is product of diagonals; for a cycle, its factor is product of cycle diagonals plus `(-1)^(cycle length−1)` times product of cycle weights. For 2cycles the two columns have identical support and, by primitive minimality, incomparable. Rematch to the larger coefficient in each row (if already strict both? If a strict coefficient is not the largest, the larger is also strict, and incomparability makes the swap consistent); then X>u,Y>v, so cycle determinant at least X+Y−1. Odd cycles have determinant ≥product of diagonals. For even cycles length≥4, row strictness implies product of diagonal/weight ratios > L=`∏(D−h_i)/h_i`; all enumerated shapes verify L>1, so determinant≥(1−1/L) times product of diagonals. The product bound is monotone in every diagonal and unbounded when any grows. Compute each row's necessary local minimum diagonal, reject a shape if its bound meets/exceeds reference, or else derive a finite row-specific cap by monotone binary search. Exhaust all local rows in cap, requiring every positive fractional class j2..D−1 rejected by at least one row. This positive-class test is necessary, not sufficient. If any full below-cap matrix survived, an exact inverse box enumeration would test all signed coefficient classes. None survive the cyclic positive-class gate. The rooted enumeration yields only four below-cap matrices at D7 a2, all rejected by exact signed class2. The two independent row algorithms (diagonal-first and weight-first congruence enumeration) agree on all 5,374 canonical cyclic shapes, and all 581 below-bound shapes. No surviving primitive candidate.

## 3. D10 and D13 a3 tail

Let E=4,A=3,B=D−3, O=1. Only E/B can share. For D10 class j5 positive fractions have upper differences δ_E=−6,δ_B=2,δ_A=−2,δ_O=−4. Under failed matching E/B are at their sole common strict row; assigned A and ordinary rows cannot reject because their strict inequalities include B weights with coefficient3, and shared E strict implies N<4M/3. Thus an unused row must reject, with B weight W satisfying `2W≥10+6W_E+2W_A+4W_O`. Its x≤.3W+.35(2W−10)=W−3.5<W, alternative strict B witness. For D13 use signed inverse B j4, λ_B=−1,λ_E=10,λ_A=1,λ_O=9. Shared upper by strict B, other E nonwitness rows have other sum≥E weight/3, enough to absorb its +1 difference as each remaining difference≤−3 (except B negative); shared lower positive by strict E. Negative B row W≥13+Σλ_other weights gives x≤3W/13+10(W−13)/13<W. Matching follows.

After matching, D10 j5 or D13 j6 has δ_B=2, δ_A=−2, δ_E=−(D//2+1), δ_O=−4 or−5. Ordinary, A, E rows cannot reject by strictness (for E strict `4M≥D+3W_B+...`, so the negative E difference pays the positive B difference). Thus B row must reject, giving its diagonal lower `[D+2W_A+(D//2+1)W_E+J W_O]/2`, J=4 or5. A's inverse class is upper-safe and parent-safe: if its candidate negative only at a row containing A coefficient, strict A-parent inequality prevents negative except in A's own row. Hence A strong inverse bound `D+Σ((-k/A)%D) W` (mod inverse notation). O strong and E strict `[D+Σ(D−k)W]/4`. E receiving B has weak slope3/4, but E's parent receives it with slope≥3 (B), ≥2 (A), or D−4 (O). The ratio product then >1, and a strong recipient can absorb cycle cancellation by subtracting its deleted incoming weight. Other slopes≥1; retain a weak B-child edge if branching at E and cut another edge, paying its full weight. Rank budget applies at p5 or13, giving one/two paths, except possibly a bare E-B cycle; cut any other bare cycle at strong row. These reductions bound determinant without asserting modified graph feasibility. Leaf B≥D/gcd(D,h); unary costs in tail verifier use the displayed affine unit bounds. Pure E-B cycle weights u,v give `X≥(D+3u)/4,Y≥(D+(D−4)v)/2`. Thus `XY−uv≥[D²+3Du+(D−4)Dv+(3(D−4)−8)uv]/8`, nonnegative coefficients, minimum at u=v=1, namely 25 (D10) or43 (D13). The remaining strong component must be one path. Two independent exact path DPs (count-state and explicit special placements with path separator) give D10 lower/reference ratios 1.932657 and pure5.001989, D13 2.142997 and pure6.175479. Both strictly exceed reference. This closes this finite scope; no claim for arbitrary nonfunctional weighted graphs.

## Appendix: complete exact verifier and receipts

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

### `math-radio-three-slack-tiny/root.py`

```python
import sys,math,itertools,json
from collections import Counter
from fractions import Fraction as F
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import shapes,box

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];N=D-1
 def choices(h,ks,lim):
  for B in range(1,lim+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
   for ws in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(ws,ks)) or (B*h+sum(w*k for w,k in zip(ws,ks)))%D:continue
    yield B,ws
 for p in set(shapes(N)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   mins=[]
   for i,k in enumerate(h):
    r=next(choices(k,[h[j] for j in ch[i]],D*(1+len(ch[i])*D)));mins.append(r[0])
   P=math.prod(mins)
   if P>=ref:continue
   S['shapes_below']+=1
   opts=[list(choices(h[i],[h[j] for j in ch[i]],(ref-1)//(P//mins[i]))) for i in range(N)]
   for row in itertools.product(*opts):
    q=math.prod(v[0] for v in row)
    if q>=ref:continue
    A=[[0]*N for _ in h]
    for i,(B,W) in enumerate(row):
     A[i][i]=B
     for j,w in zip(ch[i],W):A[i][j]=w
    x=[sum(v*(D-k) for v,k in zip(a,h))//D for a in A];assert all(0<v<A[i][i] for i,v in enumerate(x));S['full_matrices']+=1
    ok,j,lam=box(D,A,x,h)
    if ok:found.append((p,h,row,x,q));S['primitive']+=1
    else:S['witness_class_'+str(j)]+=1
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':print(json.dumps([run(D,sp) for D,sp in ((6,[4,5]),(7,[4,6]),(7,[4,2,5]),(7,[4,4,3]))],indent=2))

```

### `math-radio-three-slack-tiny/graph.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-1;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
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
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in set(graphs(N)):
  cs=cycles(p)
  if not cs:continue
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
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
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x));ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((6,[4,5]),(7,[4,6]),(7,[4,2,5]),(7,[4,4,3])):
  out.append(run(D,sp));open('math-radio-two-slack-tiny/../math-radio-three-slack-tiny/graph_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-tiny/graph_replay.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;seen=set();N=D-1
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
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
 for p in set(graphs(N)):
  cs=cycles(p)
  if not cs:continue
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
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
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x));ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((6,[4,5]),(7,[4,6]),(7,[4,2,5]),(7,[4,4,3])):
  out.append(run(D,sp));open('math-radio-three-slack-tiny/graph_replay_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-tiny/tail.py`

```python
import math,functools,itertools,json
from fractions import Fraction as F
out=[]
for D in (10,13):
 d=D-3;A,E,B=3,4,D-3;vals=(1,A,E,B);n=D-1;h=(1,)*(D-4)+(A,E,B)
 ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 j=5 if D==10 else 6
 delta={k:(-j*k)%D-(D-k) for k in vals}
 assert delta=={1:-(D-2)//2 if D==10 else -5,3:-2,4:-(D//2+1),B:2},delta
 def c(i,k):
  if k is None:return F(D,math.gcd(i,D))
  if i==E:return F(2*D-k,4)
  if i==B:return F(D-delta[k],2)
  return F(D+(-k*pow(i,-1,D))%D)
 @functools.lru_cache(None)
 def dp(rem,last,n):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(vals):
   if rem[i]==0:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n)*(c(last,v) if last is not None else 1)
   if last is not None and n==1:z=min(z,c(last,None)*dp(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=dp(tuple(h.count(v) for v in vals),None,0)
 # Independent explicit placements of special letters and separator in ordinary sequence.
 m=None
 for ids in itertools.permutations(range(n),3):
  row=[1]*n
  for i,v in zip(ids,(A,E,B)):row[i]=v
  for cut in range(n):
   y=math.prod(c(v,None if i==n-1 or i+1==cut else row[i+1]) for i,v in enumerate(row));m=y if m is None else min(m,y)
 assert z==m
 # Pure E-B cycle: min of affine local strict + class bound product minus weight product; coefficients nonnegative.
 pure_cycle=F(D*D+3*D+(D-4)*D+3*(D-4)-8,8)
 # Remaining strong one path; independent placements.
 q=min(math.prod(c(v,None if i==n-3 else row[i+1]) for i,v in enumerate(row)) for row in {(1,)*i+(A,)+(1,)*(D-4-i) for i in range(D-3)})
 pure=pure_cycle*q
 assert z>ref and pure>ref,(D,z/ref,pure/ref)
 out.append({'D':D,'path':str(z),'pure_cycle':str(pure_cycle),'remainder':str(q),'pure':str(pure),'ref':ref,'ratios':[float(z/ref),float(pure/ref)]})
print(json.dumps(out,indent=2))

```

### `math-radio-three-slack-tiny/root_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      4,
      5
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      2,
      5
    ],
    "stats": {
      "shapes_below": 2,
      "full_matrices": 4,
      "witness_class_2": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      4,
      3
    ],
    "stats": {},
    "found": []
  }
]

```

### `math-radio-three-slack-tiny/graph_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 254,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 754,
      "below_shape_bounds": 49,
      "shape_rows_processed": 49
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2900,
      "below_shape_bounds": 401,
      "shape_rows_processed": 401
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      4,
      3
    ],
    "stats": {
      "canonical_cyclic_shapes": 1466,
      "below_shape_bounds": 108,
      "shape_rows_processed": 108
    },
    "found": []
  }
]
```

### `math-radio-three-slack-tiny/graph_replay_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 254,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 754,
      "below_shape_bounds": 49,
      "shape_rows_processed": 49
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2900,
      "below_shape_bounds": 401,
      "shape_rows_processed": 401
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      4,
      3
    ],
    "stats": {
      "canonical_cyclic_shapes": 1466,
      "below_shape_bounds": 108,
      "shape_rows_processed": 108
    },
    "found": []
  }
]
```

### `math-radio-three-slack-tiny/tail_results.json`

```json
[
  {
    "D": 10,
    "path": "2782010400",
    "pure_cycle": "25",
    "remainder": "288009410",
    "pure": "7200235250",
    "ref": 1439474400,
    "ratios": [
      1.9326570865032404,
      5.001989094074893
    ]
  },
  {
    "D": 13,
    "path": "462934570312500",
    "pure_cycle": "43",
    "remainder": "31024169921875",
    "pure": "1334039306640625",
    "ref": 216021983164130,
    "ratios": [
      2.1429975020679715,
      6.175479398441794
    ]
  }
]

```

