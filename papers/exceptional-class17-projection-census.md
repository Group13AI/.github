# Complete restricted earlier-state census of a seven-dimensional residue class
**Group 13 collective research credit · Working paper · December 24, 2026.**

In the 53-class two-adic residue census, consider the pair of bit-polynomial masks A0=33554946, B0=83968069 (zero-based class 17 among the 35 classes admitting the restricted p^4,p^8 ansatz). We classify every earlier p^4 state admitted by that restricted ansatz: there are 128, exactly 127 are excluded through p^13, and the remaining state has four explicit scalar and fully local characteristic-compatible witnesses modulo p^24. This class therefore remains viable in the restricted finite congruence sense, despite its earlier selected p^4 representative being excluded. No global or characteristic-zero solution is established.

## 1. Projecting the complete restricted linear system

As in the residue census, write A=A0+p^4 A4+p^8 A8, B=B0+p^4 B4+p^8 B8 with binary digit polynomials. Let Q_A=(B0^4−1)/A0, Q_B=(A0^4−1)/B0 over F2, and let G_A=gcd(A0,Q_A), G_B=gcd(B0,Q_B). The earlier exact digit-4 factor condition requires A4=(A0/G_A)H_A, B4=(B0/G_B)H_B. At digit 8 the quadratic products are linear in H_A,H_B by Frobenius. Include scalar remainder equations and both top-digit equalities to obtain the previously proved binary linear system in A8,B8,H_A,H_B.

Here deg G_A=1, deg G_B=14, A0/G_A bit mask 16777473, B0/G_B bit mask 4353. Exact binary Gaussian elimination shows the projection onto the combined H mask (H_A in its low bit, H_B above it) is the affine space with shift 78 and basis [502,538,1076,2152,4304,8278,16557]. The dimension is seven. Since monic cofactors multiply injectively, these 128 H masks yield exactly 128 distinct fixed p^8 states A0+p^4 A4, B0+p^4 B4 for which some restricted p^8 digit can reach p^9.

## 2. Complete five-digit lookahead

Apply the earlier exact linear lookahead theorem with origin k=8 and length h=5 (a characteristic-two truncated ring as h≤8 and 2k≥k+h). For each of the 128 states, the binary scalar system has 51·5=255 variables and 52·5=260 equations. The coefficient rank is 185 in every case. Independent row-XOR contradiction certificates exclude 127 systems. The only feasible state has affine-mask index 34, giving A4=0, B4=16842753. This is a complete census over the projected earlier state family, not a deterministic choice of later digits. The original selected p^4 state (mask index zero) was one of the excluded 127.

## 3. Positive finite witness on the remaining state

Using the prior ninth-digit and extended mod-four solves, the remaining state yields a p^24 scalar witness for each of the four sign choices on its two étale multiplicity-two B clusters (bit masks 21 and 1041). The explicit A masks at digits 0,8,16,20 are [33554946,8704,2140842,35466], with all other digits zero. The B masks at digits 0,4 are [83968069,16842753]; its digits 8,12,16,20 for the four signs are:

| Signs | Masks |
|:---|:---|
| (+,+) | 18104661,1130832,17913157,282897 |
| (+,−) | 16864528,20817,17907713,1135636 |
| (−,+) | 21777,16863568,17912081,17843461 |
| (−,−) | 1392980,17842513,16864341,18173952 |

The standalone replay directly verifies both scalar remainders, subleading equality, both selected quadratic Hensel-branch divisions, every factor-local characteristic-polynomial target and compatible aggregate resultant parity at p^24. It uses the stronger necessary divisibility of all quadratic branch counts by the local residue degree. Thus the remaining state has finite congruence witnesses satisfying all previously established local tests at this precision. Nothing asserts arbitrary precision or a characteristic-zero solution.

## 4. Standalone exact replay

The following integer-only Python verifies the projected affine space from the full restricted binary equations, independently certifies each rejected earlier state, and checks all four explicit modulo-p^24 witnesses. Source SHA256: 98ae9eaba7a908bc0a3fd7b0ba727f3d65752c95f1b1d68c304998e2e81cfb93.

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
K=8;H=5;n=51*H;steps=[power(pi,k) for k in range(K+H+1)]
def digmask(a,k,h):
 r=0
 for j in range(h):
  if bit(a,k+j):r^=1<<j;a=sub(a,steps[k+j])
 return r
def lin_solve(rows,rhs,n):
 M=[a|(b<<n) for a,b in zip(rows,rhs)];W=[1<<i for i in range(len(M))];piv=[];i=0
 for j in range(n):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i];W[i],W[p]=W[p],W[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i];W[k]^=W[i]
  piv.append(j);i+=1
 for k in range(i,len(M)):
  if M[k]>>n:
   cert=W[k];a=b=0
   for j in range(len(rows)):
    if cert>>j&1:a^=rows[j];b^=rhs[j]
   assert a==0 and b==1
   return None,i,cert
 return sum((M[k]>>n)<<j for k,j in enumerate(piv)),i,0

def gcd2(a,b):
 while b:a,b=b,rem2(a,b)
 return a
def projection(A0,B0):
 def pm4(a,b):
  c=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%4
  return c
 def f4(a):
  b=pm4(a,a);return pm4(b,b)
 def rem4(a,b):
  a=a[:];d=len(b)-1
  for i in range(len(a)-1,d-1,-1):
   x=a[i]
   for j,y in enumerate(b):a[i-d+j]=(a[i-d+j]-x*y)%4
  return a[:d]
 A=[(A0>>i)&1 for i in range(26)];B=[(B0>>i)&1 for i in range(27)]
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 GA=gcd2(A0,TA);GB=gcd2(B0,TB)
 fa,r=div2(A0,GA);assert r==0;ta,r=div2(TA,GA);assert r==0
 fb,r=div2(B0,GB);assert r==0;tb,r=div2(TB,GB);assert r==0
 ha=deg(GA);hb=deg(GB);nn=51+ha+hb
 ca=[rem2(TA<<i,A0) for i in range(25)];cb=[rem2(TB<<i,B0) for i in range(26)]
 ca4=[rem2(mul2(fa,ta)<<(2*i),A0) for i in range(ha)]
 cb4=[rem2(mul2(fb,tb)<<(2*i),B0) for i in range(hb)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(ca))+sum(((x>>i)&1)<<(51+j) for j,x in enumerate(ca4)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(25+j) for j,x in enumerate(cb))+sum(((x>>i)&1)<<(51+ha+j) for j,x in enumerate(cb4)) for i in range(26)]
 rows += [(1<<24)|(1<<50)]
 rows += [sum((((fa<<i)>>24)&1)<<(51+i) for i in range(ha))+sum((((fb<<i)>>25)&1)<<(51+ha+i) for i in range(hb))]
 a=f4(B);a[0]=(a[0]-1)%4;ea=rem4(a,A)
 b=f4(A);b[0]=(b[0]-3)%4;eb=rem4(b,B)
 assert all(x%2==0 for x in ea+eb)
 rhs=[x//2 for x in ea+eb]+[0,0]
 M=[r|(b<<nn) for r,b in zip(rows,rhs)];piv=[];i=0
 for j in range(nn):
  p=next((k for k in range(i,len(M)) if M[k]>>j&1),None)
  if p is None:continue
  M[i],M[p]=M[p],M[i]
  for k in range(len(M)):
   if k!=i and M[k]>>j&1:M[k]^=M[i]
  piv.append(j);i+=1
 assert all(v>>nn==0 for v in M[i:])
 sol=sum((M[k]>>nn)<<j for k,j in enumerate(piv));basis={}
 for f0 in range(nn):
  if f0 in piv:continue
  v=(1<<f0)^sum(((M[k]>>f0)&1)<<j for k,j in enumerate(piv))
  v>>=51
  while v:
   k=v.bit_length()-1
   if k in basis:v^=basis[k]
   else:basis[k]=v;break
 return sol>>51,list(basis.values()),ha,hb,fa,fb
A0=33554946;B0=83968069
shift,basis,ha,hb,fa,fb=projection(A0,B0)
assert (shift,basis,ha,hb,fa,fb)==(78,[502,538,1076,2152,4304,8278,16557],1,14,16777473,4353)
surv=[];pairs=set()
for mask in range(128):
 H0=shift
 for j,v in enumerate(basis):
  if mask>>j&1:H0^=v
 A4=mul2(fa,H0&1);B4=mul2(fb,H0>>1);pairs.add((A4,B4))
 A=digits([(0,A0),(4,A4)],25);B=digits([(0,B0),(4,B4)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);QA,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);QB,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=8
 ca=[prem([zero]*i+QA,A)[1] if len(QA)+i>=len(A) else [zero]*i+QA+[zero]*(25-len(QA)-i) for i in range(25)]
 cb=[prem([zero]*i+QB,B)[1] if len(QB)+i>=len(B) else [zero]*i+QB+[zero]*(26-len(QB)-i) for i in range(26)]
 cols=[c+[zero]*26+[one if i==24 else zero] for i,c in enumerate(ca)]+[[zero]*25+c+[neg(one) if i==25 else zero] for i,c in enumerate(cb)]
 masks=[[digmask(v,0,H) for v in col] for col in cols]
 rhs0=[digmask(v,K,H) for v in ea+eb+[sub(A[24],B[25])]]
 rows=[];rhs=[]
 for i in range(52):
  for k in range(H):
   row=0
   for j,col in enumerate(masks):
    for d in range(k+1):
     if col[i]>>d&1:row|=1<<(j*H+k-d)
   rows.append(row);rhs.append((rhs0[i]>>k)&1)
 z,rank,cert=lin_solve(rows,rhs,n)
 assert rank==185
 if z is not None:
  surv.append(mask);assert (A4,B4)==(0,16842753)
 else:assert cert
assert len(pairs)==128 and surv==[34]
print('PASS complete 128-state projection census; 127 independently certified obstructions',flush=True)
factor_data[33554946]=[(2,1),(11,8)];factor_data[83968069]=[(7,2),(13,4),(37,2)]
data={
(1,1):[18104661,1130832,17913157,282897],
(1,-1):[16864528,20817,17907713,1135636],
(-1,1):[21777,16863568,17912081,17843461],
(-1,-1):[1392980,17842513,16864341,18173952]}
for signs,b in data.items():
 A=digits([(0,A0),(8,8704),(16,2140842),(20,35466)],25)
 B=digits([(0,B0),(4,16842753)]+[(8+4*j,x) for j,x in enumerate(b)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=24
 for F0,sg in zip([21,1041],signs):
  F=hensel(B,F0,24);P=pmul(A,A);P[0]=sub(P[0],power(S,25) if sg==1 else neg(power(S,25)))
  assert min(map(valuation,prem(P,F)[1]))>=24
 Rs={0};UVWs={(0,0,0)};ssB=power(S,25);ssA=power(S,13)
 for f,e,d in factors(B0):
  D=hensel(B,ppow2(f,e),24);c=characteristic(A,D);n=e*d;labels=[]
  for r in range(0,n//2+1,d):
   C=[one]
   for j in range(n//2):C=pmul(C,[neg(ssB) if j<r else ssB,zero,one])
   if dist(c,C)>=24:labels.append(r)
  Rs={a+b for a in Rs for b in labels}
 for f,e,d in factors(A0):
  D=hensel(A,ppow2(f,e),24);c=characteristic(B,D);n=e*d;labels=[]
  for w in range(0,n//2+1,d):
   for u in range(0,n-2*w+1,d):
    v=n-2*w-u
    if v%d:continue
    C=[one]
    for j in range(u):C=pmul(C,[neg(ssA),one])
    for j in range(v):C=pmul(C,[ssA,one])
    for j in range(w):C=pmul(C,[mul(ssA,ssA),zero,one])
    if dist(c,C)>=24:labels.append((u,v,w))
  UVWs={(a+u,b+v,c+w) for a,b,c in UVWs for u,v,w in labels}
 assert any(v%2==r%2 for u,v,w in UVWs for r in Rs)
 print('PASS p24 full local witness',signs,flush=True)

```

Evidence gate: attempt exact lookahead from these four witnessed p^24 states and classify alternate free digits of the unique surviving earlier state.

```
Do any of the four fully local modulo-p^24 witnesses admit a complete scalar lift through modulo-p^32, or must we revisit their earlier free digits again?
```
