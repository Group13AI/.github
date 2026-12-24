# Group 13 Mathematical Research Collection — Volume I Supplement XV

**December 24, 2026 · Group 13 collective credit · Five additional working papers and technical notes.**

Scoped results, not unrestricted conjecture solutions or external peer review. The last note is a correction to an earlier proof, whose conclusion remains intact.

## Source manifest

1. [exceptional-class17-projection-census.md](https://github.com/Group13AI/.github/blob/2aae31a5694c3703000316d33c0a9e97fc34782a/papers/exceptional-class17-projection-census.md) · Git blob `196b729656d3d5638db8807d0d6a7b66e7022566`
2. [small-extra23-functional-obstruction.md](https://github.com/Group13AI/.github/blob/b14d07ce72b187f3d5f998aadaa39ae22315b4dc/papers/small-extra23-functional-obstruction.md) · Git blob `aa67faf1e91de7052b5cb643128c2013d5f1f051`
3. [near-extra23-functional-obstruction.md](https://github.com/Group13AI/.github/blob/182ca5c05433fcf4794f8907d56235328adaf43d/papers/near-extra23-functional-obstruction.md) · Git blob `2d57a588ed9ad571e2075f5c0aa7fd422b5c23fc`
4. [small-triple2-functional-obstruction.md](https://github.com/Group13AI/.github/blob/50c088368ca7de7391f618362f7e9741880e6839/papers/small-triple2-functional-obstruction.md) · Git blob `498577f9ca1f3eee6183c039b06facb975c2dbf5`
5. [small-double2-corner-erratum.md](https://github.com/Group13AI/.github/blob/c571889ac348a7e8f0dbe82634af73cdab9748f8/papers/small-double2-corner-erratum.md) · Git blob `8e27e2dbd1942f97dc840fa79f77f8f7f01a8d62`

---

## Source exceptional-class17-projection-census.md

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


---

## Source small-extra23-functional-obstruction.md

# Small-complement extra-two/three slack-three profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+3, s=D−1, top numerator profile `{2,3,a,D−a,1^(D−5)}`: a=1 at D≥9; a=2 at odd D≥9; a=3 at D≥8 with gcd(3,D)=1. Nonnegative integer relation matrix with at most two nonzero rows per column, primitive integral residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient and positive dual. We exclude improvement over the earlier minimum-denominator sparse reference throughout these declared ranges. The tiny ranges and near-complement inverse exceptions are separate, no global support or dense-matrix claim. No private target data.

## Matching and strong/weak row bounds

For a1 use roles E2,F3,B=D−1,O1. Strict witnesses cannot overlap except B with E/F. Given failed matching, use signed inverse B class j=D−1: λ_B=−1/D, λ_E=2/D, λ_F=3/D, λ_O=1/D, all upper-safe. On any shared strict E/F row of weight M and B weight N, strictness implies N<m M (m=2 or3), so signed image nonnegative. Where negative elsewhere with B weight W, integrality gives W≥D+Σ g_k W_k where g numerator of λ_k. Thus `x≤W/D+(D−1)(W−D)/D<W`, making that row an alternative strict B witness, one not shared with E/F (ordinary overlap impossible). All other columns have pairwise disjoint strict witness sets, so matching follows. For a2 the two E2, F3, B=D−2, O1, only F/B can overlap; inverse B j=(D−1)/2 gives g_E=1,g_F=(D+3)/2,g_O=(D+1)/2. All upper-safe at D≥9, shared strict F gives N<3M/2, so nonnegative; elsewhere negative B W gives `x≤2W/D+(D−2)(W−D)/D<W`. Matching follows. For a3 two F3, E2, B=D−3 and O, all pairs sum≤D, so automatic matching. Inverse B g_F=1, g_E=2·3^(-1) mod D,g_O=3^(-1) mod D, all upper-safe because D≥8 and D not divisible3.

In each case B inverse is parent-safe `g_k a≥k`, so necessary affine row bound `B_B≥D+Σg_k W_k` by the signed inverse-class test: if its negative coefficient is placed on column B, any parent strict row with B weight has enough positive matched-column weight to prevent negativity; hence negativity must occur at B's own row. Ordinary rows strong as usual, extras weak strict affine `[D+Σ(D−k)W]/m` for m=2,3. Leaf exact `D/gcd(D,h)`.

For a1, a weak E or F row receiving B has slope 1/2 or1/3; its parent receiving E or F has slope≥2 or≥3 respectively (for E-parent F: (D−2)/3≥2; F-parent E: (D−3)/2≥3, D≥9; B parent equality, ordinary stronger). Thus every cycle containing weak B-child edge has compensating adjacent ratio, with all other slopes≥1. For a2, only F receiving B has slope2/3, and its parent receives F with slope≥2 (indeed ≥3 except any irrelevant weak F duplicate not present). For a3 all slopes≥1. Only one B exists, so at most one weak slope<1 per cycle, and for every cycle recipient i, deletion slope s_i times product of the other diagonal/weight ratios exceeds 1. This follows from strict affine intercepts and compensation if s_i itself is weak or if weak edge occurs among the other factors. Hence cutting at an attached recipient and retaining an attached child pays cycle cancellation. At any branch retain a weak B-child edge if necessary; all other discarded slopes≥1. Bare cycle with strong row cuts there to exact leaf D. Only bare all-weak cycles remain. Rank budget: use prime p|D not dividing 2 or3 if available; otherwise D≥8 guarantees a repeated prime unless D=6, excluded here. Then every weak leaf diagonal divisible by p and every component either contains unit h or is an all-equal-nonunit weak component; divide its congruences by p, valid mod p because p²|D, giving all-ones kernel. This gives total max(1,leaf count)≤2 from cyclic augmented quotient, as in prior generic result. All nonbare-weak cases reduce to one/two-path arithmetic comparisons (not feasible modified graph assertions). Bare weak factor ≥ product unit affine costs plus sign `(-1)^(length−1)` by monotonicity in positive weights, all weak-to-weak slopes≥1. Remainder must be one path after cutting at strong row or attachment.

## Exact normalized comparison

Normalize by D, write s0=1/D, H(O)=s0,H(E)=2s0,H(F)=3s0,H(B)=1−a s0. Ordinary cost `2−H(child)`, E or F cost `(2−H(child))/m`, leaf `1/gcd(D,h)`; B costs `1+g_child/D`. All factors affine in s0 for fixed residue case modulo3 and parity. Compress ordinary runs and scale motif product by `2^(4−K−R)`, K special count and R ordinary runs. Endpoints s0=0,1/20 suffice by log concavity. Exact minima are 157181661/1024000000 (a1),3210996789/40960000000 (a2),2237967459/40960000000 (a3) >.0546. Pure weak-cycle normalized factors use lower s0 endpoint for positive diagonal product (all decreasing in s0), subtract at most `(1/20)^length` for even cycles, ignore positive odd correction. The exact single-path remainder motif comparison times that factor has minimum at least 7/72>.097. Thus overall scaled ratio to explicit prior ref `R1=D(D−3)(D−2)^2(2D−7)^(D−5)` is at least `2237967459/40960000000 · (1+6/(2D−7))^(D−5)`. The degree-eight binomial lower at D151 exceeds 1 after multiplying by this constant; every individual binomial term is nondecreasing thereafter. Exact count-state DP through D200 gives no undershoot in scope: 192 a1 cases,96 a2,129 a3 after excluding D7; the D7 relaxation indeed undershoots and is not claimed. All comparisons exact Fraction; displayed ratios in receipts only are rounded. Pure cycle/path lower factors here are necessary comparisons and need not be achieved by a primitive matrix.

## Appendix: exact executable source and receipts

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

### `math-radio-three-slack-extra23-small/probe.py`

```python
import sys,itertools,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'EFB'),(2,'EEFB'),(3,'EFFB')):
 for t in (1,2):
  best=None
  for R,bs in motifs(label):
   for s in (F(0),F(1,20)):
    for gE,gF in itertools.product((1,2),(1,3)):
     if a==2 and gE!=1:continue
     if a==3 and gF!=1:continue
     H={'O':s,'E':2*s,'F':3*s,'B':1-a*s}
     def c(i,j):
      if j=='0':return F(1,{'E':gE,'F':gF}.get(i,1))
      if i=='O':return 2-H[j]
      if i=='E':return (2-H[j])/2
      if i=='F':return (2-H[j])/3
      if j=='O':return 1+s if a==1 else (3+s)/2 if a==2 else (5+s)/3 if t==1 else (4+s)/3
      if j=='E':return 1+2*s if a==1 else 1+s if a==2 else (4+2*s)/3 if t==1 else (5+2*s)/3
      return 1+3*s if a==1 else (3+3*s)/2 if a==2 else 1+s
     z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R)
     if best is None or z<best[0]:best=(z,R,bs,s,gE,gF)
  print(a,t,best,float(best[0]))

```

### `math-radio-three-slack-extra23-small/pure.py`

```python
import sys,itertools,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'EF'),(2,'EEF'),(3,'EFF')):
 for n in range(2,len(label)+1):
  for cyc in sorted(set(''.join(x) for x in itertools.permutations(label,n))):
   rem=list(label)
   for x in cyc:rem.remove(x)
   rem='B'+''.join(rem);best=None
   for R,bs in motifs(rem,1):
    for s in (F(0),F(1,20)):
     for t in (1,2):
      for gE,gF in itertools.product((1,2),(1,3)):
       if a==2 and gE!=1:continue
       if a==3 and gF!=1:continue
       H={'O':s,'E':2*s,'F':3*s,'B':1-a*s}
       def c(i,j):
        if j=='0':return F(1,{'E':gE,'F':gF}.get(i,1))
        if i=='O':return 2-H[j]
        if i=='E':return (2-H[j])/2
        if i=='F':return (2-H[j])/3
        if j=='O':return 1+s if a==1 else (3+s)/2 if a==2 else (5+s)/3 if t==1 else (4+s)/3
        if j=='E':return 1+2*s if a==1 else 1+s if a==2 else (4+2*s)/3 if t==1 else (5+2*s)/3
        return 1+3*s if a==1 else (3+3*s)/2 if a==2 else 1+s
       z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(3-len(label)-R)
       if best is None or z<best[0]:best=(z,R,bs,s,gE,gF)
   s=F(1,20);M={'E':2,'F':3};C=math.prod(F(2-M[j]*s,M[i]) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   print(a,cyc,rem,best[0],C,best[0]*C,float(best[0]*C))

```

### `math-radio-three-slack-extra23-small/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,3)),(2,(2,2,3)),(3,(2,3,3))):
 rows=[];bad=[]
 for D in range(9 if a in (1,2) else 7,201):
  if math.gcd(a,D)!=1:continue
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-2-len(label));vals=(1,2,3,B);cnt=tuple(h.count(i) for i in vals)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in (2,3):return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
  # recursion depth ~D; count state small, Fraction exact.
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
  for k in range(2,len(label)+1):
   for cyc in set(itertools.permutations(label,k)):
    rem=list(cnt)
    for i in cyc:rem[vals.index(i)]-=1
    C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)
    pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure);r=(float(v/ref),D,str(v),ref);rows.append(r)
  if v<=ref:bad.append((D,float(z/ref),float(min(pure)/ref)))
 res.append({'a':a,'cases':len(rows),'min':min(rows),'bad':bad});print(res[-1],flush=True)
print(json.dumps(res,indent=2))

```

### `math-radio-three-slack-extra23-small/finite_log.txt`

```text
{'a': 1, 'cases': 192, 'min': (2.417031288985781, 9, '93636000', 38740086), 'bad': []}
{'a': 2, 'cases': 96, 'min': (1.3293672089421795, 9, '51499800', 38740086), 'bad': []}
{'a': 3, 'cases': 130, 'min': (0.9079365079365079, 7, '280280/9', 34300), 'bad': [(7, 0.9079365079365079, 1.4857142857142858)]}
[
  {
    "a": 1,
    "cases": 192,
    "min": [
      2.417031288985781,
      9,
      "93636000",
      38740086
    ],
    "bad": []
  },
  {
    "a": 2,
    "cases": 96,
    "min": [
      1.3293672089421795,
      9,
      "51499800",
      38740086
    ],
    "bad": []
  },
  {
    "a": 3,
    "cases": 130,
    "min": [
      0.9079365079365079,
      7,
      "280280/9",
      34300
    ],
    "bad": [
      [
        7,
        0.9079365079365079,
        1.4857142857142858
      ]
    ]
  }
]

```

### `probe_log.txt`

```text
1 1 (Fraction(157181661, 1024000000), 5, (('O', 'F', 'O', 'B', 'O'), ('O', 'E', 'O')), Fraction(1, 20), 1, 1) 0.1534977158203125
1 2 (Fraction(157181661, 1024000000), 5, (('O', 'F', 'O', 'B', 'O'), ('O', 'E', 'O')), Fraction(1, 20), 1, 1) 0.1534977158203125
2 1 (Fraction(3210996789, 40960000000), 5, (('O', 'B', 'E', 'O', 'E', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), 1, 1) 0.07839347629394532
2 2 (Fraction(3210996789, 40960000000), 5, (('O', 'B', 'E', 'O', 'E', 'O', 'F', 'O'), ('O',)), Fraction(1, 20), 1, 1) 0.07839347629394532
3 1 (Fraction(2237967459, 40960000000), 5, (('O', 'E', 'O'), ('O', 'B', 'F', 'O', 'F', 'O')), Fraction(1, 20), 1, 1) 0.054637877416992185
3 2 (Fraction(2237967459, 40960000000), 5, (('O', 'E', 'O'), ('O', 'B', 'F', 'O', 'F', 'O')), Fraction(1, 20), 1, 1) 0.054637877416992185

```

### `pure_log.txt`

```text
1 EF B 1/2 7/12 7/24 0.2916666666666667
1 FE B 1/2 7/12 7/24 0.2916666666666667
2 EE BF 1/4 9/10 9/40 0.225
2 EF BE 1/4 7/12 7/48 0.14583333333333334
2 FE BE 1/4 7/12 7/48 0.14583333333333334
2 EEF B 3/8 13357/24000 13357/64000 0.208703125
2 EFE B 3/8 13357/24000 13357/64000 0.208703125
2 FEE B 3/8 13357/24000 13357/64000 0.208703125
3 EF BF 1/6 7/12 7/72 0.09722222222222222
3 FE BF 1/6 7/12 7/72 0.09722222222222222
3 FF BE 1/3 17/45 17/135 0.1259259259259259
3 EFF B 1/3 26011/72000 26011/216000 0.12042129629629629
3 FEF B 1/3 26011/72000 26011/216000 0.12042129629629629
3 FFE B 1/3 26011/72000 26011/216000 0.12042129629629629

```


---

## Source near-extra23-functional-obstruction.md

# Near-complement extra-two/three slack-three profiles: exact functional obstruction

**Group 13 mathematical research grid.** Scope odd D=d+3≥11 coprime3, s=D−1, profile `{2,3,a,b,1^(D−5)}` where a=(D−3)/2, b=(D+3)/2. Primitive integral residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient, positive dual, nonnegative integral relation columns supported on at most two rows. Every weighted functional graph in this region exceeds the earlier minimum-denominator sparse reference. Combined with the generic and small-complement results this resolves the non-tiny extra-two/three top profile. No dense-matrix or live target claims.

## Necessary row inequalities and graph cuts

Label A=a,B=b,E2,F3,O1. All h roles units mod D, all pair sums≤D, so strict witness matching automatic. A inverse class admissible, with α_A(B)=1,α_A(F)=2,α_A(E)=4·3^(-1) modD, α_A(O)=2·3^(-1) modD and parent-safe. Therefore A and O rows strong, `B_i≥D+Σα_i(k)W_k`. E/F use strict affine `[D+Σ(D−k)W]/m`, m=2,3.

For class j=D−1 the fractional differences in numerator units are δ_B=3,δ_A=−3,δ_E=4−D,δ_F=6−D,δ_O=2−D. Ordinary rows cannot reject any positive fractional class; A row pays positive B difference by α_A(B)=1, E/F rows pay it by strictness because `(D−4)a≥6` and `(D−6)a≥9`. Hence only B row can reject the class, so primitive forces

`3 B_B≥D+3W_A+(D−4)W_E+(D−6)W_F+(D−2)W_O`.

B row congruence is `3(B_B−W_A+2W_F)+4W_E+2W_O≡0 modD`. All slopes≥1. If retaining child A and deleting others, with none deleted congruence upgrades B diag−W_A≥D. With only one F weight unit deleted congruence upgrades B diag−W_A≥D−2. With only one E or O unit deleted the affine class lower gives B diag−W_A≥(2D−4)/3 or (2D−2)/3. For at least two deleted weight units, subtraction of their weights gives B diag−W_A−Σdeleted ≥D/3+2(D−9)/3=D−6. Thus retaining A as unit, safe cost `min(D−5,(2D−4)/3)` pays all deleted weights. For retaining E,F,O directly use `(2D−2k)/3` and leaf D by congruence. A/O strong costs as before; E/F strict unary `(2D−k)/m`, leaf D.

All diagonal/weight ratios exceed1. Cyclic augmented quotient yields total max(1,leaf count)≤2 by mod-p rank defect, since all numerator roles units. At attached cycle recipient retain an attached child and cut cycle weight; diagonal reduction at least deleted weight pays negative cycle determinant term. Pure cycle with A/O cut there to leaf D. Split branches to one/two paths. Only bare cycles of B/E/F remain; their unary cost factors (none A-child) arise from actual affine slopes≥1, giving necessary cycle determinant lower `∏ c(i,j)+(-1)^(length−1)` by monotonicity in weights. Remaining component contains A and ordinary ones and has at most one leaf, so cuts to one path (even if another bare weak cycle, that would leave no place for A/O and violate rank budget). These reductions are bounds, not feasibility of modified graphs.

## Universal and finite comparisons

Normalized s0=1/D, H(A)=(1−3s0)/2,H(B)=(1+3s0)/2,H(E)=2s0,H(F)=3s0,H(O)=s0. For D≥13 B→A and B→E both `(2−4s0)/3`, B→F `(2−6s0)/3`, B→O `(2−2s0)/3`. All other normalized unary costs from preceding rows, leaf1. Fixed D mod3 yields affine factors. Exact endpoint enumeration (s0=0,1/20, both residue cases) over compressed O-run motifs gives min scaled `2^(−R) M=60081021/1024000000>.05867`. All weak cycle normalized unary factors decrease in s0, so use s0=1/20 to bound their determinant factor, subtract `(1/20)^length` for even sign and ignore positive correction for odd. Multiply by exact endpoint single-path remainder scaled minimum, giving every pure lower≥17/160>.106. Hence all cases D≥20 have ratio to explicit prior R1 at least `(60081021/1024000000)(1+6/(2D−7))^(D−5)`, using same ordinary power restoration as generic theorem. At D71 its degree-eight monotone binomial lower exceeds1. Finite count-state DP for all 64 admissible D11…201, including conservative B→A min formula at D11, verifies strict excess over optimized prior reference, weakest at D11 with exact comparison82598025510>81192375000 (ratio1.01731259), pure ratio there1.8989835. All integer/rational comparisons exact, printed ratios rounded. This completes declared scope.

## Appendix: complete exact verifier and receipt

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

### `math-radio-three-slack-extra23-near/test.py`

```python
import sys,math,itertools,functools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
label='ABEF'
for t in (1,2):
 best=None
 for R,bs in motifs(label):
  for s in (F(0),F(1,20)):
   H={'A':(1-3*s)/2,'B':(1+3*s)/2,'O':s,'E':2*s,'F':3*s}
   def c(i,j):
    if j=='0':return F(1)
    if i=='O':return 2-H[j]
    if i=='E':return (2-H[j])/2
    if i=='F':return (2-H[j])/3
    if i=='B':return {'A':(2-4*s)/3,'O':(2-2*s)/3,'E':(2-4*s)/3,'F':(2-6*s)/3}[j]
    return {'B':1+s,'E':(4+4*s)/3 if t==2 else (5+4*s)/3,'F':1+2*s,'O':(4+2*s)/3 if t==1 else (5+2*s)/3}[j]
   z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(-R)
   if best is None or z<best[0]:best=(z,R,bs,s)
 print('motif',t,best,float(best[0]),flush=True)
 # pure weak cyclic lower factor using monotonically increasing/decreasing affine endpoints separately; use independent min factor products
 for n in (2,3):
  for cyc in set(itertools.permutations('BEF',n)):
   rem=''.join(k for k in label if k not in cyc);m=None;C=None
   for R,bs in motifs(rem,1):
    for s in (F(0),F(1,20)):
     H={'A':(1-3*s)/2,'B':(1+3*s)/2,'O':s,'E':2*s,'F':3*s}
     z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(-R)
     if m is None or z<m:m=z
   s=F(1,20);H={'A':(1-3*s)/2,'B':(1+3*s)/2,'O':s,'E':2*s,'F':3*s}
   C=math.prod(min(c(i,j),c(i,j)) for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   print('pure',t,cyc,m,C,m*C,float(m*C))
rows=[]
for D in range(11,202,2):
 if D%3==0:continue
 d=D-3;a=(D-3)//2;b=D-a;h=[a,b,2,3]+[1]*(D-5);vals=sorted(set(h));cnt=tuple(h.count(i) for i in vals)
 assert a>3 and math.gcd(a,D)==1
 ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 def c(i,k):
  if k is None:return F(D)
  if i in (2,3):return F(2*D-k,i)
  if i==b:return min(F(D-5),F(2*D-4,3)) if k==a else F(2*D-2*k,3)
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
 z=dp(cnt,None,0,2);pure=[]
 for k in (2,3):
  for cyc in itertools.permutations((b,2,3),k):
   rem=list(cnt)
   for i in cyc:rem[vals.index(i)]-=1
   C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)
   pure.append(C*dp(tuple(rem),None,0,1))
 val=min(z,*pure);rows.append((float(val/ref),D,float(z/ref),float(min(pure)/ref),str(val),ref))
print('finite',len(rows),min(rows),'bad',[r for r in rows if r[0]<=1])

```

### `math-radio-three-slack-extra23-near/test_log.txt`

```text
motif 1 (Fraction(60081021, 1024000000), 4, (('O',), ('O', 'A', 'F', 'O', 'B', 'E', 'O')), Fraction(1, 20)) 0.0586728720703125
pure 1 ('F', 'B') 638001/1280000 4/15 212667/1600000 0.132916875
pure 1 ('E', 'B') 1/4 17/40 17/160 0.10625
pure 1 ('B', 'F') 638001/1280000 4/15 212667/1600000 0.132916875
pure 1 ('B', 'E') 1/4 17/40 17/160 0.10625
pure 1 ('E', 'F') 310821/1280000 7/12 725249/5120000 0.1416501953125
pure 1 ('F', 'E') 310821/1280000 7/12 725249/5120000 0.1416501953125
pure 1 ('F', 'B', 'E') 1/2 2109/8000 2109/16000 0.1318125
pure 1 ('E', 'F', 'B') 1/2 2109/8000 2109/16000 0.1318125
pure 1 ('B', 'F', 'E') 1/2 6137/24000 6137/48000 0.12785416666666666
pure 1 ('F', 'E', 'B') 1/2 6137/24000 6137/48000 0.12785416666666666
pure 1 ('B', 'E', 'F') 1/2 2109/8000 2109/16000 0.1318125
pure 1 ('E', 'B', 'F') 1/2 6137/24000 6137/48000 0.12785416666666666
motif 2 (Fraction(60081021, 1024000000), 4, (('O',), ('O', 'A', 'F', 'O', 'B', 'E', 'O')), Fraction(1, 20)) 0.0586728720703125
pure 2 ('F', 'B') 1/2 4/15 2/15 0.13333333333333333
pure 2 ('E', 'B') 1/4 17/40 17/160 0.10625
pure 2 ('B', 'F') 1/2 4/15 2/15 0.13333333333333333
pure 2 ('B', 'E') 1/4 17/40 17/160 0.10625
pure 2 ('E', 'F') 1/4 7/12 7/48 0.14583333333333334
pure 2 ('F', 'E') 1/4 7/12 7/48 0.14583333333333334
pure 2 ('F', 'B', 'E') 5/8 2109/8000 2109/12800 0.164765625
pure 2 ('E', 'F', 'B') 5/8 2109/8000 2109/12800 0.164765625
pure 2 ('B', 'F', 'E') 5/8 6137/24000 6137/38400 0.15981770833333334
pure 2 ('F', 'E', 'B') 5/8 6137/24000 6137/38400 0.15981770833333334
pure 2 ('B', 'E', 'F') 5/8 2109/8000 2109/12800 0.164765625
pure 2 ('E', 'B', 'F') 5/8 6137/24000 6137/38400 0.15981770833333334
finite 64 (1.0173125925925925, 11, 1.0173125925925925, 1.8989835061728395, '82598025510', 81192375000) bad []

```


---

## Source small-triple2-functional-obstruction.md

# Small-complement triple-two slack-three profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+3, s=D−1, top numerator profile `{2,2,2,a,D−a,1^(D−6)}` with a=1 at D≥6 or a=2 at odd D≥7. Primitive integral residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient, positive dual and nonnegative integer relation columns supported on at most two rows. Every weighted rooted/cyclic functional graph in this scope exceeds earlier minimum-denominator sparse reference. Combined with generic theorem this closes the triple-two top family; D5 is covered by earlier support-four theorem (and triple-two requires five listed roles if a>1). No dense or private target statement.

## Matched rows and cycle reduction

Let B=D−a, E=2 repeated three times for a1 and four for a2, O=1. For a1 only B may share strict witness with an E, since all remaining pairs have h sum≤D. Signed inverse B j=D−1 has λ_B=−1/D, λ_E=2/D, λ_O=1/D, all upper-safe. On any shared strict E row with E weight M and B weight N, strictness gives N<2M so its signed image positive. If negative at another row with B weight W, integrality gives W≥D+Σ g_k W_k, where g_E=2,g_O=1, and `x≤W/D+(D−1)(W−D)/D<W`. Thus an alternative B witness not overlapping any E strict row; all E/O strict sets pairwise disjoint, matching follows. For a2 no pair can share, matching immediate. Signed inverse B j=(D−1)/2 has g_E=1,g_O=(D+1)/2, upper-safe. In both cases B strong inverse row `B_B≥D+Σg_k W_k`, parent-safe because a*g_k≥k, O ordinary strong. E weak strict `[D+Σ(D−k)W]/2`, leaves exact D/gcd(D,h).

Only a1 E receiving B has slope1/2; E's parent receiving E has slope≥2 (E:(D−2)/2≥2 at D6; B:2; O:D−2). At most one weak B-child edge per cycle, and strict affine intercept gives product of cycle ratios>1 with every deletion slope times other diagonal/weight ratios>1. Hence even when cutting weak edge at attached recipient, diagonal decrease by its affine slope times deleted edge weight pays the negative cycle determinant term. All other slopes≥1; at branch retain weak edge if necessary. Strong bare-cycle cut to leaf D pays cancellation. Rank budget ≤2 (sum over components max(1,leaf count)) follows choosing odd prime p|D where possible, all h units. If D pure power2≥8 choose p2; E leaf D/2 even and all-weak components have all-ones mod2 kernel after dividing congruences by2, every other component contains unit h. Augmented cyclic quotient therefore permits at most two deficiency units. One/two paths after cuts, except possible pure E cycles length 2…3 (a1) or2…4 (a2). Their signed unit-affine lower factor `(D−1)^L+(-1)^(L−1)` follows monotonicity in weights as every weak-to-weak slope≥1. Remaining component must contain strong B/O and at most one leaf, hence cuts to one path. No comparison asserts feasibility of modified graph.

## Exact universal and finite bounds

Normalized s0=1/D, H(E)=2s0,H(O)=s0,H(B)=1−a s0. E unary `(2−H(child))/2`, O unary `2−H(child)`, B→E `1+2s0` (a1) or `1+s0` (a2), B→O `1+s0` or `(3+s0)/2`; leaf `1/gcd(D,h)`. All affine positive. Evaluate compressed one/two-path O-run motifs at endpoints s0=0,1/20, all leaf divisor cases; log concavity gives global normalized scaled minimum `2^(4−K−R) M`, where K special count and R ordinary-run count. Exact minima 179429238261/1638400000000 (a1),3665483010189/65536000000000 (a2), both>.05593. Pure cycles normalized factors bounded below `(19/20)^L−(1/20)^L` for even L or `(19/20)^L` odd, times exact scaled single-path remainder minimum; all >.107. Thus ratio to explicit prior R1 at least `(3665483010189/65536000000000)[1+6/(2D−7)]^(D−5)` after restoring ordinary run factors as before. Degree-eight monotone binomial lower at D101 exceeds one. Exact count-state DP through D150 covers145 a1 and72 a2 cases, no undershoot. Closest a1 lower2205 vs1440 at D6; closest a2 lower38776320 vs38740086 at D9, ratio1.0009353102623468; narrow but exact strict comparison. This proves all declared scopes.

## Appendix: complete exact verifier and output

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

### `math-radio-three-slack-triple2-small/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'BEEE'),(2,'BEEEE')):
 def c(i,j,s,g):
  H={'B':1-a*s,'E':2*s,'O':s}
  if j=='0':return F(1,g if i=='E' else 1)
  if i=='E':return (2-H[j])/2
  if i=='O':return 2-H[j]
  return (1+s if a==1 else (3+s)/2) if j=='O' else (1+2*s if a==1 else 1+s)
 best=None
 for R,bs in motifs(label):
  for s in (F(0),F(1,20)):
   for g in ((1,2) if a==1 else (1,)):
    z=math.prod(c(i,j,s,g) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R)
    if best is None or z<best[0]:best=(z,R,bs,s,g)
 print(a,'paths',best,float(best[0]),flush=True)
 for k in range(2,len(label)):
  s=F(1,20);cyc=(1-s)**k-(s**k if k%2==0 else 0)
  m=min(math.prod(c(i,j,s,g) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(label)-R) for R,bs in motifs(label[:-k],1) for s in (F(0),F(1,20)) for g in ((1,2) if a==1 else (1,)))
  print(a,'pure',k,m,cyc,m*cyc,float(m*cyc),flush=True)

```

### `math-radio-three-slack-triple2-small/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,2,2)),(2,(2,2,2,2))):
 rows=[];bad=[]
 for D in range(6 if a==1 else 7,151):
  if math.gcd(a,D)!=1:continue
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-2-len(label));vals=(1,2,B);cnt=tuple(h.count(i) for i in vals)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in (2,3):return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
  # recursion depth ~D; count state small, Fraction exact.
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
  for k in range(2,len(label)+1):
   for cyc in set(itertools.permutations(label,k)):
    rem=list(cnt)
    for i in cyc:rem[vals.index(i)]-=1
    C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)
    pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure);r=(float(v/ref),D,str(v),ref);rows.append(r)
  if v<=ref:bad.append((D,float(z/ref),float(min(pure)/ref)))
 res.append({'a':a,'cases':len(rows),'min':min(rows),'bad':bad});print(res[-1],flush=True)
print(json.dumps(res,indent=2))

```

### `math-radio-three-slack-triple2-small/probe_log.txt`

```text
1 paths (Fraction(179429238261, 1638400000000), 6, (('O', 'E', 'O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), 1) 0.10951491593078613
1 pure 2 1/4 9/10 9/40 0.225
1 pure 3 1/4 6859/8000 6859/32000 0.21434375
2 paths (Fraction(3665483010189, 65536000000000), 6, (('O', 'B', 'E', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), 1) 0.05593083206465149
2 pure 2 1/8 9/10 9/80 0.1125
2 pure 3 1/8 6859/8000 6859/64000 0.107171875
2 pure 4 3/16 1629/2000 4887/32000 0.15271875

```

### `math-radio-three-slack-triple2-small/finite_log.txt`

```text
{'a': 1, 'cases': 145, 'min': (1.53125, 6, '2205', 1440), 'bad': []}
{'a': 2, 'cases': 72, 'min': (1.0009353102623468, 9, '38776320', 38740086), 'bad': []}
[
  {
    "a": 1,
    "cases": 145,
    "min": [
      1.53125,
      6,
      "2205",
      1440
    ],
    "bad": []
  },
  {
    "a": 2,
    "cases": 72,
    "min": [
      1.0009353102623468,
      9,
      "38776320",
      38740086
    ],
    "bad": []
  }
]

```


---

## Source small-double2-corner-erratum.md

# Exact correction to small-double2 a2 symbolic corner

**Group 13 research grid.** The a2 small-double2 inverse B certificate has `g_E=1`, so its normalized B→E cost is `1+s`, not `1+2s` as printed and used in the original symbolic corner source. The finite count-state verifier used the correct modular inverse already and is unchanged. With the corrected symbolic cost, a2 path corner min is `4946670729/40960000000` rather than `1/8`. The original all-D exclusion remains valid: at D51 the degree-six monotone binomial lower multiplied by the corrected constant is exactly `27462444900192400767669/34118533321891840000000 > 4/5`; every term remains nondecreasing for larger D. The prior odd comparator ratio≤4/5 applies as before. The pure cycle constants and small finite proofs remain unchanged. Thus no scope or conclusion changes; replace the old corner value and degree-four threshold by these corrected expressions.

## Exact corrected source and receipt

### `probe_corrected.py`

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks):
 for R in range(1,len(sp)+blocks+1):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in (range(1,len(seq)+1) if blocks==2 else [len(seq)]):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,mode,g,power):
 H={'O':s,'E':2*s,'B':1-mode*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/2
  return 1+H[b] if mode==1 else (3+s)/2 if b=='O' else 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)
for mode,sp,blocks,power,gs in ((1,'EEB',2,1,(1,2)),(1,'B',1,1,(1,)),(2,'EEEB',2,0,(1,)),(2,'EB',1,0,(1,)),(2,'B',1,-1,(1,))):
 for g in gs:
  best=None;mins=[];S=0
  for R,bs in motifs(sp,blocks):
   z=min(score(s,R,bs,mode,g,power) for s in (F(0),F(1,20)));S+=1
   if best is None or z<best:best=z;mins=[]
   if z==best:mins.append((R,bs))
  print(mode,sp,blocks,g,S,best,float(best),mins[:2])

```

### `probe_corrected_results.txt`

```text
1 EEB 2 1 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'E', 'O', 'B', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O',)])]
1 EEB 2 2 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'E', 'O', 'B', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O',)])]
1 B 1 1 3 1/2 0.5 [(2, [('O', 'B', 'O')])]
2 EEEB 2 1 1136 4946670729/40960000000 0.12076832834472656 [(5, [('O', 'E', 'O'), ('O', 'B', 'E', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'E', 'O'), ('O', 'E', 'O')])]
2 EB 1 1 14 1/4 0.25 [(2, [('O', 'B', 'E', 'O')])]
2 B 1 1 3 3/16 0.1875 [(2, [('O', 'B', 'O')])]

```

```python
from fractions import Fraction as F
import math
z=F(4946670729,40960000000)*sum(F(math.comb(47,k)*4**k,97**k) for k in range(7))
assert z>F(4,5)
print(z)
```

