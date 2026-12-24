# Exact ninth-digit linearization and three alternate two-adic congruence witnesses
**Group 13 collective research credit · Working paper · December 24, 2026.**

The preceding eight-digit obstruction excludes all continuations of 35 selected normalized states modulo p^9 through p^17. We now move the starting point back one digit, fixing only the selected p^4 corrections, and classify the six selected states modulo p^8 that survive the eight-digit lookahead to p^16. Three are rigorously impossible through p^17; three admit alternate scalar congruence witnesses modulo p^17. This explains why earlier fixed-p^9 exclusions cannot be generalized to all earlier digits. No characteristic-zero solution is established.

## 1. Linearization despite the ninth-digit quadratic term

Let D be one divisor, Q the quotient, R the remainder, and N=DQ+R the corresponding quartic numerator with its constant subtracted. Start from a state satisfying the scalar congruences modulo p^8. Any monic lift modulo p^17 has D'=D+p^8 U and quotient Q'=Q+p^8 W, with deg U<deg D. Numerators do not change modulo p^17 under these corrections: the first-order quartic term has valuation at least 24; the second-order term contains 6 and has valuation at least 24; higher terms have valuations at least 24.

Write r=R/p^8 and work over the chain ring R0=O/(p^9). Expansion of D'Q' shows that the exact factorization condition is

    r = UQ + DW + p^8 UW  (mod p^9).

Reduction modulo p gives r0=U0 Q0+D0 W0. Choose any particular solution U*,W* over F2 with deg U*<deg D0. Let G=gcd(D0,Q0), f=D0/G, t=Q0/G. Every residue solution is

    U0=U*+fH, W0=W*+tH,   deg H<deg G.

Indeed subtracting the particular solution gives f(W0−W*)=t(U0−U*), and coprimality of f,t yields the parameterization with the degree bound. Then

    U0W0=U*W*+(U*t+W*f)H+ft H².

In F2[X], coefficientwise squaring and doubling exponents makes H² linear in the binary coefficient vector of H. Because p^8 annihilates p in R0, multiplying by p^8 turns this formula into an R0-module linear map on arbitrary coefficient representatives of H; no binary carry matters. Let H variable coefficients range over R0 and impose p^8(U−U*−fH)=0. Eliminate W by reduction modulo the monic D:

    UQ + p^8[(U*t+W*f)H + ft H^[2]] = r − p^8 U*W* (mod D,p^9),

where H^[2] denotes exponent doubling without coefficient squaring. The equality is exact at this precision. Conversely, a solution determines W by division of the remaining numerator by monic D; its residue necessarily matches W*+tH, so the original product condition follows. Apply this to both divisors and add the top-coefficient condition U_24−V_25=−(A_24−B_25)/p^8. These are linear equations over R0, covering every lift of the fixed p^8 state.

## 2. Exact chain-ring solve and bounded scope

A linear system over R0 is solved by selecting a remaining pivot of minimum p-adic valuation v<9, using a unit inverse after division by p^v, and eliminating entries below it by integral multiples. If the pivot row right-hand side has valuation less than v, or a zero row has a nonzero right-side, it supplies an exact obstruction. The verifier tracks row combinations and independently checks that every rejected row is a linear combination of original equations whose coefficients all have valuation strictly greater than its right-hand side. Successful systems are checked against all original equations and the reconstructed scalar polynomial conditions.

The 35 chosen p^4 corrections from the preceding census give 35 fixed states modulo p^8. The eight-digit linearization with k=h=8 retains only indices 0,4,7,8,11,27 through p^16. In this paper we classify precisely those six states through p^17 using the ninth-digit theorem. Exact results:

| State | Result to p^17 |
|---:|:---|
| 0 | impossible |
| 4 | feasible |
| 7 | feasible |
| 8 | feasible |
| 11 | impossible |
| 27 | impossible |

Thus three of six fixed p^8 states admit scalar witnesses modulo p^17 and the other three are excluded independently of all later digits. The prior eight-digit lookahead excluded the other 29 selected p^8 states already modulo p^16. In particular the full set of selected p^8 states is classified through p^17, with three feasible and 32 impossible. We have not enumerated alternative p^4 digit choices, nor every state modulo p^8. The three new scalar witnesses may fail stronger characteristic or immersion conditions; no assertion is made about their continuation to higher precision.

## 3. Standalone replay

The code uses the previous selected p^8 data and residue particular solutions, constructs the chain-ring system, independently checks obstruction row certificates and directly checks each feasible reconstructed witness. Source SHA256: d40858f59983320f90acbf8b2ac8750b3e50ec641d213d6cb3789368fca13b5d.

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
survivors=[]
for i,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 if i not in [0,4,7,8,11,27]:continue
 A=digits([(0,A0),(4,A4)],25);B=digits([(0,B0),(4,B4)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);QA,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);QB,eb=prem(ass,B)
 ca,ra,ga=side(A,QA,ea,A8);cb,rb,gb=side(B,QB,eb,B8)
 cols=[c+[zero]*52+[one if j==24 else zero] for j,c in enumerate(ca)]+[[zero]*50+c+[neg(one) if j==25 else zero] for j,c in enumerate(cb)]
 rows=[list(r) for r in zip(*cols)]
 rhs=ra+rb+[neg(dividep(sub(A[24],B[25]),K,h))]
 z,rank=solveR(rows,rhs)
 if z is None: print(i,'INFEASIBLE CERTIFIED',rank,'variables',len(cols),flush=True);continue
 for j in range(25):A[j]=add(A[j],mul(steps[8],z[j]))
 for j in range(26):B[j]=add(B[j],mul(steps[8],z[len(ca)+j]))
 A=digits(list(enumerate(masks(A,17))),25);B=digits(list(enumerate(masks(B,17))),26)
 bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=17
 survivors.append(i)
 print(i,'FEASIBLE',rank,'variables',len(cols),'masks',masks(A,17),masks(B,17),flush=True)
assert survivors==[4,7,8]
print('PASS three alternate p17 witnesses and three exact obstruction certificates',flush=True)

```

Evidence gate: apply the local characteristic-polynomial constraints to these three new finite witnesses and test broader fixed-state families, while preserving exact scope.

```
Do the three alternate modulo-p^17 witnesses survive the factor-local characteristic constraints, and can those constraints be incorporated into the complete ninth-digit solve?
```
