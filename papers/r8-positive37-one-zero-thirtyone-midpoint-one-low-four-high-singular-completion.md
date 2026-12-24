# Completion of the one-low four-high branch at thirty-one midpoint valuations by pole-stable vector parity

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local singular residue and covariance obstruction; not externally peer reviewed.

[Thirty-one midpoint bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md) · [One-low four-high nonsingular vector parity/doubleton theorem](r8-positive37-one-zero-thirtyone-midpoint-one-low-four-high-nonsingular.md) · [Pole-stable high mass lemma](r8-high-walsh-mass-pole-aggregation-lemma.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 branch, exactly thirty-one midpoint valuations with one low and four high valuations are impossible. The preceding nonsingular paper excluded all nonsingular supports; this paper excludes the singular supports. No global m≥32 conclusion.

## 1. Singular anchor geometry and finite supports

The four high references have rank4 and Gram C with diagonal1 and off-diagonal 3±theta (theta²=6), and the sole low vector L is nonzero isotropic perpendicular to their span. Every midpoint projection Z=C^-1 q, q in the sixteen high sign patterns, has norm n. In the at-most-three-dimensional orthogonal complement to highs (pad if smaller), choose a hyperbolic pair L,N and perpendicular unit T. Write
    X=Z+aL+bN+dT, u=omega²!=0, b=theta*omega, 2ab+d²=1−n.
A singular anchor u0=3 or4 has b0!=0. The normal shear fixing L,
    b'=b, d'=d+t*b, a'=a−t*d−(t²/2)*b,
preserves all normal inner products and low pairing. Thus set d0=0. Global low/normal reorientation permits choosing omega0 sign, and simultaneous defect sign reversal with normal rescaling (as in prior papers) allows u0=3. Then b0=theta*omega0, a0=(1−n0)/(2b0).

A singular companion has u=3 or4, omega one of its F49 square roots, b=theta*omega and pairing c∈{1,5} if same defect sign, {2,4} if opposite. With g=<Z,Z0>,
    a=(c−g−a0*b)/b0, d²=1−n−2ab.
The two square roots of d² lie in F2401. All singular types finite irrespective of extension degree. The exact high Gram census uses six permutation/Frobenius classes, and automorphism anchor reduction gives50 anchor representatives. Full pair graph maximal anchored cliques have up to eight distinct singular geometric types but **at most four distinct high projection classes**. This latter fact, not a repeat multiplicity cap, is the key count. Every actual singular support belongs to a subset of one such clique; no finiteness of nonsingular companions is required.

For every maximal singular clique group types by (u,q), the defect residue sign and high projection tuple; the low pairing square-root sign and normal coordinates are not part of this grouping. For the group high sign pattern let chi_J be the Boolean character on any subset J of the four high indices. Exact residue column matrices
    mass: (chi_J(q), u*chi_K(q)) for |J|<=4, |K|<=2;
    odd normal: (chi_J(q), u*chi_K(q)) for |J|<=3, |K|<=1
both have full column rank for every maximal clique (and hence every subset of types after grouping). A simpler scalar/low/high row aggregate matrix can be rank deficient, so we specifically use the stronger covariance matrices, not that weaker test.

## 2. Integral mass and normal-vector groups via exact feature covariance

For the exact scaled feature vectors up to finite extension, write
    z_i=(X_i⊗X_i, lambda_i X_i, xi_i).
For middle/high nodes X_i is the ordinary unit vector, lambda=1, xi=t_i. For the low node delta=1/sqrt(t_l), X_l=delta times its ordinary vector, lambda=delta, xi=delta²*t_l=1. The exact bilinear feature metric has quadratic part (9/2) tr(AB)−(1/2) tr(A)tr(B), linear ordinary and scalar one. Its feature Gram is diagonal with middle/high entries5+t_i² and low entry delta⁴*(5+t_l²); all nonzero. The exact feature matrix is square invertible and covariance inverse exists. The low coefficient delta^-4*b_l=t_l²*b_l is integral with residue1. The inverse quadratic contraction is (2/9)tr(AB)+(1/9)tr(A)tr(B), with unit denominators. Thus evaluation on reference pairing functionals with integral ordinary Gram entries has integral right hand sides, even if the ordinary residue metric drops rank. This is the invariant covariance argument in the pole-stable high-sign lemma.

For singular group g=(u,q) choose exact root t0²=-5 matching u and high pairing roots c_ref matching each q_j. Those roots depend only on (u,q), not the low pairing root or normal geometry. As established,
    b_i*(c_ij-c_ref,j)=−t_Hj/[(t_i+t0)*((9/2)*(c_ij+c_ref,j)+1)]
has positive valuation. The factor in the denominator is unit; t_Hj has positive valuation. Also t_i*b_i=t0*b_i+1/(t_i+t0).

Choose high sign polynomial functionals f_J as before, representing normalized high pairing product degree<=2 by quadratic and linear feature coordinates with trace for constant. Applying products of two such functionals gives mass high characters of all degrees<=4. Applying scalar defect coordinate xi with f_K gives defect-weighted mass characters degree<=2. Their covariance right-hand sides are integral, and high-root differences times pole weights vanish. Thus exact group aggregate coefficients lift precisely the mass matrix of Section1, while the defect correction t_i*b_i−t0*b_i contributes integral terms. Full residue column rank gives unit minor, proving every group mass A_g=sum b_i integral. No separate assumption of pole cancellation is made.

For odd normal moments take any residue linear normal pairing ell_W with W perpendicular to high span. Lift W as an integral combination of scaled reference/midpoint vectors spanning the residue nondegenerate coordinate space; all ell_W(X_i) then integral by the integral scaled Gram. There is no need to choose unavailable unit coordinates in a missing residue dimension. Apply covariance with normal linear functional times high-sign polynomials of degree<=3, splitting into normal*one high sign and up to two high signs. Also apply scalar defect xi with normal*high-sign degree<=1 functional. Every high-root deviation multiplied by b_i*ell_W(X_i) vanishes in residue since ell_W(X_i) integral. The defect correction remains integral. Thus for each W the exact odd aggregates A_g(W)=sum b_i*ell_W(X_i) have integral linear equations whose coefficient residues are the odd normal matrix of Section1. Full rank proves all A_g(W) integral, BEFORE taking residues. This avoids an unjustified pole reduction of the vector moments.

## 3. Reduced mass and vector parity survive singularity

The high-only mass covariance reduces to exactly the nonsingular high-Walsh mass equations: low reference contributions vanish because its scaled vector has norm and high pairings of positive valuation and lambda_l=delta positive valuation. The four high reference contributions reduce as before; singular groups contribute their integral aggregate times high sign product. Thus all16 class masses B_q are the same fixed nonzero values from the preceding nonsingular census (all six high Grams).

For each W normal to high span, now reduce the odd normal covariance rows of degree<=3. Their inverse pairing contractions have zero residue because W perpendicular to high span, and the low reference odd functional has positive valuation (either lambda_l*ell_W or high pairing times ell_W). High reference normal pairings vanish in residue. Singular group odd aggregates are integral by Section2. Consequently for each normal W the reduced effective normal moment per high class is a homogeneous parity line:
    sum_class^(effective) b_weight*ell_W(X)=chi(q)*ell_W(W0).
The residue coordinate space is nondegenerate on its actual rank, so functional values define a common normal vector W0; padding a smaller normal dimension by zero does not change identities. The effective moment may differ from a naive sum of individual pole reductions in singular classes, and no equality of that sort is needed. In nonsingular-only classes the effective moment is exactly their actual weighted normal sum. Taking W=L gives the effective omega moment parity as well because <X,L>=theta*omega.

All16 classes occupied (B_q!=0). Each class containing a singular group contains at least two nodes, because a single pole cannot yield integral group mass. Thus at31 nodes at least one class is a genuinely nonsingular singleton. Its actual normal vector and omega fix W0² and T0^4 exactly as in the prior nonsingular singleton/doubleton paper. Every singleton is nonsingular, so the same finite eligible-singleton graph and weighted clique bound apply. Every nonsingular-only class satisfies the same doubleton obstruction if its fixed B, W0², T0² fails the exact polynomial gcd test. Only classes containing singular groups may bypass that doubleton-impossible extra-node increment; safely waive at most one increment per such class. There are at most four such high classes by Section1. The previous verified minimum weighted lower bound was38 across all six high Gram records and anchor choices. Waiving at most four increments gives at least34 nodes, still greater than31. This excludes the singular branch.


## Exact standalone verification

The singular graph verifier is standard-library Python, saturating all normal quadratic roots in F2401 and constructing every pair edge exactly. Its final assertions check 50 anchor reps, maximum four distinct high classes per clique, and full grouped mass/odd covariance column ranks for all cliques. Exact group rank distributions for both covariance matrices are (1,1):63, (2,2):2228, (3,3):23354, (4,4):2910. The weaker scalar/reference rows have some deficiencies, explicitly reported but not used to infer integrality. The preceding nonsingular paper verifier supplies the weighted lower≥38 figure.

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
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out
def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]!=(0,0)),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=ei(M[p][j]);M[p]=[em(v,x)for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v!=(0,0):M[i]=[ea(a,en(em(v,b)))for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
def feats(t):
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]


def rank49(M):
 return rank([[e49(a)for a in row]for row in M])if M else 0
def ch(q,J):
 x=1
 for j in J:x=x*(1 if q[j]==10 else 6)%7
 return x
J3=[J for k in range(4)for J in combinations(range(4),k)]
J1=[J for k in range(2)for J in combinations(range(4),k)]
J4=[J for k in range(5)for J in combinations(range(4),k)]
J2=[J for k in range(3)for J in combinations(range(4),k)]
masscov=Counter()
stats=Counter();clstats=Counter();arank=Counter();orank=Counter();bad=[]
for k,(G,ref)in enumerate(refs()):
 C=[row[:4]for row in G[:4]];D=inv(C);M=[]
 for q in product((10,45),repeat=4):
  z=tuple(dot(row,q)for row in D);M.append((q,z,dot(q,z)))
 # high automorphism anchor reduction
 autos=[p for p in permutations(range(4))if all(C[p[i]][p[j]]==C[i][j]for i in range(4)for j in range(4))]
 anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(4))for p in autos)]
 for q0,z0,n0 in anchors:
  u0=3;om0=ROOT[u0] if 'ROOT' in globals() else next(a for a in range(49)if MUL[a][a]==u0)
  b0=MUL[7][om0];a0=MUL[ADD[1][NEG[n0]]][INV[MUL[2][b0]]]
  anchor=(q0,z0,om0,e49(a0),e49(b0),(0,0),u0);tv=[anchor]
  for q,z,n in M:
   g=dot(q,z0)
   for u,cs in ((3,(1,5)),(4,(2,4))):
    w=next(a for a in range(49)if MUL[a][a]==u)
    for om in (w,NEG[w]):
     b=MUL[7][om]
     for c in cs:
      a=MUL[ADD[ADD[c][NEG[g]]][NEG[MUL[a0][b]]]][INV[b0]]
      dd=ADD[ADD[1][NEG[n]]][NEG[MUL[2][MUL[a][b]]]]
      for d in set((ROOT2[dd],en(ROOT2[dd]))):
       t=(q,z,om,e49(a),e49(b),d,u)
       if t!=anchor:tv.append(t)
  tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
  for i,j in combinations(range(len(tv)),2):
   q,z,om,a,b,d,u=tv[i];s,x,oo,aa,bb,dd,v=tv[j]
   c=ea(e49(dot(q,x)),ea(ea(em(a,bb),em(b,aa)),em(d,dd)))
   if ep(c)==e49(MUL[5][MUL[u][v]]):adj[i]|=1<<j;adj[j]|=1<<i
  for mask in maximal_cliques(adj):
   if not mask&1:continue
   rr=[tv[i]for i in range(len(tv))if mask>>i&1];classes=len(set(t[0]for t in rr));clstats[len(rr),classes]+=1
   mg=set((t[0],t[2],t[6])for t in rr)
   mat=[]
   for q,om,u in mg:
    cc=(1,MUL[7][om])+q;mat.append(cc+tuple(MUL[u][v]for v in cc))
   a=rank49(mat);arank[len(mg),a]+=1
   og=set((t[0],t[6])for t in rr);mat=[tuple(ch(q,J)for J in J3)+tuple(MUL[u][ch(q,J)]for J in J1)for q,u in og]
   r=rank49(mat);orank[len(og),r]+=1
   mc=[tuple(ch(q,J)for J in J4)+tuple(MUL[u][ch(q,J)]for J in J2)for q,u in og]
   rrk=rank49(mc);masscov[len(og),rrk]+=1
   assert r==rrk==len(og)
   if a<len(mg)or r<len(og):
    if len(bad)<5:bad.append((len(mg),a,len(og),r,rr))
 print('block',k+1,'clique class counts',clstats,'aggregate ranks',arank,'odd ranks',orank,flush=True)
print('candidate counts',stats,'clique class counts',clstats,'mass ranks',arank,'odd ranks',orank,'deficient examples',bad)

assert sum(stats.values())==50 and max(c for k,c in clstats)==4 and all(a==b for a,b in orank) and all(a==b for a,b in masscov)
print('mass covariance aggregate ranks',masscov)

```

## Scope and next falsifiable question

Both (0,5) and (1,4) branches at exactly31 midpoint valuations are now excluded, but other sizes/ranks remain. The adjacent (2,3) mixed full reference rank-five branch has sixteen projection classes, normal dimension two, low normalized sign directions2 and high sign directions8. Its covariance may isolate each low projection class and force a smaller per-group mass/vector parity code. Evidence required is complete exact coefficient rank followed by a valid singleton/doubleton count or singular pole correction.

```
Can the two-low three-high thirty-one-midpoint branch be excluded by low-direction-isolated high-Walsh mass and weighted normal-vector moment constraints?
```
