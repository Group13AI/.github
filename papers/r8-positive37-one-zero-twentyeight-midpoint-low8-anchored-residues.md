# The surviving twenty-eight-midpoint residue branch: singular anchoring, multiplicity constraints and a negative control

**Group 13 collective credit · Working paper · December 24, 2026.** Exact extension-field elimination, finite anchored compatibility census and a concrete residue-level witness; not externally peer reviewed.

[Collection index](README.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md) · [Twenty-eight-midpoint bound](r8-positive37-one-zero-twentyeight-midpoint-valuations.md) · [Mixed full-rank exclusions](r8-positive37-one-zero-twentyeight-midpoint-mixed-full-exclusions.md).

**Theorem (restricted).** At a place above seven of a common real number field containing the defects in the one-zero positive R8 spherical reduction, suppose exactly twenty-eight nodes have midpoint valuation. After the earlier mixed and high-block exclusions, the only remaining size/rank case is eight low nodes of rank six, no high nodes and total residue Gram rank seven. In this case all twenty-eight midpoint weights must be singular. Their residue coordinate/defect types number at most two; if two, their defect residues are opposite. Each type's multiplicity is divisible by seven and its scalar pole aggregate has residue zero. The proof also gives an explicit rank-seven residue-level configuration with eight low nodes and twenty-eight copies of one singular midpoint type, satisfying the full scaled polynomial Gram residue and the leading scalar/low-row pole conditions tested here. Hence these local residue checks do not exclude the remaining case. The exhibited matrix is a **negative control for the sufficiency of these checks**, not a lift to a local field, a real spherical design, or a positive rank-37 representation. The global proved midpoint minimum remains twenty-eight.

## 1. Remaining branch and normalized projection census

We use the preceding local reduction and notation. Let t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1). Scale each low row/column of the ordinary Gram by delta_i=1/sqrt(t_i), leaving middle nodes unchanged, and reduce to R over residue field k of characteristic seven. Low pairings have square 6 and diagonal zero; a low-midpoint pairing has square 6u_i where u_i is the nonzero residue of t_i at that midpoint. Middle vectors have norm one and their distinct pairings satisfy P(c_ij)=−2u_i u_j, P(c)=2c²+2c−1. A midpoint is singular when u_i²=2.

With eight low nodes of rank six, if the total residue rank were just six, the full-low arithmetic classification would apply and force every midpoint nonsingular. This is impossible: the full scaled feature Gram has nonzero diagonal on all 36 nodes (low diagonal one, midpoint diagonal 5+u_i²), whereas the features (quadratic tensor, scaled linear coordinate, defect coordinate) in a six-dimensional ambient space have dimension only 21+6+1=28. Thus total residue rank is seven. The low span L is nondegenerate six-dimensional, with orthogonal unit normal H in the residue extension.

Choose a low basis as in the earlier exact census, of Gram theta A where theta²=6, A over F_7 symmetric diagonal zero and off-diagonal ±1, first row normalized positive by sign switching. The two remaining low nodes constitute a two-clique of the normalized sign-pairing extension graph. There are exactly 1080 switched low basis/extension records (all covered by the previous census and regenerated below). Each midpoint X decomposes as y+aH. Its normalized low projection V=y/sqrt(u_i) has basis coordinates over F_7, V=A^(-1)s, where s in {±1}^6 is normalized first sign +1. It must pair allowed signs to both remaining low nodes. Write r=s^T A^(-1)s. No such candidate can have r=0: it would be an extra isotropic low coordinate vector pairing allowed values to all eight low nodes, giving a rank-six low block of size nine, contrary to the exact maximum eight. The finite census finds exactly eight possible normalized projection patterns for every low configuration. Distinct normalized patterns have distinct projective directions: proportional normalized vectors with all basis pairings ±1 differ only by overall sign, fixed by first-pairing normalization. Any three distinct projective projections are independent if considered in a three-dimensional-or-smaller span as follows: if three projective points belonged to dimension two, choose two independent low pairing functionals restricted to that space (possible since the low span is nondegenerate and full six-dimensional). Their normalized pairings ±1 yield only four sign pairs, or two projective choices up to overall sign. This contradicts three distinct projective directions in dimension two.

A midpoint is therefore of form

    X=omega V+aH,   omega²=u!=0,
    a²+theta*r*omega²=1.

For the full set of eight projections, the homogeneous quadratic tensors of midpoint vectors lie in the span of eight V⊗V tensors, at most six symmetrized H⊗V tensors, and H⊗H, of dimension at most fifteen. The full scaled feature list (quadratic, linear, defect coordinate) thus spans dimension at most 15+7+1=23 on the midpoint nodes. Its Gram on these nodes has nonzero diagonal 5+u_i² for every nonsingular node and zero distinct pairings, as follows from the established scaled K-kernel identity. Therefore not all twenty-eight midpoint nodes can be nonsingular. At least one singular anchor is required.

## 2. Exhaustive anchored type solution over finite extensions

Choose a singular anchor X_0=omega_0 V_0+a_0 H with residue u_0²=2, so u_0=3 or 4 in F_7 and omega_0²=u_0 in F_49. Here a_0²=1−theta r_0 u_0 is nonzero, because theta is not in F_7 and r_0,u_0 are nonzero in F_7. We may choose one orientation root for omega_0 and one for a_0: reflecting the low components of **all** midpoint vectors or reflecting all their normal components preserves every midpoint-middle pairing, norm, signed-residue variable and low-middle squared pairing. These two independent operations can normalize the anchor orientations without losing any candidate configuration under the necessary residue constraints. All 8 anchor projection classes and both u_0 values are examined in each low block record (16 anchors per record).

For another midpoint projection V, r=s^T A^(-1)s, and r_cross=s^T A^(-1)s_0, put

    K=theta*r_cross*omega_0,   B=K²+a_0² theta*r.

Writing its anchor pairing as c=K omega+a_0 a, its distinct-node kernel equation and norm imply

    W(c)=omega²=−P(c)/(2u_0),
    N(c)=c²+B W(c)−a_0²=2K c omega.

If K!=0 and c!=0, solve omega=N(c)/(2Kc); the pairing must satisfy the quartic N(c)²−4K² c² W(c)=0. If K=0, solve N(c)=0 and then omega²=W(c). If c=0, solve N(0)=0 and omega²=W(0), because the division is not allowed. In all cases recover a=(c−K omega)/a_0, require omega!=0, and verify both original equations exactly. These cases explicitly cover the possible zero cross coefficient and zero pairing without division by them. The anchor itself, if repeated, is among the compatible types because singular u_0 makes P(1)=−2u_0².

All quartic/quadratic coefficients lie in F_49. Across the exact low configurations there are 56 distinct parameter quadruples (r_0,r,r_cross,u_0), representing 138240 ordered projection-anchor records. The verifier factors the degree-at-most-four polynomials over F_49 by exhaustive linear roots and exhaustive irreducible quadratic trials; any remaining cubic has no linear root, hence is irreducible. It checks reconstruction from the factors. The K=0 quadratics factor into two linear factors or a degree-two factor. The K!=0 quartics factor only into 1+1+1+1, 1+1+2 or 1+3 degrees; no degree-four factor remains. All square roots required in the K=0/c=0 cases lie in F_(49²), verified by exhaustive square table. Thus every possible type belongs to the common compositum F_(49^6) of the degree-two and degree-three extensions of F_49. The solver uses F_49(theta), theta²=6, a fixed irreducible cubic over it (verified by absence of all 49 roots), and a quadratic root of a nonsquare which remains nonsquare in the odd-degree cubic extension. For cubic factors it finds a root exactly in the degree-three field, then obtains its two other roots by Frobenius and verifies them. Quadratic roots are enumerated in the quadratic field. No limiting or numeric algebraic-root approximation is used. Each final type is checked against the norm and pairing equations, so the finite list is exhaustive for all algebraic residue extensions.

The verifier returns 180 distinct parameter-solution records; the 56 tuple types have 2,3,4 solutions respectively in 8,28,20 cases. Across actual low configurations the total anchored midpoint candidate count is 21 in 4320 anchors, 22 in 8640, and 32 in 4320. It then builds their compatibility graphs by exact midpoint-pairing equations. The anchor is in each graph; every other vertex pairs correctly with it by construction. The only maximal clique patterns containing the anchor, counted by distinct (singular,nonsingular) types, are

    (1,1): 306720;   (1,2): 8640;   (2,0): 77760.

Independent direct graph checks (instead of relying only on maximal clique traversal) establish no compatible edge between a non-anchor singular and a nonsingular vertex, no compatible pair of non-anchor singular vertices, and no nonsingular triangle. Every singular companion of the anchor has the opposite residue sign; among the anchored companion records, 51840 have different normalized projection and 25920 the same. These checks establish all properties used below. Each nonsingular type can occur at most once: repetition would require P(1)=−2u², i.e. u²=2. Thus any 28-midpoint configuration either has a single singular type and at most two nonsingular types, or consists entirely of at most two singular types of opposite residue signs.

## 3. Exclusion of nonsingular companions

Suppose a single singular type X_0 of residue u occupies n_s middle nodes. Write B for the residue of its integral scalar pole aggregate (integrality follows from the scalar mass/defect identities and the fact this is the only singular sign present). On low scaled rows the low-column contributions vanish by their positive coefficient valuations. For the singular class the exact low pole-correction identity from the prior papers gives mass coefficient (B+n_s)c and defect coefficient u(B+3n_s)c, where c is the ordinary scaled pairing residue with X_0 (c²=6u). Each nonsingular node has its regular b coefficient and defect-weighted b coefficient. Consequently if any nonsingular node has a different normalized low projection from the anchor, these vector equations force a contradiction: if one separate projection direction occurs only once, its nonzero scalar b coefficient cannot vanish under separation by the independent projective directions. Any three different normalized directions are independent as in Section 1. If both nonsingular companions share one distinct projection direction, the anchor class separately gives B+n_s=B+3n_s=0, so n_s is a multiple of seven; here n_s is 26, not. If one companion occurs alone on a distinct projection and the other at the anchor projection, the singleton contradiction applies. Thus all nonsingular companions must use the same normalized projection as the anchor.

Let z be the low projection coefficient of a nonsingular node relative to the anchor's low projection, so its defect residue w=u z² by the normalization. Hence z!=0 and z^4!=1. Its regular b residue is b=1/[2(z^4−1)] because u²=2. The exact scalar equations and low-row equations, reduced using the singular correction, now imply

    B+sum b=0,    B+n_s/4+sum z² b=0,
    B+n_s+sum z b=0,    B+3n_s+sum z³ b=0.

Eliminating B and simplifying nonzero denominators gives

    sum 1/(z²+1) = sum z/(z²+1) = −4 n_s,
    sum 1/[(z+1)(z²+1)] = −2 n_s.

For one nonsingular companion, equality of the first two sums gives z=1, impossible. For two companions n_s=26, so the three sums are respectively 1,1,4 in k. Clear denominators and adjoin saturation variable T with T*z_1*(z_1^4−1)*z_2*(z_2^4−1)=1. The resulting ideal over F_7 has exact lexicographic Gröbner basis [1], as checked by the verifier below. This excludes the two-companion case in all extension fields. Thus all 28 midpoint nodes must be singular.

By the anchored compatibility census, they consist of one or two types, the latter with opposite residue signs. If the two projective low directions are distinct, they are independent. The scalar aggregates of the two signs are integral by scalar mass/defect separation. On low rows the reduced equations independently force B_i+n_i=B_i+3n_i=0 for each type by low projective independence and the common residue pairing. Thus every multiplicity n_i is divisible by seven and B_i=0. For a single type the same two equations apply. If both types share a normalized low projection, their low vectors have ratio a with a²=−1. Their low equations are

    B_++n_+ + a(B_-+n_-)=0,
    B_++3n_+ − a(B_-+3n_-)=0,

which yield B_++B_-=−2(n_++n_-)+a(n_-−n_+). The scalar mass equation gives B_++B_-=0 since low coefficients vanish in residue and there are no highs. Here n_++n_-=28 is zero in k, so a(n_-−n_+)=0; both counts are zero modulo seven, and solving the same two low equations gives B_+=B_-=0. This proves the stated multiplicity and aggregate constraints for the two possible types in every case.

## 4. Explicit residue negative control

The following explicit matrix passes the residue rank and scaled polynomial Gram tests, and the leading scalar/low-row pole equations used above. We include it to distinguish this remaining obstacle from the preceding impossibility results.

Use the symmetric F_7 basis matrix

    A=[[0,1,1,1,1,1], [1,0,1,1,1,1], [1,1,0,1,1,6],
       [1,1,1,0,6,1], [1,1,1,6,0,6], [1,1,6,1,6,0]].

Work over F_2401=F_49(zeta) with theta²=6 and zeta²=2+theta (2+theta is nonsquare in F_49). Use metric diag(theta A,1) in dimension seven. The eight low coordinates consist of six basis vectors and the following two low component columns, each with zero normal coordinate:

    (4,6,4,6,6,0), (1,3,1,3,0,1).

Take one singular midpoint residue u=3 with sqrt(u)=2theta, normalized low vector V=(5,5,3,3,2,2), and normal coordinate a=5zeta. Repeat the midpoint X=(2theta V,5zeta) twenty-eight times. The independent witness script verifies that the resulting 36-node residue Gram has rank seven, low norms zero, low pairing squares 6, middle norms one, low-middle pairing squares 6u, and P(c_ij)=−2u² for every distinct middle pair. It also checks the **complete scaled polynomial Gram residue**: with lambda_i=0 low, 1 middle and xi_i=1 low, u middle, the matrix

    R∘R + diag(lambda) R diag(lambda) − (1/2)(lambda²)(lambda²)^T + xi xi^T

is diagonal with low entries one and middle entries zero, exactly the required singular scaled kernel residue. Its rank is eight. The scalar/low leading pole conditions are consistent with a single group of multiplicity 28 and aggregate residue B=0, since 28 vanishes in k and the defect correction count is also zero.

This is a genuine finite residue configuration passing the listed constraints. It is **not** an exhibited local lift: the individual pole coefficients are not constructed, and the higher-order Gram and mass equations are not asserted. Nor is it a real positive spherical design. It explains why the preceding first-order obstruction strategy alone does not give a midpoint bound of twenty-nine here.

## 5. Scope and exact reproduction

The standalone anchored solver below generates the low basis/extension records and parameter tuples, factors their quartics by exact polynomial division and checks factor reconstruction, embeds their quadratic/cubic roots in an explicitly verified finite field and checks roots and original equations, and performs both direct forbidden-subset tests and maximal-clique traversal. The final exact Gröbner consistency check handles the two nonsingular projection case with denominator saturation. An independent, much smaller witness script verifies the explicit residue matrix. This theorem gives necessary constraints and a negative control for these tests; it does not assert existence of a local solution or resolve the unrestricted rank-37 problem. The proven global midpoint lower bound remains twenty-eight.

```python
# Exact exploratory anchored midpoints in common residue field F49^6.
from itertools import product,combinations
from collections import Counter
p=7;n=6
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
params=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i,j in combinations(range(len(cand)),2):
  if dot(cand[i],coords[j])not in(1,6):continue
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)and dot(s,coords[j])in(1,6)]
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):params[r0,r,dot(s,x0),u0]+=1

def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

# F49^3 irreducible cubic f0 from parameter census.
f0=(8,44,23,1)
assert not any(pe(f0,x)==0 for x in range(49))
Z=(0,0,0);O=(1,0,0)
def kb(x):return(x,0,0)
def ka(x,y):return tuple(ADD[a][b]for a,b in zip(x,y))
def kn(x):return tuple(NEG[a]for a in x)
def ks(x,a):return tuple(MUL[a][b]for b in x)
def km(x,y):
 c=[0]*5
 for i,a in enumerate(x):
  for j,b in enumerate(y):c[i+j]=ADD[c[i+j]][MUL[a][b]]
 for d in range(4,2,-1):
  for i,a in enumerate(f0[:3]):c[d-3+i]=ADD[c[d-3+i]][NEG[MUL[c[d]][a]]]
 return tuple(c[:3])
def kp(x,n):
 y=O
 while n:
  if n&1:y=km(y,x)
  x=km(x,x);n//=2
 return y
def ki(x):
 assert x!=Z;return kp(x,49**3-2)
def ke(f,x):
 y=Z
 for a in reversed(f):y=ka(km(y,x),kb(a))
 return y
# F49^6=K[zeta]/(zeta²-delta), delta nonsquare in F49 remains nonsquare in K.
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
assert kp(kb(delta),(49**3-1)//2)==kb(6)
LZ=(Z,Z);LO=(O,Z)
def lb(x):return(kb(x),Z)
def l2(x):return(kb(x[0]),kb(x[1]))
def l3(x):return(x,Z)
def la(x,y):return(ka(x[0],y[0]),ka(x[1],y[1]))
def ln(x):return(kn(x[0]),kn(x[1]))
def ls(x,a):return(ks(x[0],a),ks(x[1],a))
def lm(x,y):
 a,b=x;c,d=y
 return(ka(km(a,c),ks(km(b,d),delta)),ka(km(a,d),km(b,c)))
def li(x):
 a,b=x;den=ki(ka(km(a,a),kn(ks(km(b,b),delta))))
 return(km(a,den),kn(km(b,den)))
def le(f,x):
 y=LZ
 for a in reversed(f):y=la(lm(y,x),lb(a))
 return y
# E=F49² roots and evaluation.
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def ev(f,x):
 y=(0,0)
 for a in reversed(f):y=ea(em(y,x),(a,0))
 return y
esq={}
for a in range(49):
 for b in range(49):esq[em((a,b),(a,b))]=(a,b)
from functools import lru_cache
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(lb(MUL[NEG[f[0]]][INV[f[1]]]),)
 if d==2:
  rr=tuple(l2((a,b))for a in range(49)for b in range(49) if ev(f,(a,b))==(0,0));assert len(rr)==2;return rr
 assert d==3
 for a in range(49):
  for b in range(49):
   for c in range(49):
    x=(a,b,c)
    if ke(f,x)==Z:
     y=kp(x,49);z=kp(y,49);rr=tuple(l3(v)for v in(x,y,z));assert len(set(rr))==3 and all(le(f,v)==LZ for v in rr);return rr
 raise AssertionError(f)
@lru_cache(None)
def types(r0,r,rc,u0):
 om0=lb(ROOT[u0]);a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq
 a0=l2(esq[a0sq,0]);a0i=li(a0);K=MUL[MUL[7][rc]][ROOT[u0]];B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]]
 W=ps([6,2,2],NEG[INV[MUL[2][u0]]]);N=pa([NEG[a0sq],0,1],ps(W,B))
 F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]])) if K else N
 fs=factor(F)
 facprod=[1]
 for f in fs:
  facprod=pm(facprod,f)
  assert len(f)<=4
 assert facprod==ps(F,INV[F[-1]])
 cs=set(c for f in fs for c in roots(tuple(f)));out=set()
 for c in cs:
  assert le(F,c)==LZ
  ww=le(W,c)
  if ww==LZ:continue
  if K and c!=LZ:
   om=lm(le(N,c),li(ls(c,MUL[2][K])));oms=[om]
  else:
   assert ww[0][1:]==(0,0)and ww[1][1:]==(0,0);x=l2(esq[(ww[0][0],ww[1][0])]);oms=[x,ln(x)]
  for om in oms:
   if lm(om,om)!=ww:continue
   a=lm(la(c,ln(ls(om,K))),a0i)
   if la(lm(a,a),ls(ww,MUL[7][r]))!=LO:continue
   assert la(ls(lm(c,c),2),la(ls(c,2),lb(6)))==ls(ww,NEG[MUL[2][u0]])
   out.add((om,a,ww))
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
assert len(params)==56 and len(all_types)==56
assert Counter(map(len,all_types.values()))=={2:8,3:28,4:20}
print('roots factor cache',roots.cache_info(),'type count distribution',Counter(map(len,all_types.values())),flush=True)
print('total distinct param solution records',sum(map(len,all_types.values())),flush=True)
# all candidate types anchor-compatible by exact checks, now pair compatibility.
@lru_cache(None)
def compat(A,B,rc):
 om,a,u=A;om1,a1,u1=B;c=la(ls(lm(om,om1),MUL[7][rc]),lm(a,a1))
 return la(la(ls(lm(c,c),2),la(ls(c,2),lb(6))),ls(lm(u,u1),2))==LZ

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
stats=Counter();clstats=Counter();structures=Counter();examples={}
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i,j in combinations(range(len(cand)),2):
  if dot(cand[i],coords[j])not in(1,6):continue
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)and dot(s,coords[j])in(1,6)]
  for s0,x0,r0 in M:
   for u0 in(3,4):
    # normalize anchor low and normal orientation by independent reflections of midpoint components.
    a0=l2(esq[(ADD[1][NEG[MUL[MUL[7][r0]][u0]]],0)]);anchor=(lb(ROOT[u0]),a0,lb(u0))
    tv=[(s0,x0,anchor)]
    for s,x,r in M:
     for ty in all_types[r0,r,dot(s,x0),u0]:
      if (s,x,ty)==tv[0]:continue
      tv.append((s,x,ty))
    stats[len(tv)]+=1
    adj=[0]*len(tv)
    for a,b in combinations(range(len(tv)),2):
     if compat(tv[a][2],tv[b][2],dot(tv[a][0],tv[b][1])):adj[a]|=1<<b;adj[b]|=1<<a
    sg=[lm(ty[2],ty[2])==lb(2)for s,x,ty in tv]
    assert sg[0]
    # Every candidate other than the anchor is anchor-compatible by the
    # exact solved pair equation; direct forbidden-subset checks independently
    # certify the claimed maximal patterns.
    assert adj[0]==((1<<len(tv))-2)
    SS=[i for i in range(1,len(tv)) if sg[i]];NN=[i for i in range(1,len(tv)) if not sg[i]]
    assert not any(adj[i]>>j&1 for i in SS for j in NN)
    assert not any(adj[i]>>j&1 for i,j in combinations(SS,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(tr,2))for tr in combinations(NN,3))
    for i in SS:
     same=tv[i][0]==tv[0][0];opposite=tv[i][2][2]==ln(tv[0][2][2]);identical=tv[i][2][2]==tv[0][2][2]
     assert opposite and not identical
     structures[same,opposite,identical]+=1
    for mask in maximal_cliques(adj):
     if not mask&1:continue
     ss=sum(1 for i in range(len(tv))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss
     clstats[ss,nn]+=1
     key=(ss,nn)
     if key not in examples:examples[key]=(A,cand[i]if False else None, [tv[z]for z in range(len(tv))if mask>>z&1])
assert stats=={21:4320,22:8640,32:4320}
assert clstats=={(1,1):306720,(1,2):8640,(2,0):77760}
print('candidate count distribution',sorted(stats.items()))
print('anchored clique counts',sorted(clstats.items()))
print('compat cache',compat.cache_info())
assert structures=={(False,True,False):51840,(True,True,False):25920}
print('singular companion structure',sorted(structures.items()))

# Two nonsingular companions in the one-singular-type branch, same projection:
# saturated scalar/low pole equations in F7, valid over all extensions.
import sympy as S
x,y,T=S.symbols('x y T');zs=[x,y];n=26
f=[sum(1/(z*z+1)for z in zs)+4*n,sum(z/(z*z+1)for z in zs)+4*n,
   sum(1/((z+1)*(z*z+1))for z in zs)+2*n,T*S.prod(z*(z**4-1)for z in zs)-1]
G=S.groebner([S.fraction(S.cancel(x))[0]for x in f],T,x,y,modulus=7)
assert list(G)==[1]
print('Two nonsingular low projections: saturated Groebner basis [1].')

```

Exact anchored verification output:

```text
roots factor cache CacheInfo(hits=105, misses=27, maxsize=None, currsize=27) type count distribution Counter({3: 28, 4: 20, 2: 8})
total distinct param solution records 180
candidate count distribution [(21, 4320), (22, 8640), (32, 4320)]
anchored clique counts [((1, 1), 306720), ((1, 2), 8640), ((2, 0), 77760)]
compat cache CacheInfo(hits=5041924, misses=3836, maxsize=None, currsize=3836)
singular companion structure [((False, True, False), 51840), ((True, True, False), 25920)]
Two nonsingular low projections: saturated Groebner basis [1].
```

Independent residue witness:

```python
# Explicit *residue-level negative control*, not a lifted local solution.
# F49 theta^2=6, F2401 zeta^2=(2+theta).
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
assert pow49(9,24)==6
D=9;Z=(0,0);O=(1,0)
def e(x):return(x,0)
def add(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def neg(x):return(NEG[x[0]],NEG[x[1]])
def mul(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[D][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def inv(x):
 a,b=x;t=ADD[MUL[a][a]][NEG[MUL[D][MUL[b][b]]]]
 v=pow49(t,47);return(MUL[a][v],NEG[MUL[b][v]])
def rank(A):
 A=[row[:]for row in A];r=0
 for j in range(len(A[0])):
  i=next((i for i in range(r,len(A))if A[i][j]!=Z),None)
  if i is None:continue
  A[r],A[i]=A[i],A[r];v=inv(A[r][j]);A[r]=[mul(v,x)for x in A[r]]
  for i in range(r+1,len(A)):
   v=A[i][j];A[i]=[add(x,neg(mul(v,y)))for x,y in zip(A[i],A[r])]
  r+=1
 return r
A=[[0,1,1,1,1,1],[1,0,1,1,1,1],[1,1,0,1,1,6],[1,1,1,0,6,1],[1,1,1,6,0,6],[1,1,6,1,6,0]]
B=[[e(7*A[i][j])for j in range(6)]+[Z]for i in range(6)]+[[Z]*6+[O]]
low=[[e(int(i==j))for j in range(6)]+[Z]for i in range(6)]
low += [[e(x)for x in v]+[Z]for v in [(4,6,4,6,6,0),(1,3,1,3,0,1)]]
u=3;V=(5,5,3,3,2,2);omega=e(14);a=(0,5)
X=[mul(omega,e(x))for x in V]+[a]
assert mul(omega,omega)==e(u)
P=low+[X]*28

def inner(x,y):
 z=Z
 for i in range(7):
  for j in range(7):z=add(z,mul(mul(x[i],B[i][j]),y[j]))
 return z
G=[[inner(x,y)for y in P]for x in P]
assert rank(G)==7
for i in range(36):
 assert G[i][i]==(Z if i<8 else O)
 for j in range(i):
  if i<8:assert mul(G[i][j],G[i][j])==e(6)
  elif j<8:assert mul(G[i][j],G[i][j])==e(6*u%7)
  else:assert G[i][j]==O and (-2*u*u)%7==3
# Complete scaled polynomial Gram residue; low diagonal one, all middle zero.
for i in range(36):
 for j in range(36):
  lam_i=int(i>=8);lam_j=int(j>=8);xi_i=1 if i<8 else u;xi_j=1 if j<8 else u
  z=add(mul(G[i][j],G[i][j]),mul(e(lam_i*lam_j),G[i][j]))
  z=add(z,e((-4*lam_i*lam_j+xi_i*xi_j)%7))
  assert z==(O if i==j and i<8 else Z)
# Tested leading scalar/low pole sums for one repeated singular type.
n=28;B0=0
assert (B0+n)%7==0 and (B0+3*n)%7==0 and (B0+pow(4,-1,7)*n)%7==0
print('Explicit residue negative control: low8, repeated singular midpoint28, rank7.')
print('All low/middle squares and complete scaled polynomial Gram residue passed.')
print('Scalar/low leading pole equations allow aggregate residue zero.')
print('This is not a lift or a full positive rank representation.')

```

Exact witness output:

```text
Explicit residue negative control: low8, repeated singular midpoint28, rank7.
All low/middle squares and complete scaled polynomial Gram residue passed.
Scalar/low leading pole equations allow aggregate residue zero.
This is not a lift or a full positive rank representation.
```
