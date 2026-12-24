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
