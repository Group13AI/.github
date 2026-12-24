# One-low four-high nonsingular branch excluded at thirty-one midpoint valuations

**Group 13 collective credit · Working paper · December 24, 2026.** Exact vector-parity covariance and doubleton obstruction; not externally peer reviewed.

[Thirty-one midpoint bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md) · [Five-high branch](r8-positive37-one-zero-thirtyone-midpoint-five-high-exclusion.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 reduction with exactly31 midpoint valuations, one low and four high valuations, a nonsingular residue at every midpoint is impossible. Singular midpoint cases and other size/rank cases remain open.

The four high references have nondegenerate high Gram C of rank4 (rank bound for four high nodes). Their pairings are 3±theta, theta²=6. The sole low scaled reference L is nonzero isotropic and perpendicular to highs. In the nonsingular hypothesis 36 nonzero orthogonal features force full ordinary residue rank seven. The normal complement to highs is nondegenerate rank3; choose hyperbolic L,N and perpendicular unit T. Every midpoint projection Z=C^-1 q for q∈{3±theta}⁴ has norm n, and normal vector Y=aL+bN+dT with norm C0=1−n; the low pairing b=theta*omega, u=omega²!=0. There are16 high projection classes q.

## 1. Full mass Walsh and vector odd parity

The nonsingular feature covariance identity from previous papers applies. Because there are only four high sign variables, its feature functionals of degree≤4 determine every Walsh coefficient of class mass B_q=sum b_weight. Invert the 16×16 sign transform exactly over F49. For all six high Gram permutation/Frobenius canonical classes, all sixteen B_q are nonzero. Thus every class occupied; with31 nodes there is at least one singleton.

For each linear normal coordinate functional ell_W(X)=<W,X> with W perpendicular to high span (use basis L,N,T), apply covariance using ell_W times product of ≤3 high normalized signs. Such expression factors into one feature functional ell_W times at most one high sign and another high-sign product of at most two; constants represented by norm trace. The low reference projector contributes zero because its scaled feature linear component is zero and its high pairing is zero. High references are perpendicular to W. The quadratic and linear inverse-metric contractions also vanish, since W perpendicular to every high reference. Thus every degree≤3 Walsh coefficient of the weighted normal vector sums is zero, componentwise; the verifier computes all these zero expressions directly for L,N,T.

Consequently the 16 class weighted normal vectors are parity times one common vector W0:
    sum_class b_weight*Y = chi(q)*W0.
Likewise weighted low-scale moment sum b_weight*omega = chi(q)*T0, using b_normal=theta*omega. Both formulas hold over any finite extension as Walsh transform invertible. No assumption is made about the actual individual defect field degree.

Select one singleton class i. Its mass B_i is its node weight, so u_i²=B_i^-1−5!=0. If C_i=1−n_i then W0²=B_i²*C_i and T0^4=B_i^4*u_i²=B_i³−5B_i⁴. There are at most two choices of T0²=B_i²*u_i in F2401. For any other singleton class j it must satisfy both
    B_j²*C_j=W0²,    B_j³−5B_j⁴=T0⁴.
Its actual normal vector equals chi_j*W0/B_j, and u_j=T0²/B_j². Therefore any pair of singleton classes j,k has ordinary inner product
    c=<Z_j,Z_k> + chi_j*chi_k*W0²/(B_j*B_k),
and u_j*u_k=T0⁴/(B_j²*B_k²). All these values lie in F49. The singleton type graph is now an exact graph on eligible classes, no unknown normal directions. The actual singleton set is a clique containing the chosen anchor i.

## 2. Doubleton necessary polynomial certificate

Consider any class with exactly two nodes with scales x,y, u1=x²,u2=y², weights b1=(5+x⁴)^-1,b2=(5+y⁴)^-1. Set p=x+y, q=x*y!=0, P=p², R=x⁴+y⁴=P²−4Pq+2q², and D=(5+x⁴)(5+y⁴)!=0. Its fixed mass B=b1+b2 and parity-weighted low moment T=chi*T0 give
    B*D=10+R,
    T*D=p*(5+q*(P−3q)),
    D=25+5R+q⁴.
If its normal vectors have common squared norm C and weighted vector sum chi*W0, their normal inner product equals C+(W0²−C*B²)/(2b1b2), by expanding the square of that sum. High projections coincide with norm n=1−C. Hence their full ordinary inner product
    c=1+H*D,    H=(W0²−C*B²)/2.
The pair equation P_kernel(c)=-2q² gives polynomial
    3+6H*D+2H²*D²+2q²=0.

For B!=1/5, solve D=(q⁴−25)/(1−5B), R=B D−10. Treat these as polynomials in q. Set L=4q, J=R−2q², A=5−3q². The relation P²=L P+J and squared odd-moment identity
    P*(A+qP)²−T0²*D²=0
give after reduction modulo P²−L P−J the linear equation rem_L*P+rem_J=0, with
    rem_L=q²*(L²+J)+2q*A*L+A²,
    rem_J=q²*L*J+2q*A*J−T0²*D².
Eliminate P by resultant rem_J²+L*rem_L*rem_J−J*rem_L²=0 (valid also when rem_L=0). Compute exact gcd of this polynomial and the pair polynomial in q over F2401. Remove every factor supported solely on q=0 or D=0, invalid in an actual finite pair. If no nonconstant factor remains, the class cannot have exactly two nodes. If B=1/5, or both polynomials vanish identically, or nontrivial common roots remain, conservatively allow a doubleton. No sufficiency is inferred. The test is therefore valid over arbitrary algebraic residue extensions. The verifier checks 200 synthetic positive algebra controls constructed from actual nonzero scales and compatible c, confirming none are falsely eliminated.

## 3. Weighted singleton count

For each possible singleton anchor class i and both norm-scale signs u_i, compute all eligible singleton classes and their exact graph from Section1. Separately test each of the16 classes for doubleton impossibility with Section2. Let F be number of classes where a doubleton is impossible. Every occupied class starts at count≥2, or≥3 if doubleton impossible, unless it is a singleton. Thus baseline32+F can be reduced by singleton weight1 for each ordinary class and weight2 for each doubleton-impossible class. The exact maximum weighted clique containing the chosen anchor bounds total possible singleton savings. All16 classes have nonzero mass, so none may be discarded. This is a valid lower bound even if a class with more than two nodes has further constraints.

The six canonical high Gram classes (four-vertex alpha/beta graphs up to permutation and conjugation) are exhausted. Exact minimum node lower bounds by Gram: 38 (two),41 (one),46 (three). All exceed31. No exceptions. Consequently the nonsingular one-low four-high branch at31 is excluded. The singular midpoint branch requires additional pole-aware odd/vector moment analysis; this paper makes no claim about it.

## Standalone exact verifier

The standard-library verifier below constructs all reference covariance equations, checks the odd-vector zero Walsh coefficients, exact graph weighted clique bound, polynomial gcd certificate and positive algebra controls.
```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

exec(open('explore_m30_mixed_feature_rank.py').read().split('def rank_coeff')[0])
from itertools import permutations
P=[(i,j)for i in range(7)for j in range(i,7)]
def refs():
 hp=list(combinations(range(4),2));seen=set()
 for bits in product((10,45),repeat=6):
  C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(4))for flip in(0,1))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0]*3 for row in C]+[[0]*4+[0,1,0],[0]*4+[1,0,0],[0]*4+[0,0,1]]
  ref=[]
  for i in range(4):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*4+[1,0,0],0,1,1))
  yield G,ref
def calc(G,ref):
 tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(P):
  for w,(k,l)in enumerate(P):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 zz=[]
 for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))
 def pair(i,j):
  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]
 def high(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 def odd(S):
  if not S:return [0]*28+[MUL[INV[7]][v]for v in G[4]]+[0]
  j=S[0];return [MUL[INV[6]][v]for v in pair(4,j)]+[MUL[INV[6]][NEG[MUL[3][v]]]for v in G[4]]+[0]
 def cov(a,b):
  v=dot(a,[dot(row,b)for row in Mi])
  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
  return v
 wm={};om={}
 for d in range(5):
  for J in combinations(range(4),d):wm[J]=cov(high(J[:2]),high(J[2:]))
 for d in range(4):
  for J in combinations(range(4),d):om[J]=cov(odd(J[:1]),high(J[1:]))
 assert all(x==0 for x in om.values())
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 B=[MUL[INV[16%7]][dot(list(wm.values()),[ch(s,J)for J in wm])]for s in product((1,6),repeat=4)]
 return B

from functools import lru_cache
# Invariant high covariance gives each normal linear weighted moment parity line.
# Independently verify for all three normal coordinate functionals using the same full M.
def odd_all(G,ref):
 tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(P):
  for w,(k,l)in enumerate(P):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 zz=[]
 for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))
 def pair(i,j):
  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]
 def high(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 def odd(w,S):
  if not S:return [0]*28+G[w]+[0]
  j=S[0];return [MUL[INV[7]][v]for v in pair(w,j)]+[MUL[INV[7]][NEG[MUL[3][v]]]for v in G[w]]+[0]
 def cv(a,b):
  v=dot(a,[dot(row,b)for row in Mi])
  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
  return v
 for w in (4,5,6):
  for d in range(4):
   for J in combinations(range(4),d):assert cv(odd(w,J[:1]),high(J[1:]))==0
# F2401 arithmetic
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr

ZERO=(0,0);ONE=(1,0)
def tr(a):
 a=list(a)
 while a and a[-1]==ZERO:a.pop()
 return a
def pa(a,b):
 c=[ZERO]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ea(c[i],x)
 return tr(c)
def pm(a,b):
 if not a or not b:return []
 c=[ZERO]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ea(c[i+j],em(x,y))
 return tr(c)
def ps(a,s):return tr([em(x,s)for x in a])
def pd(a,b):
 a=tr(a);q=[ZERO]*max(0,len(a)-len(b)+1);v=ei(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=em(a[-1],v);q[k]=t
  for j,x in enumerate(b):a[k+j]=ea(a[k+j],en(em(t,x)))
  a=tr(a)
 return tr(q),a
def gcd(a,b):
 while b:a,b=b,pd(a,b)[1]
 return ps(a,ei(a[-1]))if a else []
@lru_cache(None)
def dbl(B,T2,W2,C):
 # Conservatively allow special 1−5B=0 cases.
 den=ADD[1][NEG[MUL[5][B]]]
 if not den:return True
 D=ps([e49(3),ZERO,ZERO,ZERO,ONE],e49(INV[den])) # q^4−25 = q^4+3
 R=pa(ps(D,e49(B)),[e49(4)]) # B*D−10 = B*D+4
 H=em(e49(INV[2]),ea(W2,en(e49(MUL[C][MUL[B][B]]))))
 Pair=pa(pa([e49(3),ZERO,e49(2)],ps(D,em(e49(6),H))),ps(pm(D,D),em(e49(2),em(H,H))))
 Lf=[ZERO,e49(4)];Jf=pa(R,[ZERO,ZERO,e49(5)]) # R−2q²
 A=[e49(5),ZERO,e49(4)];q2=[ZERO,ZERO,ONE]
 L=pa(pa(pm(q2,pa(pm(Lf,Lf),Jf)),ps(pm(pm([ZERO,ONE],A),Lf),e49(2))),pm(A,A))
 J=pa(pa(pm(pm(q2,Lf),Jf),ps(pm(pm([ZERO,ONE],A),Jf),e49(2))),ps(pm(D,D),en(T2)))
 Res=pa(pa(pm(J,J),pm(pm(Lf,J),L)),ps(pm(Jf,pm(L,L)),e49(6)))
 g=gcd(Pair,Res);bad=pm([ZERO,ONE],D)
 if not g:return True
 while len(g)>1:
  h=gcd(g,bad)
  if len(h)<=1:break
  g,r=pd(g,h);assert not r
 return len(g)>1
# Synthetic positive controls for pair resultant: choose scales, valid c roots,
# then W² so the specified pair geometry obeys weighted-normal norm equation.
checks=0
for x,y in product(range(1,49),repeat=2):
 u=MUL[x][x];v=MUL[y][y];d1=ADD[5][MUL[u][u]];d2=ADD[5][MUL[v][v]]
 if not d1 or not d2:continue
 b1,b2=INV[d1],INV[d2];B=ADD[b1][b2];T=ADD[MUL[b1][x]][MUL[b2][y]]
 if not B or not T:continue
 Q=MUL[MUL[x][y]][MUL[x][y]];disc=ADD[3][NEG[MUL[4][Q]]]
 c=em(ea(e49(6),ROOT2[disc]),e49(INV[2]));C=4
 W2=ea(e49(MUL[C][MUL[B][B]]),em(e49(MUL[2][MUL[b1][b2]]),ea(c,e49(6))))
 assert dbl(B,e49(MUL[T][T]),W2,C)
 checks+=1
 if checks>=200:break
print('synthetic algebra controls',checks,flush=True)

def maxweight(adj,w,anchor):
 ids=adj[anchor];best=0
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  j=max((i for i in range(len(adj))if mask>>i&1),key=lambda i:(mask&adj[i]).bit_count())
  return max(rec(mask^(1<<j)),w[j]+rec(mask&adj[j]))
 return w[anchor]+rec(ids)
stats=Counter();bounds=Counter();ex={}
for G,ref in refs():
 odd_all(G,ref);B=calc(G,ref);assert all(B);C0=[row[:4]for row in G[:4]];D=inv(C0)
 S=list(product((1,6),repeat=4));par=[(1 if s.count(6)%2==0 else 6)for s in S]
 Q=[tuple(10 if a==1 else 45 for a in s)for s in S];Z=[tuple(dot(row,q)for row in D)for q in Q];norm=[dot(q,z)for q,z in zip(Q,Z)];C=[ADD[1][NEG[n]]for n in norm]
 record=[]
 for i,b in enumerate(B):
  u2=ADD[INV[b]][NEG[5]]
  if not u2:continue
  T4=MUL[MUL[b][b]][MUL[MUL[b][b]][u2]];W2=MUL[MUL[b][b]][C[i]]
  eligible=[j for j,z in enumerate(B)if MUL[MUL[z][z]][MUL[z][ADD[1][NEG[MUL[5][z]]]]]==T4 and MUL[MUL[z][z]][C[j]]==W2]
  assert i in eligible
  for u in set((ROOT2[u2],en(ROOT2[u2]))):
   T2=em(e49(MUL[b][b]),u);fail=[not dbl(z,T2,e49(W2),c)for z,c in zip(B,C)]
   A=[0]*len(eligible);w=[2 if fail[j]else 1 for j in eligible]
   for j,k in combinations(range(len(eligible)),2):
    p,q=eligible[j],eligible[k]
    c=ADD[dot(Q[p],Z[q])][MUL[MUL[MUL[par[p]][par[q]]][W2]][INV[MUL[B[p]][B[q]]]]]
    U=MUL[T4][INV[MUL[MUL[B[p]][B[p]]][MUL[B[q]][B[q]]]]]
    if ep(e49(c))==e49(MUL[5][U]):A[j]|=1<<k;A[k]|=1<<j
   lower=32+sum(fail)-maxweight(A,w,eligible.index(i));record.append(lower);stats[sum(fail),len(eligible),lower]+=1
   if lower<=31:ex.setdefault(lower,(G,B,i,u,fail,eligible))
 bounds[min(record)]+=1;print('block lower',min(record),flush=True)
print('stats',stats,'bounds',bounds,'exceptions',ex)

assert checks==200 and bounds==Counter({46:3,38:2,41:1}) and not ex

```

## Next falsifiable question

Can a similar parity normal-vector argument survive singular pole groups in the one-low four-high branch, or do their derivative contributions create a genuine new feasible residue pattern? Evidence must first establish exact group integrality and the correct finite part of the odd moments, rather than reuse the nonsingular equation unmodified.

```
What are the exact pole corrections to the three normal-vector Walsh parity moments, and do they still enforce the weighted singleton/doubleton lower bound?
```
