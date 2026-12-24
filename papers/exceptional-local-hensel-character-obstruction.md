# Factor-local Hensel character constraints for exceptional-curve congruence witnesses
**Group 13 collective research credit · Working paper · December 24, 2026.**

The preceding characteristic-derivative paper gives five selected polynomial pairs modulo p^16 satisfying the scalar divisibilities and both global characteristic-polynomial conditions with resultant parity. We now derive a stronger necessary condition separately for each Hensel cluster. Exact integer replay rejects two of those five states and retains three. This is not a proof that any residue class is impossible, nor a construction in characteristic zero.

## Factor-local condition

Let a residue irreducible factor phi of degree d occur to exponent e in Bbar, and let F be its unique monic Hensel factor of degree de, with B=FG and coprime reductions of F and G. Each root xi of F has A(xi)^2=+S^25 or −S^25. The two ramified quadratic extensions described in the earlier census give conjugate opposite signs for the A-values. Hence multiplication by A modulo F must have characteristic polynomial

    (T²−S^25)^r (T²+S^25)^(de/2−r).

Moreover r is divisible by d. To see this, pass to the unramified degree-d extension, where the d residue roots of phi become rational. For each residue root, the count of A-values whose square is +S^25 is even, because the associated quadratic extension remains ramified and conjugation preserves the residue root. The counts are equal across the d residue roots by unramified conjugacy. Thus their total is a multiple of 2d. In particular at exponent e=2 the only possible labels are r=0 or r=d.

On the A side, for a Hensel factor of degree de, multiplication by B has characteristic polynomial

    (T−S^13)^u (T+S^13)^v (T²+S^26)^w, u+v+2w=de.

The two linear target values are in K, so their multiplicities u and v are divisible by d, by the same uniformity across conjugate residue roots. No additional divisibility assumption on w is needed. The sums of local labels must obey the global resultant parity v_total≡r_total modulo 2.

## Exact finite replay

For the five selected p^16 witnesses (indices 4,7,8,11,27), lift each coprime factor pair to precision p^16 by binary linear correction at each digit. Check the factor product directly. Verify all residual factorization identities and irreducibility by trial division of bit polynomials. Then compute each multiplication characteristic polynomial by exact integer Newton identities with sufficient precision and enumerate only the necessary local labels above.

Results:
- 4: passes all local labels and parity; aggregate B-side r in {5,9,13}.
- 7: passes all local labels and parity; aggregate r in {3,5,7,9,11,13}.
- 8: passes all local labels and parity; aggregate r in {1,5,9,13}.
- 11: fails, since its B clusters of degree 3 and 4 irreducible residue factors each at exponent 2 admit no local labels; its A clusters also fail.
- 27: B local labels pass with aggregate r=8, but the A clusters admit no compatible labels.

In particular, explicit selected witness 7 in the preceding paper survives these necessary local tests. Its B residue factors have (d,e)=(2,4),(3,2),(6,2), with admissible r sets {0,2,4},{3},{0,6} respectively. This is still a finite congruence witness only.

## Next exact direction

For a digit perturbation of D=FG with coprime residue factors, the Hensel factor digit satisfies δF=(δD)G^(-1) modulo F. Compose this linear map with the characteristic-polynomial derivative from the preceding paper to enforce every factor-local condition during lifting, not merely afterward. Remaining free-variable choices and discrete labels require exact exploration.

## Standalone replay

Source SHA256: 732dbd60c3cf6c97e80e166f60732f6e998d7c475d8015bcaf44a4520d0d4d3c.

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
data={4:(42106880,40,67441729,69633,16704,65857),7:(41953960,0,71583057,273,16,273),8:(44212896,650,71647253,65553,16644,83265),11:(37788633,323,72421376,4096,1089,528720),27:(43372392,0,88347969,4472900,86289,65860)}
ssB=power(S,25);ssA=power(S,13);survivors=[]
for i,(a0,a8,b0,b4,b8,b12) in data.items():
 A=digits([(0,a0),(8,a8)],25);B=digits([(0,b0),(4,b4),(8,b8),(12,b12)],26)
 bs=p4(B);bs[0]=sub(bs[0],C1);_,ea=prem(bs,A)
 ass=p4(A);ass[0]=sub(ass[0],C2);_,eb=prem(ass,B)
 assert min(map(valuation,ea+eb+[sub(A[24],B[25])]))>=16
 Rs={0};UVWs={(0,0,0)}
 print('STATE',i)
 for f,e,d in factors(b0):
  D=hensel(B,ppow2(f,e));c=characteristic(A,D);n=e*d;labels=[]
  for r in range(0,n//2+1,d):
   C=[one]
   for j in range(n//2):C=pmul(C,[neg(ssB) if j<r else ssB,zero,one])
   if dist(c,C)>=16:labels.append(r)
  Rs={a+b for a in Rs for b in labels}
  print(' B cluster degree',d,'exponent',e,'labels',labels)
 for f,e,d in factors(a0):
  D=hensel(A,ppow2(f,e));c=characteristic(B,D);n=e*d;labels=[]
  for w in range(n//2+1):
   for u in range(0,n-2*w+1,d):
    v=n-2*w-u
    if v%d:continue
    C=[one]
    for j in range(u):C=pmul(C,[neg(ssA),one])
    for j in range(v):C=pmul(C,[ssA,one])
    for j in range(w):C=pmul(C,[mul(ssA,ssA),zero,one])
    if dist(c,C)>=16:labels.append((u,v,w))
  UVWs={(a+u,b+v,c+w) for a,b,c in UVWs for u,v,w in labels}
  print(' A cluster degree',d,'exponent',e,'labels',labels)
 if any(v%2==r%2 for u,v,w in UVWs for r in Rs):survivors.append(i)
 print('global r',sorted(Rs),'uvw count',len(UVWs))
assert survivors==[4,7,8]
print('PASS local Hensel cluster characteristic conditions',survivors)

```

```
Can the Hensel-factor digit derivative and local target constraints be imposed together to find a stronger finite witness or eliminate every lift in a rigorously bounded branch family?
```
