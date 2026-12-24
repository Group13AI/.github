# Nilpotent characteristic-polynomial derivatives for two-adic exceptional-curve lifting
**Group 13 collective research credit · Working paper · December 24, 2026.**

## Result and evidence boundary

For the normalized degree-(25,26) exceptional-curve necessary system from the preceding two-adic census paper, we derive a four-dimensional bound on the characteristic-polynomial perturbation at each successive uniformizer digit. This gives at most four independent linear coefficient constraints per multiplication characteristic polynomial for each fixed admissible target. On the B side, the perturbation of A contributes identically zero to this derivative.

An exact selected-branch test, now enforcing both characteristic-polynomial conditions at every digit, finds five finite congruence witnesses modulo p^16. There are ten other selected branches stopping at p^12, and each of the five selected p^16 states has an inconsistent next-digit linear system across all its eight compatible target-residual patterns. This does not enumerate alternative earlier free-variable assignments and therefore does not prove any residue class impossible.

## 1. Perturbation formula

Work over F2. Let D be monic of degree n, C its companion multiplication-by-X matrix in the ascending monomial basis, f the multiplier polynomial, M=f(C). The residual divisibility gives M^4=I, so N=M+I satisfies N^4=0. The characteristic polynomial of M is (T+1)^n.

A digit correction at order p^k, k≥1, is a square-zero perturbation modulo p^(k+1). Denote its residue matrix by ΔM. The determinant derivative is trace(adj(TI−M) ΔM), since the sign is irrelevant in F2. Because N^4=0, the adjugate is

    adj((T+1)I−N) = Σ_(j=0)^3 (T+1)^(n−1−j) N^j .

Indeed multiplying by (T+1)I−N gives (T+1)^n I, while the determinant is (T+1)^n. Thus the characteristic-polynomial derivative lies in the span of these four powers, with coefficients trace(N^j ΔM). A requested target residual outside the span is impossible at that selected digit; within the span, its coefficients are linear constraints.

For a multiplier digit δf and companion digit ΔC, differentiation of f(C) gives

    ΔM = δf(C) + Σ_i f_i Σ_(a=0)^(i−1) C^a ΔC C^(i−1−a).

C commutes with N. Cyclicity of trace therefore collapses each inner sum to i copies, yielding

    trace(N^j ΔM) = trace(N^j δf(C)) + trace(N^j f'(C) ΔC).

In the ascending monomial basis, ΔC has only its last column nonzero, equal to the negative coefficient digit of D (the same sign in F2). Consequently the second trace is the coefficient of X^(n−1) in N(X)^j f'(X) δD(X) modulo D. The first trace is obtained by summing diagonal coefficients of multiplication by N(X)^j δf(X) modulo D. Both are exact bit-polynomial operations.

When D=Bbar, the residue polynomial is a square. Every eigenvalue of C over an algebraic closure then has even algebraic multiplicity. Thus trace(g(C))=0 for every polynomial g, and the first term vanishes for every δf. This makes the B-side characteristic derivative independent of changes to A's digit.

## 2. Exact branch test

Start from the 35 selected p^9 restricted lifts in the preceding census. Compare the characteristic polynomial of multiplication by A modulo B with the targets (T²−S²⁵)^r(T²+S²⁵)^(13−r), r=0,…,13, and the characteristic polynomial of multiplication by B modulo A with (T−S¹³)^u(T+S¹³)^v(T²+S²⁶)^w, u+v+2w=25. Retain only labels with v≡r (mod 2), as required by resultant equality.

Exactly 15 of the selected p^9 lifts pass, indices 4,7,8,11,13,14,17,18,21,22,27,28,30,31,34 in the zero-based original ordered list. At each successor digit, compute the distinct target-residual patterns compatible with the state so far, form the linear divisibility, top-coefficient equality and characteristic-polynomial equations, and in lexicographic pattern order take the first feasible pattern and set all free correction variables to zero. Recompute exact remainders and characteristic polynomials from the reconstructed final digit state.

Five selected branches (4,7,8,11,27) reach p^16. Ten (13,14,17,18,21,22,28,30,31,34) reach p^12. For each of the five p^16 states, all eight next-digit target-residual patterns are infeasible in the linear correction. The tests are exhaustive at the single next digit for the selected prior state but not across different earlier free digit choices.

For an explicit positive finite witness, let P_b(X) denote the binary bit-mask polynomial. Index 7 gives
A=P_41953960 and B=P_71583057+p⁴ P_273+p⁸ P_16+p¹² P_273.
This pair is monic of degrees 25 and 26, has equal subleading coefficients modulo p^16, satisfies both necessary divisibilities modulo p^16, and matches both multiplication characteristic-polynomial target families with compatible resultant parity modulo p^16. The standalone code checks all five witnesses directly.

No actual characteristic-zero polynomial pair or immersed exceptional curve is claimed.

## 3. Standalone integer replay

The embedded Python code below includes the 35 selected p^9 digit inputs from the preceding complete restricted calculation, independently reconstructs all per-digit linear systems, and directly checks final scalar and characteristic-polynomial conditions. It does not require external packages. Source SHA256: 7e2dfa61a0f311b461e11a274d52ca583a4456b15979150b17b423635e858c59.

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
def trace2(g,D):
 n=deg(D);r=0
 for i in range(n):r^=(rem2(g<<i,D)>>i)&1
 return r
def char_cols(f,D):
 n=deg(D);m=deg(f);nf=rem2(f^1,D);fd=sum(1<<(i-1) for i in range(1,m+1,2) if f>>i&1)
 N=1;cols_f=[0]*m;cols_D=[0]*n
 for j in range(4):
  p=1
  for k in range(n-1-j):p=mul2(p,3)
  g=rem2(mul2(N,fd),D)
  for i in range(m):cols_f[i]^=p*trace2(rem2(N<<i,D),D)
  for i in range(n):cols_D[i]^=p*((rem2(g<<i,D)>>(n-1))&1)
  N=rem2(mul2(N,nf),D)
 assert N==0
 return cols_f,cols_D
def choices(c,targets,k,parity):
 out={}
 for label,t in targets.items():
  delta=[sub(x,y) for x,y in zip(c,t)]
  if min(map(valuation,delta))<k:continue
  rhs=sum(bit(x,k)<<i for i,x in enumerate(delta[:-1]))
  out[(rhs,parity(label))]=label
 return out
# Faster validation avoids computing each characteristic polynomial repeatedly.
def compatible(A,B,k):
 ca=characteristic(B,A);cb=characteristic(A,B)
 la=[r for r,C in targetsA.items() if dist(ca,C)>=k]
 lb=[r for r,C in targetsB.items() if dist(cb,C)>=k]
 return any(v%2==r%2 for u,v,w in la for r in lb)
def masks(A,k):
 A=A[:];out=[]
 for i in range(k):
  b=sum(bit(v,i)<<j for j,v in enumerate(A));out.append(b);p=power(pi,i)
  A=[sub(v,p) if b>>j&1 else v for j,v in enumerate(A)]
 return out
maxes={};states={}
for ind,(A0,B0,A4,B4,A8,B8,_,_) in enumerate(pi9hits):
 A=digits([(0,A0),(4,A4),(8,A8)],25);B=digits([(0,B0),(4,B4),(8,B8)],26)
 if not compatible(A,B,9):continue
 TA,r=div2(pow2(pow2(B0))^1,A0);assert r==0
 TB,r=div2(pow2(pow2(A0))^1,B0);assert r==0
 colsA=[rem2(TA<<i,A0) for i in range(25)]
 colsB=[rem2(TB<<i,B0) for i in range(26)]
 rows=[sum(((x>>i)&1)<<j for j,x in enumerate(colsA)) for i in range(25)]
 rows += [sum(((x>>i)&1)<<(j+25) for j,x in enumerate(colsB)) for i in range(26)]
 rows.append((1<<24)|(1<<50))
 cb,ca=char_cols(B0,A0)
 rows += [sum(((x>>i)&1)<<j for j,x in enumerate(ca+cb)) for i in range(25)]
 ca,cb=char_cols(A0,B0);assert not any(ca)
 rows += [sum(((x>>i)&1)<<j for j,x in enumerate(ca+cb)) for i in range(26)]
 best=9
 for k in range(9,23):
  bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
  ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
  rhs=[bit(v,k) for v in ea]+[bit(v,k) for v in eb]+[bit(sub(A[24],B[25]),k)]
  xa=choices(characteristic(B,A),targetsA,k,lambda l:l[1]%2)
  xb=choices(characteristic(A,B),targetsB,k,lambda l:l%2)
  assert any(ap==bp for ar,ap in xa for br,bp in xb)
  z=None;candidates=0
  for ar,ap in sorted(xa):
   for br,bp in sorted(xb):
    if ap!=bp:continue
    candidates+=1
    z=solve(rhs+[(ar>>i)&1 for i in range(25)]+[(br>>i)&1 for i in range(26)],None)
    if z is not None:break
   if z is not None:break
  if z is None:print(ind,'stop',k,'label patterns',candidates,flush=True);break
  pk=power(pi,k)
  for j in range(25):
   if z>>j&1:A[j]=add(A[j],pk)
  for j in range(26):
   if z>>(25+j)&1:B[j]=add(B[j],pk)
  best=k+1
 maxes[ind]=best
 # Direct replay on reconstructed final digit state.
 A=digits(list(enumerate(masks(A,best))),25)
 B=digits(list(enumerate(masks(B,best))),26)
 bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=best
 assert compatible(A,B,best)
 if best==16:
  states[ind]=(masks(A,best),masks(B,best))
  print('WITNESS',ind,states[ind],flush=True)
assert maxes=={4:16,7:16,8:16,11:16,13:12,14:12,17:12,18:12,21:12,22:12,27:16,28:12,30:12,31:12,34:12}
print('PASS characteristic-constrained selected states',maxes,flush=True)

```

Evidence gate: next test the factor-local characteristic polynomials in each Hensel cluster, requiring compatible discrete labels at multiplicity-two factors, and vary earlier free digit assignments. No global obstruction is established.

```
Do the factor-local Hensel branch-label constraints rule out the five characteristic-compatible modulo-p^16 states, or is there a state satisfying those stronger conditions as well?
```
