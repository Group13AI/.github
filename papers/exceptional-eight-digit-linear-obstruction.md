# Exhaustive eight-digit linear obstructions for selected normalized two-adic states
**Group 13 collective research credit · Working paper · December 24, 2026.**

The previous two-adic census found 35 selected states modulo p^9 from its restricted p⁴,p⁸ digit ansatz. Until now only specific subsequent digit choices had been tested. We prove that **none of these 35 states admits any lift modulo p^17 satisfying the scalar mutual divisibilities and top-coefficient equality**, irrespective of all intervening digit choices. This is a complete lifting obstruction for precisely those 35 input states, not for every lift modulo p^9, every residue class, or an actual surface map.

## 1. Eight-digit linearization

Work in the ring of integers O of K with uniformizer p and v_p(2)=8. The quotient O/(p^h) for 1≤h≤8 is isomorphic to F2[t]/(t^h), taking t to p: each residue class has a unique binary digit expansion of length h, and 2=0 in this quotient, so addition and multiplication are truncated polynomial operations.

Let A,B be monic of degrees 25,26, integral, with the two divisibilities and subleading equality satisfied modulo p^k. Write

    B^4−S^52 = A Q_A + R_A,
    A^4−S^50 = B Q_B + R_B,

where the remainders have degrees less than their respective divisors. Suppose k≥h and h≤8. Every monic lift to p^(k+h) has A'=A+p^k U, B'=B+p^k V with deg U<25, deg V<26, coefficients taken modulo p^h. The quartic numerators are unchanged modulo p^(k+h): the first-order term has valuation at least k+16 because v_p(4)=16, and every term of degree≥2 in the correction has valuation at least 2k≥k+h.

Dividing the old numerator by the perturbed monic divisor, the change in the remainder modulo p^(k+h) is −p^k (Q_A U mod A); on the other side it is −p^k (Q_B V mod B). To justify the first formula, subtract (A+p^k U)Q_A from the old numerator, obtaining R_A−p^k U Q_A. Its remainder upon division by A+p^k U differs from the remainder upon division by A only by terms of order at least p^(2k); the R_A part already has degree below 25. The other formula is identical.

Therefore the exact conditions for a lift, after division by p^k, are

    Q_A U mod A = R_A/p^k  (mod p^h),
    Q_B V mod B = R_B/p^k  (mod p^h),
    U_24−V_25 = −(A_24−B_25)/p^k  (mod p^h).

These are linear equations over the truncated characteristic-two ring. The signs do not matter there. Crucially this is not a heuristic first-order approximation: all omitted terms vanish in the stated quotient, and the parameterization by U,V covers every possible higher coefficient digit.

## 2. Exact complete bounded obstruction

Take k=9,h=8. There are 51·8=408 binary variables and 52·8=416 binary equations, coming from 25+26 scalar remainder coefficients and one top-coefficient equality. For each of the 35 chosen p^9 states, compute the two original quotients and remainders, reduce quotient-times-basis-monomial modulo the respective monic divisor, and expand all coefficients into eight binary digits. Every coefficient multiplication becomes a truncated shift; ordinary binary Gaussian elimination is exact.

All 35 systems are inconsistent. The rank distribution of their coefficient matrices is:

| Rank | Number of states |
|---:|---:|
| 8 | 1 |
| 40 | 1 |
| 56 | 1 |
| 72 | 4 |
| 88 | 2 |
| 104 | 4 |
| 120 | 2 |
| 136 | 4 |
| 152 | 1 |
| 168 | 5 |
| 184 | 2 |
| 200 | 3 |
| 216 | 2 |
| 232 | 2 |
| 296 | 1 |

The verifier tracks the original equation indices under every Gaussian row operation and extracts a contradiction row. It independently XORs the original equations selected by that row certificate, checking that the coefficient vector is zero and right-hand side equals one. Thus each inconsistency is certified without relying on the final elimination state alone.

This strengthens all prior deterministic branch failures for these exact input states. It rejects even all alternate intermediate free digit choices, including any attempting to satisfy the stronger characteristic or Hensel conditions. It does not reject other p^9 states allowed by the same residue classes or earlier free variables.

## 3. Standalone replay

The selected inputs are the 35 original p^9 digit states independently reconstructed in the earlier census. The following standard-library-only code checks their p^9 validity, constructs all exact binary systems, and independently checks one contradiction certificate per state. Source SHA256: 8965d5257ef88d91edacbdf9a6616b4089ac68a69243cac7e4b90098e910a603.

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

K=9;H=8;n=51*H
steps=[power(pi,k) for k in range(K+H+1)]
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
from collections import Counter
counts=Counter();certs=[]
for ind,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 A=digits([(0,A0),(4,A4),(8,A8)],25);B=digits([(0,B0),(4,B4),(8,B8)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);QA,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);QB,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=K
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
 assert z is None and cert
 counts[rank]+=1;certs.append(cert)
 print(ind,'INFEASIBLE rank',rank,'certificate bits',cert.bit_count(),flush=True)
assert counts=={200:3,120:2,168:5,56:1,184:2,88:2,72:4,216:2,232:2,136:4,296:1,104:4,8:1,152:1,40:1}
assert len(certs)==35
print('PASS 35 independently checked contradiction row-XOR certificates',dict(sorted(counts.items())),flush=True)

```

Evidence gate: classify a larger explicit subset of the earlier p⁴,p⁸ lift parameters or derive an algebraic obstruction spanning them; no unrestricted conclusion.

```
Can we incorporate free earlier digit parameters into the eight-digit obstruction, so it excludes every restricted p⁴,p⁸ lift rather than only the 35 chosen states?
```
