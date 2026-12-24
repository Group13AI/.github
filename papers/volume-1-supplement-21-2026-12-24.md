# Group 13 Mathematical Research Collection — Volume I Supplement XXI

**December 24, 2026 · Group 13 collective research credit · Two additional working papers.**

Scoped exact R8 and sparse weighted-relation results; no unrestricted rank or matrix realization claim.

## Source manifest

1. [r8-positive37-one-zero-thirtyone-midpoint-four-low-one-high-nonsingular.md](https://github.com/Group13AI/.github/blob/9e515a1ad13ca97600e130cd995768e1cb3ab26a/papers/r8-positive37-one-zero-thirtyone-midpoint-four-low-one-high-nonsingular.md) · Git blob `d70f6bd0e4d13325a4a1f43ca676e7423a8094e7`
2. [tiny-small-complement-residual-obstruction.md](https://github.com/Group13AI/.github/blob/2268aa0966df70652fa0a57cd720f09b1f22f1c7/papers/tiny-small-complement-residual-obstruction.md) · Git blob `4aea78bbae03254078fb1d24dc38a69da3b7fd0f`

---

## Source r8-positive37-one-zero-thirtyone-midpoint-four-low-one-high-nonsingular.md

# Four-low one-high nonsingular branch excluded at thirty-one midpoint valuations

**Group 13 collective research credit · Working paper · December 24, 2026.** This theorem is local to the algebraic one-zero positive R8 branch at a place above seven, exactly31 midpoint valuations and four low/one high extreme references. It assumes all midpoint residue feature weights nonsingular. Singular residues and other local allocations are not covered here. No unrestricted positive rank-37 impossibility is claimed.

## 1. Exact Walsh covariance and absent-column counts

Represent low reference Gram as θ A with θ²=6, A diagonal zero, first row/column off-diagonal1, three other off-diagonal signs each ±1. All8 labeled combinations have invertible A. The high reference has norm1, and the residual normal complement is nondegenerate of dimension2 in the nonsingular feature-covariance reduction. Normalize low midpoint projections by s=(1,±1,±1,±1), scale x≠0, u=x², weight b=(5+u²)^−1. The two high sign values are q=3±θ, and n=q² is the high-projection norm. There are8 low rows and2 high columns, with low projection norm R_i u and ordinary normal norm1−n−R_i u.

From the exact inverse feature covariance, even low characters degree≤2 multiplied by both high characters determine D=∑b u up to one full low-sign parity scalar per column, D_i=d_i+tχ_i. The low cubic scalar contractions with either high character vanish, so M3=∑b x³=0 in all16 cells. The same degree2 low sign contractions with normal linear coordinates give ∑b u N=χ_i W for a common normal vector in each high column. The verifier checks the contractions explicitly for both normal coordinates and all8 labeled low Gram combinations. No cell containing a singleton is possible since b x³≠0. A full column needs at least16 nodes.

If a column has an absent cell then W=0 and its scale parameter t is one of the eight values −d_i/χ_i. Any doubleton x,y in that column would satisfy b_x x³+b_y y³=0 and b_x x²N_x+b_y y²N_y=0, giving N_x/x=N_y/y. Compare squared norms divided by x²,y²: since n≠1, the scales have x²=y², so y=−x, N_y=−N_x. Their full ordinary pairing is c=2n−1. The pair equation c²+c+u²+3=0 fixes u² and the doubleton D²=4u²/(5+u²)², provided nonsingular. Exact field tests at every critical parity value and every support superset show six nonuniform low Grams have absent-column lower bound18 on either column, and a full column lower16. Those six are impossible (even both absent would need36). The two uniform labels have minimum12. Defect reversal t→−t negates the normalized low Gram and multiplies scales by a square root of −1, preserving pair conditions and b and reversing D; after sign renormalization the low cell list is bitwise complemented. The directly computed uniform negative arrays agree with this transform, reducing the remaining proof to the uniform positive label.

For uniform positive, the exact particular D rows are [30,0,0,11,0,11,11,0] and [33,0,0,10,0,10,10,0] in the F49 encoding. Full low even character inversion at degree4 fixes the sum M4 across the two high columns at each low row to B4=[1,2,2,3,2,3,3,2], all nonzero. Every low row is occupied somewhere. In absent columns no doubleton satisfies the critical D² condition, including a D=0 occupied cell. Hence at least three nodes per occupied absent-column cell.

## 2. Both columns absent: exclusive tripletons

The two masks must cover all8 low rows and their baseline three times total occupancy must be at most31. The complete finite enumeration has16 such pairs. For an exclusive row with three nodes, M4 is fixed by B4 and M0=B=(3−B4)/5; D is the critical cell moment. The nonzero-D exclusive parameter triples (B,D,high column label) are exactly (0,10,1),(0,11,0),(3,10,1),(3,11,0).

For three scales x_i let p,q,r be elementary symmetric polynomials, T=M1, D=M2, M3=0, E=M4=3−5B. From the recurrence and b_i(5+x_i⁴)=1 we have pD−qT+rB=0, −qD+rT=E, pE+rD=p−5T, and 5pT+q(E−2)=5D. Put K=T². Eliminating pT=D−q(E−2)/5 and rT=E+qD from the first and third equations gives
C1+q(A10−K)=0, C20+5K+q A2=0,
where C1=D²+BE, A10=BD−D(E−2)/5, C20=(2E−1)D, A2=D²−(E−1)(E−2)/5.
Thus C1 A2−(A10−K)(C20+5K)=0. In the four exact parameter cases A2 and the constant term are nonzero, so K≠0 and all roots lie in F2401. For each root set q=−(C20+5K)/A2, pt=D−q(E−2)/5, rt=E+qD. The roots u_i=x_i² have symmetric sums s1=pt²/K−2q, s2=q²−2pt rt/K, s3=rt²/K. Define denprod=6+4(s1²−2s2)+5(s2²−2s1s3)+s3², Wprod=s3/denprod=∏b_i u_i. A nonsingular actual tripleton requires denprod≠0.

Put w_i=b_i u_i. Since M3=0 and the normal u-weighted moment vanishes in an absent column, the full ordinary Gram C satisfies Cw=nD·1. Multiply each row equation after subtracting D by w_i; adding first two and subtracting third gives 2w1 w2(c12−1)=(n−1)D(D−2w3). For variable u=u3, L=5+u², A=2Wprod L², Cnum=A+(n−1)D u(DL−2u), so c12=Cnum/A. The necessary pair kernel equation after clearing denominators is
u(2 Cnum²+2 Cnum A−A²)+2s3 A²=0.
Exact gcd with u³−s1u²+s2u−s3 is constant for both K roots in each of the four parameter cases. This rules out every such exclusive tripleton. Adding one required node for each incompatible nonzero-D exclusive cell raises all16 feasible occupancy lower bounds to34 (two) or36 (fourteen), impossible.

## 3. One full column and one absent column

The absent-column support uses at most15 nodes at baseline. The other column contains all8 cells and needs at least16. Each row absent from the first column has known full-column doubleton mass B=(2−B4)/5, including B=0. There are more such exclusive rows than the available full-column extra nodes, so some exclusive row is a doubleton anchor.

Write q=xy, U=x²+y², p=x+y. M3=p(5U−5q+q³)/den=0 gives U=−2q or U=q−q³/5. The den=4+5U²+4q²+q⁴, B=(3+U²+5q²)/den, D=U(5+q²)/den. For each possible known B, the q polynomial factors linearly over F49 in these cases; enumerate every nonzero root with valid den. Pair roots c²+c+q²+3=0 lie in F2401. By column normal parity, M²=||∑b u N||² is constant in that full column. Expanding the full weighted u-vector norm: it is nD²+M² because M3=0; a doubleton also gives D²+2q²(c−1)/den. Hence anchor M²=(1−n)D²+2q²(c−1)/den. The anchor D fixes the full-column parity t. For every other cell, solve necessary univariate equations jointly: F=D den−U(5+q²), a=2q², cnum=a+(M²−(1−n)D²)den, G=2cnum²+2cnum a+(2q²−1)a². When B known, including zero, include B den−(3+U²+5q²). Compute gcd over F2401 and remove invalid factors supported at q den=0. Constant gcd excludes a doubleton, any positive-degree or identically-zero gcd is conservatively allowed. The resulting full-column baseline16 plus number of excluded doubletons (minimized over all exclusive anchors) gives exact triple histogram (absent minimum, full budget, full lower): (15,16,20) eight cases, (12,19,20) two, (15,16,21) two. No survivor.

The two high columns cannot both be full (at least32 nodes), so all nonsingular cases are excluded. The exact standalone source below embeds and checks ten dependencies with the full covariance, two-column enumeration, tripleton and full-column tests. Independent root replay matched all counts. All computations concern only the stated local branch.

## Standalone exact verifier and replay

Source SHA256 `6fe5fd9dab24d2f0b551f0252becb7d16cd9dfdf4227697dd362bdfc38868a5c`; log SHA256 `c82210afd5ca583342406a61690a87638b4625bd7e094a7f95f9b2641b980b5c`.

```python
# Standalone exact finite-field local R8 (4,1) nonsingular replay.
import pathlib,tempfile,hashlib,subprocess,sys
SOURCES={'verify_m31_l4h1_covariance.py': "exec(open('explore_m31_l3h2_covariance.py').read().split('def refs32():')[0])\ndef refs41():\n for bits in product((1,6),repeat=3):\n  A=[[0]*4 for _ in range(4)]\n  for i in range(1,4):A[0][i]=A[i][0]=1\n  for (i,j),v in zip(combinations(range(1,4),2),bits):A[i][j]=A[j][i]=v\n  assert inv(A);G=[[0]*7 for _ in range(7)]\n  for i,j in product(range(4),repeat=2):G[i][j]=MUL[7][A[i][j]]\n  G[4][4]=1;G[5][6]=G[6][5]=1;ref=[]\n  for i in range(5):\n   x=[0]*7;x[i]=1;ref.append((x,0 if i<4 else 1,1 if i<4 else 0,1 if i<4 else 3))\n  yield bits,G,ref\ndef calc41(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]] for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j) in enumerate(P):\n  for w,(k,l) in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i,j in product(range(7),repeat=2):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi;zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]] for i,j in P]+[MUL[l][a] for a in x]+[u],w))\n def pair(a,b):return [MUL[a[k]][b[l]] if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]] for k,l in P]\n def cv(a,b):\n  z=dot(a,[dot(r,b) for r in Mi])\n  for v,w in zz:z=ADD[z][NEG[MUL[w][MUL[dot(a,v)][dot(b,v)]]]]\n  return z\n def high(K):return tr+[0]*8 if not K else [MUL[INV[7]][NEG[MUL[3][x]]] for x in tr]+[MUL[INV[7]][v] for v in G[4]]+[0]\n def linear(A,K):return [0]*28+list(A)+[0] if not K else [MUL[INV[7]][x] for x in pair(A,G[4])]+[NEG[MUL[MUL[3][INV[7]]][x]] for x in A]+[0]\n Ls=[tuple(MUL[INV[7]][v] for v in G[i]) for i in range(4)];dm={};mv={};even=[()]+list(combinations(range(4),2))\n # Normal u and cubic low moment conditions.\n for J in even:\n  a,b=J if J else (0,0);f=pair(Ls[a],Ls[b])+[0]*8\n  for K in [(),(0,)]:\n   dm[J,K]=cv(f,high(K))\n   for N in (G[5],G[6]):assert cv(f,linear(N,K))==0\n for J in [(i,i,i) for i in range(4)]+list(combinations(range(4),3)):\n  a,b,c=J;f=pair(Ls[a],Ls[b])+[0]*8\n  for K in [(),(0,)]:assert cv(f,linear(Ls[c],K))==0\n for J in even+[(0,1,2,3)]:\n  a,b,c,d=(0,)*(4-len(J))+J;mv[J]=cv(pair(Ls[a],Ls[b])+[0]*8,pair(Ls[c],Ls[d])+[0]*8)\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n ss=[(1,)+s for s in product((1,6),repeat=3)];D=[[MUL[INV[16%7]][dot(list(dm.values()),[ch(s,J)*ch((q,),K)%7 for J,K in dm])] for s in ss] for q in (1,6)]\n B=[MUL[INV[8%7]][dot(list(mv.values()),[ch(s,J) for J in mv])] for s in ss];return D,B,[ch(s,(1,2,3)) for s in ss]\ndef absent_cases(d,k,Budget=31):\n out=[]\n for t in sorted({MUL[NEG[a]][INV[b]] for a,b in zip(d,k)}):\n  D=[ADD[a][MUL[b][t]] for a,b in zip(d,k)];mask=sum(1<<j for j,x in enumerate(D) if x)\n  for S in range(255):\n   if S&mask==mask and 3*S.bit_count()<=Budget:out.append((S,D,t))\n return out\nif __name__=='__main__':\n for bits,G,ref in refs41():\n  D,B,k=calc41(G,ref);ns=[MUL[x][x] for x in (10,45)];bounds=[]\n  for d,n in zip(D,ns):\n   c=ADD[MUL[2][n]][6];z=NEG[ADD[ADD[MUL[c][c]][c]][3]];den=ADD[5][z];targetD2=None if den==0 or z==0 else MUL[MUL[4][z]][INV[MUL[den][den]]]\n   counts=[]\n   for mask,Ds,t in absent_cases(d,k):\n    actual=[Ds[j] for j in range(8) if mask>>j&1];counts.append(3*len(actual)-sum(targetD2 is not None and v and MUL[v][v]==targetD2 for v in actual))\n   bounds.append(min(counts,default=99))\n  print(bits,D,B,k,'absent',bounds,flush=True)\n", 'verify_m31_l4h1_fullcolumn.py': 'exec(open(\'verify_m31_l4h1_covariance.py\').read().split("if __name__==\'__main__\':")[0])\nexec(open(\'explore_m31_l2h3_tripleton_params.py\').read().rsplit(\'G,ref=next(refs23())\',1)[0])\nfrom functools import lru_cache\nsrc=open(\'explore_m30_low6_singular.py\').read();exec(src[src.index(\'from collections import defaultdict\'):src.index(\'L12=Ext(\')])\nF=E2;E=F.embed;sq2={}\nfor a,b in product(range(49),repeat=2):\n x=(a,b);v=F.m(x,x)\n if v[1]==0:sq2.setdefault(v[0],x)\nassert len(sq2)==49\nQ=[0,1];Q2=pm(Q,Q);Q3=pm(Q2,Q);Q4=pm(Q2,Q2)\nUs=[ps(Q,5),pa(Q,ps(Q3,NEG[INV[5]]))]\n@lru_cache(None)\ndef anchor(B,n):\n out=set()\n for U in Us:\n  U2=pm(U,U);den=pa(pa([4],ps(U2,5)),pa(ps(Q2,4),Q4));num=pa(pa([3],U2),ps(Q2,5));f=pa(ps(den,B),ps(num,6));assert f\n  fs=factor(f);assert all(len(x)==2 for x in fs),fs\n  roots=set(MUL[NEG[x[0]]][INV[x[1]]] for x in fs)\n  for q in roots:\n   dv=pe(den,q)\n   if not q or not dv:continue\n   D=MUL[MUL[pe(U,q)][ADD[5][MUL[q][q]]]][INV[dv]]\n   disc=ADD[3][NEG[MUL[4][MUL[q][q]]]];rt=sq2[disc]\n   for c in {F.m(F.a(E(6),x),E(INV[2])) for x in (rt,F.n(rt))}:\n    mm=F.a(E(MUL[ADD[1][NEG[n]]][MUL[D][D]]),F.m(E(MUL[MUL[2][MUL[q][q]]][INV[dv]]),F.a(c,E(6))))\n    out.add((D,mm))\n return out\n@lru_cache(None)\ndef poss(D,MM,n,B):\n for U0 in Us:\n  U=[E(a) for a in U0];q=[F.zero,F.one];q2=pm0(q,q,F);q4=pm0(q2,q2,F);U2=pm0(U,U,F)\n  def add(*args):\n   z=[]\n   for a in args:z=pa0(z,a,F)\n   return z\n  def mul(*args):\n   z=[F.one]\n   for a in args:z=pm0(z,a,F)\n   return z\n  def scl(a,k):return ps0(a,k,F)\n  den=add([E(4)],scl(U2,E(5)),scl(q2,E(4)),q4);num=add([E(3)],U2,scl(q2,E(5)))\n  f=add(scl(den,E(D)),scl(mul(U,add([E(5)],q2)),E(6)))\n  a=scl(q2,E(2));cnum=add(a,scl(den,F.a(MM,F.n(E(MUL[ADD[1][NEG[n]]][MUL[D][D]])))))\n  g=add(scl(mul(cnum,cnum),E(2)),scl(mul(cnum,a),E(2)),mul(add(scl(q2,E(2)),[E(6)]),a,a))\n  h=gcd0(f,g,F)\n  if B is not None:h=gcd0(h,add(scl(den,E(B)),scl(num,E(6))),F)\n  bad=mul(q,den)\n  while len(h)>1:\n   gg=gcd0(h,bad,F)\n   if len(gg)<=1:break\n   h,rem=div0(h,gg,F);assert not rem\n  if not h or len(h)>1:return True\n return False\nbits,G,ref=next(refs41());D4,B4,k=calc41(G,ref);assert bits==(1,1,1);B=[MUL[ADD[2][NEG[v]]][INV[5]] for v in B4];stats=Counter();ns=[MUL[x][x] for x in (10,45)]\nfor side in range(2):\n d=D4[side];other=D4[1-side];n=ns[side]\n for mask,Ds,t in absent_cases(other,k,15):\n  budget=31-3*mask.bit_count();absent=[j for j in range(8) if not mask>>j&1];assert len(absent)>budget-16\n  lower=99\n  for j in absent:\n   for D,MM in anchor(B[j],n):\n    t0=MUL[ADD[D][NEG[d[j]]]][INV[k[j]]];Dr=[ADD[a][MUL[b][t0]] for a,b in zip(d,k)]\n    lo=16+sum(not poss(v,MM,n,B[jj] if jj in absent else None) for jj,v in enumerate(Dr));lower=min(lower,lo)\n  stats[3*mask.bit_count(),budget,lower]+=1\nassert stats==Counter({(15,16,20):8,(12,19,20):2,(15,16,21):2}),stats\nprint(\'ROOT_L4H1_FULL_COLUMN\',stats,\'cache\',poss.cache_info())\n', 'verify_m31_l4h1_both_absent.py': "exec(open('verify_m31_l4h1_fullcolumn.py').read().split('bits,G,ref=next(refs41());')[0])\nbits,G,ref=next(refs41());D4,B4,k=calc41(G,ref);ns=[MUL[x][x] for x in (10,45)];params=set();patterns=[]\nfor (a,Da,t),(b,Db,s) in product(absent_cases(D4[0],k),absent_cases(D4[1],k)):\n count=3*(a.bit_count()+b.bit_count())\n if a|b!=255 or count>31:continue\n extra=0\n for j in range(8):\n  if (a>>j&1) and not (b>>j&1) and Da[j]:params.add((MUL[ADD[3][NEG[B4[j]]]][INV[5]],Da[j],0));extra+=1\n  if (b>>j&1) and not (a>>j&1) and Db[j]:params.add((MUL[ADD[3][NEG[B4[j]]]][INV[5]],Db[j],1));extra+=1\n patterns.append(count+extra)\nprint('params',params,'patterns',Counter(patterns));assert len(patterns)==16 and min(patterns)==34\nassert params=={(0,10,1),(0,11,0),(3,10,1),(3,11,0)}\ndef add(*x):\n z=[]\n for a in x:z=pa0(z,a,F)\n return z\ndef mul(*x):\n z=[F.one]\n for a in x:z=pm0(z,a,F)\n return z\ndef scl(a,s):return ps0(a,s,F)\nfor B,D,side in sorted(params):\n EE=ADD[3][NEG[MUL[5][B]]];A10=ADD[MUL[B][D]][NEG[MUL[MUL[D][ADD[EE][5]]][INV[5]]]];C1=ADD[MUL[D][D]][MUL[B][EE]];A2=ADD[MUL[D][D]][NEG[MUL[MUL[ADD[EE][6]][ADD[EE][5]]][INV[5]]]];C20=MUL[ADD[MUL[2][EE]][6]][D];assert A2\n qpoly=pa([MUL[C1][A2]],ps(pm([A10,6],[C20,5]),6));assert len(qpoly)==3 and qpoly[0]\n roots=split([E(a) for a in qpoly],F);assert len(roots)==2\n for K in roots:\n  assert K!=F.zero;qi=F.m(F.n(F.a(E(C20),F.m(E(5),K))),E(INV[A2]));pt=F.a(E(D),F.n(F.m(qi,E(MUL[ADD[EE][5]][INV[5]]))));rt=F.a(E(EE),F.m(qi,E(D)));ki=F.i(K)\n  s1=F.a(F.m(F.m(pt,pt),ki),F.n(F.m(E(2),qi)));s2=F.a(F.m(qi,qi),F.n(F.m(E(2),F.m(F.m(pt,rt),ki))));s3=F.m(F.m(rt,rt),ki)\n  denprod=F.a(F.a(E(6),F.m(E(4),F.a(F.m(s1,s1),F.n(F.m(E(2),s2))))),F.a(F.m(E(5),F.a(F.m(s2,s2),F.n(F.m(E(2),F.m(s1,s3))))),F.m(s3,s3)));assert denprod!=F.zero\n  Wprod=F.m(s3,F.i(denprod));v=[F.zero,F.one];L=[E(5),F.zero,F.one];AA=scl(mul(L,L),F.m(E(2),Wprod));C=add(AA,scl(mul(v,add(scl(L,E(D)),scl(v,E(5)))),E(MUL[ADD[ns[side]][6]][D])));g=add(mul(v,add(scl(mul(C,C),E(2)),scl(mul(C,AA),E(2)),scl(mul(AA,AA),E(6)))),scl(mul(AA,AA),F.m(E(2),s3)));cubic=[F.n(s3),s2,F.n(s1),F.one];gg=gcd0(g,cubic,F);print('EXCLUSIVE',B,D,side,'degree',len(gg)-1);assert len(gg)==1\nprint('ROOT_L4H1_BOTH_ABSENT_PASS')\n", 'explore_m31_l3h2_covariance.py': "exec(open('explore_m31_l1h4_mass_odd.py').read().split('for G,ref in refs():')[0])\ndef refs32():\n for t in (1,6):\n  A=[[0,1,1],[1,0,t],[1,t,0]]\n  for v in (10,45):\n   C=[[1,v],[v,1]];G=[[0]*7 for _ in range(7)]\n   for i in range(3):\n    for j in range(3):G[i][j]=MUL[7][A[i][j]]\n   for i in range(2):\n    for j in range(2):G[i+3][j+3]=C[i][j]\n   G[5][6]=G[6][5]=1;ref=[]\n   for i in range(5):\n    x=[0]*7;x[i]=1;ref.append((x,0 if i<3 else 1,1 if i<3 else 0,1 if i<3 else 3))\n   yield G,ref\ndef calc(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi;zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def pair(a,b):return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def cv(a,b):\n  z=dot(a,[dot(row,b)for row in Mi])\n  for v,w in zz:z=ADD[z][NEG[MUL[w][MUL[dot(a,v)][dot(b,v)]]]]\n  return z\n def high(J):\n  if not J:return tr+[0]*8\n  if len(J)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[3+J[0]]]+[0]\n  i,j=J;a,b=G[i+3],G[j+3];return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(a,b),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[x][y]]]]for x,y in zip(a,b)]+[0]\n # D Fourier along even subsets low of degree≤2 (empty uses square low0), high≤2.\n dm={};Ls=[tuple(MUL[INV[7]][v]for v in G[i])for i in range(3)]\n for J in [(),(0,1),(0,2),(1,2)]:\n  a,b=J if J else(0,0);f=pair(Ls[a],Ls[b])+[0]*8\n  for K in [(),(0,),(1,),(0,1)]:dm[J,K]=cv(f,high(K))\n # B1 degree1 low and all high chars -> zero\n for j in range(3):\n  f=[0]*28+list(Ls[j])+[0]\n  for K in [(),(0,),(1,),(0,1)]:assert cv(f,high(K))==0\n # B3 degree1 or3 low and high degree≤1 -> zero\n for J in [(0,0,0),(1,1,1),(2,2,2),(0,1,2)]:\n  a,b,c=J;f=pair(Ls[a],Ls[b])+[0]*8\n  # low linear times high sign\n  for K in [(),(0,),(1,)]:\n   g=[0]*28+list(Ls[c])+[0]if not K else [MUL[INV[7]][x]for x in pair(Ls[c],G[3+K[0]])]+[NEG[MUL[MUL[3][INV[7]]][x]]for x in Ls[c]]+[0]\n   assert cv(f,g)==0\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n D=[]\n for s in((1,)+p for p in product((1,6),repeat=2)):\n  row=[]\n  for q in product((1,6),repeat=2):\n   row.append(MUL[INV[16%7]][dot(list(dm.values()),[ch(s,J)*ch(q,K)%7 for J,K in dm])])\n  D.append(row)\n return D\nfor G,ref in refs32():\n D=calc(G,ref);print('D matrix',D,'nonzero',sum(v!=0 for r in D for v in r))\n", 'explore_m31_l2h3_tripleton_params.py': "exec(open('explore_m31_l2h3_uniform_support.py').read().split('G,ref=next(refs23())')[0])\n# F49 polynomial factorization by finite trial degree<=2.\ndef trim(a):\n a=list(a)\n while a and not a[-1]:a.pop()\n return a\ndef pa(a,b):\n c=[0]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ADD[c[i]][x]\n return trim(c)\ndef pm(a,b):\n if not a or not b:return []\n c=[0]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]\n return trim(c)\ndef ps(a,s):return trim([MUL[x][s]for x in a])\ndef pe(a,x):\n y=0\n for c in reversed(a):y=ADD[MUL[y][x]][c]\n return y\ndef pd(a,b):\n a=trim(a);q=[0]*max(0,len(a)-len(b)+1)\n while len(a)>=len(b):\n  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t\n  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]\n  a=trim(a)\n return trim(q),a\nquad=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]\ndef factor(a):\n a=ps(a,INV[a[-1]]);out=[]\n for x in range(49):\n  f=(NEG[x],1)\n  while len(a)>1 and pe(a,x)==0:\n   q,r=pd(a,f);assert not r;a=q;out.append(f)\n if len(a)>4:\n  for f in quad:\n   q,r=pd(a,f)\n   if not r:out.append(f);a=q;break\n if len(a)>1:out.append(tuple(a))\n return out\nG,ref=next(refs23());B=mass(G,ref);params=set()\nfor eps in(1,6):\n d,k=Drow(G,ref,eps)\n for t in set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k)):\n  D=[ADD[a][MUL[b][t]]for a,b in zip(d,k)]\n  if sum(v!=0 for v in D)>5:continue\n  for j,v in enumerate(D):\n   if v:params.add((B[j],v,eps))\nfor B,D,eps in sorted(params):\n E=ADD[3][NEG[MUL[5][B]]]\n A=[ADD[ADD[E][6]][NEG[MUL[MUL[D][D]][INV[B]]]],0,NEG[INV[D]]]\n U=[0,ADD[MUL[E][INV[D]]][MUL[D][INV[B]]]]\n C=[0,ADD[MUL[ADD[2][NEG[E]]][INV[D]]][NEG[MUL[D][INV[B]]]]]\n V=[ADD[NEG[MUL[MUL[E][ADD[2][NEG[E]]]][INV[D]]]][MUL[5][D]],0,INV[B]]\n F=pa(pm(A,V),ps(pm(C,U),6))\n if not F:print('degenerate',B,D,eps);continue\n print(B,D,eps,'degree',len(F)-1,'factor degrees',[len(f)-1 for f in factor(F)],'poly',F)\n", 'explore_m31_l2h3_uniform_support.py': "exec(open('explore_m31_l2h3_nonsingular.py').read().split('stats=Counter();bounds=Counter()')[0])\ndef mass(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def pair(a,b):return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def f(S):\n  if not S:return tr+[0]*8\n  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][v]]]for v in tr]+[MUL[INV[7]][v]for v in G[S[0]+2]]+[0]\n  i,j=S;a,b=G[i+2],G[j+2]\n  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(a,b),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[x][y]]]]for x,y in zip(a,b)]+[0]\n wm={}\n for k in range(4):\n  for J in combinations(range(3),k):\n   a=f(J[:2]);b=f(J[2:]);v=dot(a,[dot(row,b)for row in Mi])\n   for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]\n   wm[J]=v\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n return [dot(list(wm.values()),[ch(s,J)for J in wm])for s in product((1,6),repeat=3)] # 1/8=1 mod7\nG,ref=next(refs23());B=mass(G,ref);print('mass B high',B)\nrows=[]\nfor eps in(1,6):\n d,k=Drow(G,ref,eps);cases=[(255,16,None)]\n for t in sorted(set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k))):\n  D=[ADD[x][MUL[y][t]]for x,y in zip(d,k)];mask=sum(1<<j for j,x in enumerate(D)if x)\n  for S0 in range(255):\n   if S0&mask==mask and 3*S0.bit_count()<=31:cases.append((S0,3*S0.bit_count(),t))\n rows.append(cases)\npatterns=Counter();examples={}\nfor a,b in product(*rows):\n ma,na,ta=a;mb,nb,tb=b\n if na+nb>31:continue\n if any(v and not (ma|mb)>>j&1 for j,v in enumerate(B)):continue\n key=(ta is None,tb is None,na,nb,ta,tb);patterns[key]+=1;examples.setdefault(key,(ma,mb))\nprint('feasible relaxed patterns',patterns,'examples',examples)\n", 'explore_m31_l2h3_nonsingular.py': "exec(open('explore_m31_l1h4_mass_odd.py').read().split('for G,ref in refs():')[0])\n# overwrite refs for mixed full rank5.\ndef refs23():\n A=[[0,1],[1,0]];hp=list(combinations(range(3),2));seen=set()\n for bits in product((10,45),repeat=3):\n  C=[[1 if i==j else 0 for j in range(3)]for i in range(3)]\n  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v\n  sig=min(tuple(C[p[i]][p[j]]if f==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(3))for f in(0,1))\n  if sig in seen:continue\n  seen.add(sig);G=[[0]*7 for _ in range(7)]\n  G[0][1]=G[1][0]=7;G[5][6]=G[6][5]=1\n  for i in range(3):\n   for j in range(3):G[i+2][j+2]=C[i][j]\n  ref=[]\n  for i in range(5):\n   x=[0]*7;x[i]=1;ref.append((x,0 if i<2 else 1,1 if i<2 else 0,1 if i<2 else 3))\n  yield G,ref\ndef Drow(G,ref,eps):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi;zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def prodlin(a,b):return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def high(S):\n  if not S:return tr+[0]*8\n  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]+2]]+[0]\n  i,j=S;a,b=G[i+2],G[j+2]\n  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(prodlin(a,b),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(a,b)]+[0]\n def cv(a,b):\n  v=dot(a,[dot(row,b)for row in Mi])\n  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]\n  return v\n # linear omega*indicator\n L=[MUL[INV[MUL[2][7]]][ADD[a][MUL[eps][b]]]for a,b in zip(G[0],G[1])]\n def odd(S):\n  if not S:return [0]*28+L+[0]\n  j=S[0];return [MUL[INV[7]][v]for v in prodlin(L,G[j+2])]+[NEG[MUL[MUL[3][INV[7]]][v]]for v in L]+[0]\n # D=u*indicator: low pairing0/theta * omega I_s\n U=[MUL[INV[7]][x]for x in G[0]];Dfun=prodlin(L,U)+[0]*8\n # low-normal quadratic; homogeneous high parity if absent\n Nf=[prodlin(L,G[w])+[0]*8 for w in (5,6)]\n dm={}\n for d in range(4):\n  for J in combinations(range(3),d):\n   assert cv(odd(J[:1]),high(J[1:]))==0\n   if d<=2:\n    dm[J]=cv(Dfun,high(J))\n    for f in Nf:assert cv(f,high(J))==0\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n ss=list(product((1,6),repeat=3));d=[MUL[INV[8%7]][dot(list(dm.values()),[ch(s,J)for J in dm])]for s in ss];k=[ch(s,range(3))for s in ss]\n return d,k\ndef trim(a):\n a=list(a)\n while a and not a[-1]:a.pop()\n return a\ndef pd(a,b):\n a=trim(a);v=INV[b[-1]]\n while len(a)>=len(b):\n  k=len(a)-len(b);t=MUL[a[-1]][v]\n  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]\n  a=trim(a)\n return a\ndef gcd(a,b):\n while b:a,b=b,pd(a,b)\n return len(a)-1\nstats=Counter();bounds=Counter()\nfor G,ref in refs23():\n rows=[]\n for eps in (1,6):\n  d,k=Drow(G,ref,eps);R=MUL[7][MUL[2][eps]];crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k));bd=16\n  for t in crit:\n   D=[ADD[a][MUL[b][t]]for a,b in zip(d,k)];nz=sum(v!=0 for v in D)\n   fail=sum(gcd([MUL[5][v],5,v],[3,MUL[2][R],ADD[MUL[R][R]][2]])<=0 for v in D if v)\n   lower=2*nz+fail;stats[nz,fail,lower]+=1;bd=min(bd,lower)\n  rows.append(bd)\n bounds[sum(rows)]+=1;print('rows',rows)\nprint('stats',stats,'bounds',bounds)\n", 'explore_m31_l1h4_mass_odd.py': "# direct covariance for four high plus one isotropic low reference\nexec(open('explore_m30_mixed_feature_rank.py').read().split('def rank_coeff')[0])\nfrom itertools import permutations\nP=[(i,j)for i in range(7)for j in range(i,7)]\ndef refs():\n hp=list(combinations(range(4),2));seen=set()\n for bits in product((10,45),repeat=6):\n  C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]\n  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v\n  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(4))for flip in(0,1))\n  if sig in seen:continue\n  seen.add(sig);D=inv(C)\n  if D is None:continue\n  G=[row+[0]*3 for row in C]+[[0]*4+[0,1,0],[0]*4+[1,0,0],[0]*4+[0,0,1]]\n  ref=[]\n  for i in range(4):\n   x=[0]*7;x[i]=1;ref.append((x,1,0,3))\n  ref.append(([0]*4+[1,0,0],0,1,1))\n  yield G,ref\ndef calc(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi\n zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def pair(i,j):\n  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def high(S):\n  if not S:return tr+[0]*8\n  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]\n  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]\n def odd(S):\n  if not S:return [0]*28+[MUL[INV[7]][v]for v in G[4]]+[0]\n  j=S[0];return [MUL[INV[6]][v]for v in pair(4,j)]+[MUL[INV[6]][NEG[MUL[3][v]]]for v in G[4]]+[0]\n def cov(a,b):\n  v=dot(a,[dot(row,b)for row in Mi])\n  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]\n  return v\n wm={};om={}\n for d in range(5):\n  for J in combinations(range(4),d):wm[J]=cov(high(J[:2]),high(J[2:]))\n for d in range(4):\n  for J in combinations(range(4),d):om[J]=cov(odd(J[:1]),high(J[1:]))\n assert all(x==0 for x in om.values())\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n B=[MUL[INV[16%7]][dot(list(wm.values()),[ch(s,J)for J in wm])]for s in product((1,6),repeat=4)]\n return B\nfor G,ref in refs():\n B=calc(G,ref);nz=sum(x!=0 for x in B)\n ts=Counter(MUL[MUL[b][b]][MUL[b][ADD[1][NEG[MUL[5][b]]]]]for b in B if b and ADD[1][NEG[MUL[5][b]]])\n print('B',B,'nonzero',nz,'singleton t4 distribution',ts)\n", 'explore_m30_mixed_feature_rank.py': 'from itertools import product,combinations\nfrom collections import Counter\n# F49 theta²=6; alpha,beta=3±theta.\nADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]\nNEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]\nMUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]\nINV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]\ndef dot(x,y):\n z=0\n for a,b in zip(x,y):z=ADD[z][MUL[a][b]]\n return z\ndef inv(A):\n n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]\n for j in range(n):\n  i=next((i for i in range(j,n)if M[i][j]),None)\n  if i is None:return None\n  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]\n  for i in range(n):\n   if i!=j:\n    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]\n return [a[n:]for a in M]\ndef low(r):\n ps=list(combinations(range(1,r),2))\n for bits in product((1,6),repeat=len(ps)):\n  A=[[0]*r for _ in range(r)]\n  for j in range(1,r):A[0][j]=A[j][0]=1\n  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a\n  B=inv(A)\n  if B is None:continue\n  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]\ndef high(h):\n for bits in product((10,45),repeat=h*(h-1)//2):\n  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]\n  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a\n  B=inv(A)\n  if B is None:continue\n  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]\ndef rank_coeff(L,H):\n r=len(L[0][0]);h=len(H[0][0]);assert r+h==6\n basis={}\n def insert(col):\n  for k,row in sorted(basis.items()):\n   t=col[k]\n   if t:col=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(col,row)]\n  k=next((i for i,a in enumerate(col)if a),None)\n  if k is not None:basis[k]=[MUL[INV[col[k]]][a]for a in col]\n for v,r0 in L:\n  for z,n in H:\n   # x_i = omega*v_i in low, z_i in high, a in normal.\n   coords=[(1,x)for x in v]+[(0,x)for x in z]+[(2,1)]\n   columns=[[0]*36 for _ in range(5)]\n   for k,(i,j)in enumerate(combinations(range(8),2)): # 28 pairs i<j-1 or same diag via j-1\n    m,x=coords[i];p,y=coords[j-1];f=MUL[x][y]\n    if m==p==2:\n     columns[0][k]=MUL[f][ADD[1][NEG[n]]];columns[3][k]=NEG[MUL[f][r0]]\n    else:\n     idx={(0,0):0,(0,1):1,(0,2):2,(1,1):3,(1,2):4}[tuple(sorted((m,p)))]\n     columns[idx][k]=f\n   for k,(m,x)in enumerate(coords,28):columns[m][k]=x\n   columns[3][35]=1\n   for c in columns:insert(c)\n return len(basis)\nfor r,h in [(2,4),(3,3),(4,2),(5,1)]:\n ls=list(low(r));hs=list(high(h));counts=Counter(rank_coeff(L,H)for L in ls for H in hs)\n print(r,h,len(ls),len(hs),counts,flush=True)\n', 'explore_m30_low6_singular.py': "from itertools import product,combinations\nfrom collections import Counter,defaultdict\np=7;n=6\nADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]\nNEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]\nMUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]\nINV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]\nROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}\npairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]\nsigns=[(1,)+s for s in product((1,6),repeat=n-1)]\ndef dot(x,y):return sum(a*b for a,b in zip(x,y))%7\ndef inverse(A):\n M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]\n for j in range(n):\n  i=next((i for i in range(j,n)if M[i][j]),None)\n  if i is None:return None\n  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]\n  for i in range(n):\n   if i!=j:\n    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]\n return [row[n:]for row in M]\nfrom itertools import permutations\nn=6;ps=list(combinations(range(1,n),2))\ndef mat(bits):\n A=[[0]*n for _ in range(n)]\n for i in range(1,n):A[0][i]=A[i][0]=1\n for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a\n return A\ndef orbit(bits):\n A=mat(bits);out=set()\n for p in permutations(range(n)):\n  d=[1]+[A[p[0]][p[j]] for j in range(1,n)]\n  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in ps))\n return out\nremaining=set(product((1,6),repeat=len(ps)));reps=[]\nwhile remaining:\n b=min(remaining);orbs=orbit(b);assert b in orbs and orbs<=remaining;remaining-=orbs;reps.append((b,len(orbs)))\nprint('orbits',len(reps),'sizes',Counter(k for b,k in reps),'sum',sum(k for b,k in reps))\n\n\nparams=Counter();lowrecs=[]\nfor bits,orbit_size in reps:\n A=mat(bits);B=inverse(A)\n if B is None:continue\n M=[]\n for s in signs:\n  x=tuple(dot(row,s)for row in B);M.append((s,x,dot(s,x)))\n lowrecs.append((A,M))\n for s0,x0,r0 in M:\n  for s,x,r in M:\n   for u0 in (3,4):params[r0,r,dot(s,x0),u0]+=1\nprint('nonsingular orbits',len(lowrecs),'parameter count',len(params),flush=True)\ndef trim(a):\n a=list(a)\n while a and not a[-1]:a.pop()\n return a\ndef pa(a,b):\n c=[0]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ADD[c[i]][x]\n return trim(c)\ndef pm(a,b):\n c=[0]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]\n return trim(c)\ndef ps(a,s):return trim([MUL[x][s]for x in a])\ndef pe(a,x):\n y=0\n for c in reversed(a):y=ADD[MUL[y][x]][c]\n return y\ndef div(a,b):\n a=trim(a);q=[0]*max(0,len(a)-len(b)+1)\n while len(a)>=len(b):\n  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t\n  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]\n  a=trim(a)\n return trim(q),a\nirreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]\ndef factor(a):\n a=ps(a,INV[a[-1]]);out=[]\n for x in range(49):\n  f=(NEG[x],1)\n  while len(a)>1 and pe(a,x)==0:\n   q,r=div(a,f);assert not r;a=q;out.append(f)\n if len(a)>4:\n  for f in irreducible_quads:\n   q,r=div(a,f)\n   if not r:out.append(f);a=q;break\n if len(a)>1:out.append(tuple(a))\n return out\n\nfrom collections import defaultdict\nfrom functools import lru_cache\nfrom random import Random\nrng=Random(29061)\n# Generic exact finite-field tower, normalized immutable tuples.\nclass Base:\n size=49;zero=0;one=1\n def a(self,x,y):return ADD[x][y]\n def n(self,x):return NEG[x]\n def m(self,x,y):return MUL[x][y]\n def i(self,x):assert x;return INV[x]\n def embed(self,x):return x\n def rand(self):return rng.randrange(49)\n def p(self,x,n):\n  y=self.one\n  while n:\n   if n&1:y=self.m(y,x)\n   x=self.m(x,x);n//=2\n  return y\nclass Ext:\n def __init__(self,F,f):\n  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d\n  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)\n def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))\n def n(self,x):return tuple(self.F.n(a)for a in x)\n def m(self,x,y):\n  F=self.F;d=self.d;c=[F.zero]*(2*d-1)\n  for i,a in enumerate(x):\n   if a==F.zero:continue\n   for j,b in enumerate(y):\n    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))\n  for j in range(2*d-2,d-1,-1):\n   if c[j]==F.zero:continue\n   for i,a in enumerate(self.f[:-1]):\n    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))\n  return tuple(c[:d])\n def p(self,x,n):\n  y=self.one\n  while n:\n   if n&1:y=self.m(y,x)\n   x=self.m(x,x);n//=2\n  return y\n def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)\n def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)\n def rand(self):return tuple(self.F.rand()for _ in range(self.d))\nF=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)\nE2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2\nD2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))\nE4=Ext(E2,[E2.n(D2),E2.zero,E2.one])\n# fixed cubic irreducible over F49\nf3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))\nK3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)\nE6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])\n# polynomial arithmetic and exact splitting in fields containing all roots.\ndef tr(a,F):\n a=list(a)\n while a and a[-1]==F.zero:a.pop()\n return a\ndef pa0(a,b,F):\n c=[F.zero]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=F.a(c[i],x)\n return tr(c,F)\ndef pm0(a,b,F):\n c=[F.zero]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))\n return tr(c,F)\ndef ps0(a,s,F):return tr([F.m(x,s)for x in a],F)\ndef div0(a,b,F):\n a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])\n while len(a)>=len(b):\n  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t\n  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))\n  a=tr(a,F)\n return tr(q,F),a\ndef gcd0(a,b,F):\n while b:a,b=b,div0(a,b,F)[1]\n return ps0(a,F.i(a[-1]),F) if a else []\ndef powmod(a,k,f,F):\n y=[F.one]\n while k:\n  if k&1:y=div0(pm0(y,a,F),f,F)[1]\n  a=div0(pm0(a,a,F),f,F)[1];k//=2\n return y\ndef pe0(a,x,F):\n y=F.zero\n for c in reversed(a):y=F.a(F.m(y,x),c)\n return y\ndef split(f,F):\n if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]\n for _ in range(1000):\n  a=[F.rand(),F.one]\n  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)\n  h=gcd0(g,f,F)\n  if 1<len(h)<len(f):\n   q,r=div0(f,h,F);assert not r\n   return split(h,F)+split(q,F)\n raise AssertionError('split exhausted')\n\nL12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed\n# f3 irreducible over E4 since base degree3 and 4 are coprime.\ndef emb4(x):return (x,E4.zero,E4.zero)\ndef emb3(x):return tuple(E4.embed(a)for a in x)\n@lru_cache(None)\ndef roots(f):\n d=len(f)-1\n if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)\n F0=K3 if d==3 else E4\n poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))\n assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)\n return tuple((emb3(x)if d==3 else emb4(x))for x in rr)\n# square root in E4 for K=0 or c=0 roots: quantities lie in F49²\n@lru_cache(None)\ndef sqrt4(x):\n assert x[1:]==(E4.zero,E4.zero)\n v=x[0]\n if v==E4.zero:return FF.zero\n rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2\n return emb4(rr[0])\n\ndef equation(r0,r,rc,u0):\n K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq\n B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])\n N=pa([NEG[a0sq],0,1],ps(W,B));F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]]))if K else N\n assert F\n fs=factor(F);facprod=[1]\n for f in fs:facprod=pm(facprod,f)\n assert facprod==ps(F,INV[F[-1]])\n return K,a0sq,W,N,fs,F\nEq={p:equation(*p)for p in params}\n@lru_cache(None)\ndef types(r0,r,rc,u0):\n K,a0sq,W,N,fs,F=Eq[r0,r,rc,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)\n cs=set(c for f in fs for c in roots(tuple(f)));out=set()\n assert all(pe0([E(a)for a in F],c,FF)==FF.zero for c in cs)\n for c in cs:\n  u=pe0([E(a)for a in W],c,FF)\n  if u==FF.zero:continue\n  if K and c!=FF.zero:\n   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),c)));oms=[om]\n  else:\n   om=sqrt4(u);oms=[om,FF.n(om)]\n  for om in oms:\n   if FF.m(om,om)!=u:continue\n   a=FF.m(FF.a(c,FF.n(FF.m(E(K),om))),a0i)\n   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=FF.one:continue\n   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero\n   out.add((om,a,u))\n return tuple(sorted(out))\nall_types={p:types(*p)for p in params}\nprint('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)\n@lru_cache(None)\ndef compat(A,B,rc):\n om,a,u=A;om1,a1,u1=B;c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1))\n return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,u1)))==FF.zero\ndef maximal_cliques(adj):\n out=[]\n def rec(R,P,X):\n  if not P and not X:out.append(R);return\n  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0\n  mask=P&~adj[u]\n  while mask:\n   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi\n   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi\n rec(0,(1<<len(adj))-1,0);return out\n\nstats=Counter();clstats=Counter();zeropat=Counter();examples={};structures=Counter();seen=set();colorstats=Counter()\nfor A,M in lowrecs:\n for s0,x0,r0 in M:\n  for u0 in(3,4):\n   a0=sqrt4(E(ADD[1][NEG[MUL[MUL[7][r0]][u0]]]));anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,anchor)]\n   for s,x,r in M:\n    for ty in all_types[r0,r,dot(s,x0),u0]:\n     if (s,x,ty)!=tv[0]:tv.append((s,x,ty))\n   stats[len(tv)]+=1\n   adj=[0]*len(tv)\n   for a,b in combinations(range(len(tv)),2):\n    if compat(tv[a][2],tv[b][2],dot(tv[a][0],tv[b][1])):adj[a]|=1<<b;adj[b]|=1<<a\n   sg=[FF.m(ty[2],ty[2])==E(2)for s,x,ty in tv]\n   for i in range(1,len(tv)):\n    if sg[i]:structures[tv[i][0]==s0,tv[i][2][2]==FF.n(anchor[2]),tv[i][2][2]==anchor[2]]+=1\n   bins=[]\n   for i in sorted(range(len(tv)),key=lambda i:(-adj[i].bit_count(),i)):\n    for j,mask in enumerate(bins):\n     if not (adj[i]&mask):bins[j]|=1<<i;break\n    else:bins.append(1<<i)\n   assert all(not(adj[i]&mask)for mask in bins for i in range(len(tv))if mask>>i&1)\n   colorstats[sum(max(2 if sg[i]else 1 for i in range(len(tv))if mask>>i&1) for mask in bins)]+=1\n   for mask in maximal_cliques(adj):\n    if not mask&1:continue\n    ss=sum(1 for i in range(len(tv))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss\n    key=(ss,nn);clstats[key]+=1\n    if key not in examples:examples[key]=(A, [tv[z]for z in range(len(tv))if mask>>z&1])\nprint('orbits',len(lowrecs),'weighted color bounds',sorted(colorstats.items()))\nprint('candidate counts',sorted(stats.items()))\nprint('anchored cliques',sorted(clstats.items()))\nprint('singular structure',structures)\nprint('cache',compat.cache_info())\n\n\n"}
SHA256={'verify_m31_l4h1_covariance.py': 'a5d46d4f2847ce82758316ac3108a24afe3cc3c0ef6d5fcf52dabef045520d63', 'verify_m31_l4h1_fullcolumn.py': '3babfbf1c4122c953afd32d301697ee0b515993471df9f1cd1f455ce0a9e93a4', 'verify_m31_l4h1_both_absent.py': '1ce2e22ac2a222fa9d45c8fec6dfa17e6829d0bbc41e72ac0a56e1eb0ebc7392', 'explore_m31_l3h2_covariance.py': 'c2081e0c93c6c6e5ab111b54ee87e2a34ef31eaf688d5a88f4b82a88e85e5836', 'explore_m31_l2h3_tripleton_params.py': 'ad186ed668c3c5a13cac9cb122e2e69595f8ed9112a0960f71125d5eab029e76', 'explore_m31_l2h3_uniform_support.py': 'ac0359b03464c069c636fd1e6b826384b73c2bdd261396986eda4395b1832fe8', 'explore_m31_l2h3_nonsingular.py': 'f67e2e38cbeff0632cab68b34114439703d5294eacda4ab12c06fac4b27d3de9', 'explore_m31_l1h4_mass_odd.py': '68763e18baea9ad9b6f4e03511b2d65626fc0884064329aafd003c18671912ec', 'explore_m30_mixed_feature_rank.py': 'f58cf0e17e99f6f0ff68df335819146b118dc919ce9aa6c383f58d825e73b471', 'explore_m30_low6_singular.py': 'c51422cdfe11759fcf630ebe4f90d21c4b5caf4af0661d6066e6b0390fdd81ce'}
with tempfile.TemporaryDirectory(prefix='r8-l4h1-') as tmp:
 root=pathlib.Path(tmp)
 for name,s in SOURCES.items():
  b=s.encode();assert hashlib.sha256(b).hexdigest()==SHA256[name];(root/name).write_bytes(b)
 for name in ('verify_m31_l4h1_covariance.py','verify_m31_l4h1_fullcolumn.py','verify_m31_l4h1_both_absent.py'):
  p=subprocess.run([sys.executable,name],cwd=root,text=True,capture_output=True,check=True);print(p.stdout,flush=True)
  if name.endswith('covariance.py'):
   lines=p.stdout.splitlines();assert len(lines)==8 and sum('absent [18, 18]' in line for line in lines)==6 and sum('absent [12, 12]' in line for line in lines)==2
  else:assert 'ROOT_L4H1' in p.stdout
print('ALL_R8_L4H1_SCOPED_REPLAYS_PASS')
```

```text
(1, 1, 1) [[30, 0, 0, 11, 0, 11, 11, 0], [33, 0, 0, 10, 0, 10, 10, 0]] [1, 2, 2, 3, 2, 3, 3, 2] [1, 6, 6, 1, 6, 1, 1, 6] absent [12, 12]
(1, 1, 6) [[41, 45, 45, 15, 11, 0, 0, 11], [36, 46, 46, 20, 10, 0, 0, 10]] [3, 1, 1, 3, 1, 4, 4, 1] [1, 6, 6, 1, 6, 1, 1, 6] absent [18, 18]
(1, 6, 1) [[41, 45, 11, 0, 45, 15, 0, 11], [36, 46, 10, 0, 46, 20, 0, 10]] [3, 1, 1, 4, 1, 3, 4, 1] [1, 6, 6, 1, 6, 1, 1, 6] absent [18, 18]
(1, 6, 6) [[45, 41, 0, 11, 0, 11, 45, 15], [46, 36, 0, 10, 0, 10, 46, 20]] [1, 3, 4, 1, 4, 1, 1, 3] [1, 6, 6, 1, 6, 1, 1, 6] absent [18, 18]
(6, 1, 1) [[41, 11, 45, 0, 45, 0, 15, 11], [36, 10, 46, 0, 46, 0, 20, 10]] [3, 1, 1, 4, 1, 4, 3, 1] [1, 6, 6, 1, 6, 1, 1, 6] absent [18, 18]
(6, 1, 6) [[45, 0, 41, 11, 0, 45, 11, 15], [46, 0, 36, 10, 0, 46, 10, 20]] [1, 4, 3, 1, 4, 1, 1, 3] [1, 6, 6, 1, 6, 1, 1, 6] absent [18, 18]
(6, 6, 1) [[45, 0, 0, 45, 41, 11, 11, 15], [46, 0, 0, 46, 36, 10, 10, 20]] [1, 4, 4, 1, 3, 1, 1, 3] [1, 6, 6, 1, 6, 1, 1, 6] absent [18, 18]
(6, 6, 6) [[0, 45, 45, 0, 45, 0, 0, 26], [0, 46, 46, 0, 46, 0, 0, 23]] [2, 3, 3, 2, 3, 2, 2, 1] [1, 6, 6, 1, 6, 1, 1, 6] absent [12, 12]

ROOT_L4H1_FULL_COLUMN Counter({(15, 16, 20): 8, (12, 19, 20): 2, (15, 16, 21): 2}) cache CacheInfo(hits=1244, misses=68, maxsize=None, currsize=68)

params {(3, 10, 1), (0, 11, 0), (0, 10, 1), (3, 11, 0)} patterns Counter({36: 14, 34: 2})
EXCLUSIVE 0 10 1 degree 0
EXCLUSIVE 0 10 1 degree 0
EXCLUSIVE 0 11 0 degree 0
EXCLUSIVE 0 11 0 degree 0
EXCLUSIVE 3 10 1 degree 0
EXCLUSIVE 3 10 1 degree 0
EXCLUSIVE 3 11 0 degree 0
EXCLUSIVE 3 11 0 degree 0
ROOT_L4H1_BOTH_ABSENT_PASS

ALL_R8_L4H1_SCOPED_REPLAYS_PASS
```


---

## Source tiny-small-complement-residual-obstruction.md

# Tiny small-complement slack-four profiles: exact matching and nonstrict Hall branch obstructions

**Group 13 mathematical research grid.** Scope D7…10, d=D−4, s=D−2, top small complementary pair plus extras {5},{2,4},{3,3},{2,2,3}. All 38 carry profiles listed in signed Hall receipt. Primitive integral balanced residual, augmented cyclic quotient, positive dual and relation atom columns supported on at most two rows. No higher-support claim. Four profiles already covered by new parametric tiny theorem: D7(3,4,5),(5,6),(2,4,6), D9(5,8). The remaining 34 are treated here.

## 1. Remaining strict Hall certificates and unmatched cases

General signed Hall row-box certificates close all potential deficiency sets in most profiles. The only unresolved sets outside previously treated parametric cases correspond to seven profiles below; we handle each explicitly. All λ and δ are numerator units (D times fractional coefficients/differences). Whenever a signed class is upper-safe and nonnegative at all rows, its integral balanced image contradicts primitive; if negative row has a coefficient exceeding x at a new strict witness, this repairs Hall deficiency.

### D7 duplicate4: (2,3,4,4)

Only duplicate4 pair overlaps, failing matching implies singleton common strict row r. Assign others to disjoint strict rows, unused s. Choose negative duplicate as the one with coefficient≥other at s. Signed j2 λ_neg=−1,λ_pos=6,λ_2=3,λ_3=1,λ_O=5, δ pair−4,+3, others−2,−3,−1. Shared upper by strict negative E4; shared lower by strict positive E4; unused s upper by orientation; other assigned strict rows upper because their strict inequality for positive E4 weight N contains `h U≥7+3N`, with δ magnitude exactly h for h1,2,3. If any row negative with neg E4 weight W, `W≥7+Σg weights`, max f numerator/g=4, x≤3W/7+4(W−7)/7<W`. Thus alternative strict witness, matching.

### D8 and D9 duplicate5: (3,5,5), (4,5,5)

Only duplicate5 pair overlaps. Let q=D−5, other special A=q, O. Use j=D−1 signed λ_neg=−q,λ_pos=5,λ_A=q,λ_O=1. Choose negative as smaller coefficient at unused s. Shared strict pair inequalities `5M≥D+qN` and `5N≥D+qM` guarantee upper and lower (q=3,4). At other assigned strict A/O rows, lower by strict bound `h U≥D+qW` on neg weight W; upper by strict bound on positive duplicate weight W with δpos=5−q and deficits −δ_A=5−q,−δ_O=D−2. At unused s, if it is a strict A/O row same argument; otherwise both duplicate coefficients V≤W nonwitness, so other f numerator contributions ≥5W−qV. Deficit ratio min of A/O is (5−q)/5 (A f numerator5), hence deficits≥(5−q)W−(5−q)qV/5, enough to pay positive δpos=(5−q)W and negative δneg=−2q V. Lower at s by orientation. Signed image in box, contradiction, matching.

### D8 (5,7)

C5,B7,O1 shared r weights M,N,S. Signed j6 λ_C=2,λ_B=−2,λ_O=2 all upper-safe, shared lower if M+S≥N. Negative B row `2W≥8+2W_C+2W_O`, x≤W/8+(7/2)(2W−8)/8=W−7/2<W.` If shared lower fails use j2 λ_C=−2,λ_B=2,λ_O=6, upper differences C−5,B+1,O−1. Shared upper by strict C (N<5M), other B nonwitness requires other f numerator≥7N, deficits≥1/7 of those contributions. Shared lower by N>M+S. Negative C row `2W≥8+2W_B+6W_O` gives x≤3W/8+(7/6)(2W−8)/8<W. Thus alternate witness, matching.

### D9 (2,5,7)

E2,C5,B7,O1, only C/B overlap. Signed j3 λ_B=−3,λ_C=3,λ_E=3,λ_O=6 all upper-safe. If shared lower holds, negative B W gives `3W≥9+3W_C+3W_E+6W_O`, x≤2W/9+(7/3)(3W−9)/9=W−7/3<W`. Otherwise shared N_B>M_C+W_E+2W_O. Use j6 λ_C=−3,λ_B=3,λ_E=6,λ_O=3, δ(C−7,B+1,E−1,O−5). Shared upper by strict C, other B nonwitness contributions≥7W paid by deficit ratio≥1/7. Shared lower by failed j3. At strict E/O rows y≥0 (strict inequality contains q_C=4 then g_E=6,g_O=3 pay negative3). Thus negative only unused s, giving `3W_C≥9+3W_B+6W_E+3W_O`, W_C>W_B. Now signed j2 λ_C=−1,λ_B=4,λ_E=5,λ_O=7, δC−5,B+2,E−2,O−1. Shared upper by strict C; assigned E/O strict pay +2 B weight as their strict inequalities contain q_B=2. At unused s upper because W_C>W_B, lower not needed. Shared y positive (N_B large). Negative C row W≥9+4W_B+5W_E+7W_O gives x≤4W/9+(7/5)(W−9)/9<W`, alternate C. Matching.

### D7 duplicate5 (2,5,5): unmatched branch, no strict matching assumption

Only high pair overlaps. Choose A5 negative as smaller coefficient at unused s (V=A weight,W=C weight), other duplicate C5; E2,O. Signed j6 λ_A=−2,λ_C=5,λ_E=2,λ_O=1, upper differences A−4,C+3,E−3,O−5. Lower at shared r by strict positive C (`5N≥7+2M`), at E/O strict rows by strict bound on negative A, at unused s by orientation. Upper at E/O strict rows by strict inequality containing q_C=2. At nonstrict s with V≤W, other f numerator ≥5W−2V and deficit ratio≥3/5, pays upper. Thus j6 must fail upper at shared r, yielding `3N≥7+4M+3W_E+5W_O` (M A weight,N C weight). Signed j2 same orientation λ_A=−3,λ_C=4,λ_E=3,λ_O=5; δA−5,C+2,E−2,O−1. Shared lower from previous inequality N>4M/3; shared upper by strict A `5M≥7+2N+...`; E/O strict rows upper and lower safe; s lower from W≥V. Thus j2 must fail upper exactly at nonstrict s: `2W≥7+5V+2W_E+W_O`. Match C to s (positive W) and A to r, other strict columns unchanged. C is single nonstrict support diagonal with bound `2B_C≥7+5W_A+2W_E+W_O`, others strict affine. Additionally combine shared A strict `5M≥7+2N+5W_E+6W_O` with j6 failure: `7M≥35+21W_E+28W_O`, so retaining A's C-child allows unary cost5, paying eliminated E/O slopes. All other comparisons use affine costs. Exact all 73 even-cycle slope products≥1 checked, odd sign positive; hence weighted cycle cuts/branches as usual, pure weak-only subsets retained separately. Exact path min10584/5>1680, pure12348/5>1680, as verified. Unmatched branch excluded, not claimed matching theorem.

### D7 duplicate3+B (2,3,3,5): unmatched branch

B5,F3 twice,E2,O. A minimal deficient subset must be B with one or both F. Positive j2 has δ_B=+2,δ_F=−3,δ_E=−2,δ_O=−1. If S contains both F, two shared strict rows each F strict, B column has exactly those two supports. At both strict F rows upper automatically by strict F (`3M≥7+2N+...`), and elsewhere no positive B; class in box contradiction. If S contains B/F pair, unique common strict r, other F/E/O strict disjoint. Shared row upper by strict F; all other strict rows likewise pay positive B weight via their strict inequalities (q_B=2). Thus positive class must reject at unique unused nonstrict s, giving `2B_B≥7+3W_F1+3W_F2+2W_E+W_O`. Match B to s (positive), F1 to r, others strict. Exact slopes for one nonstrict B row and all others original strict give min even-cycle product1 over73 orders. Cut/branch lower paths as before. Exact path1694>1680. For pure F-F cycle row congruences `X+u=kD,Y+v=lD` and strict `u≤3k−1,v≤3l−1` give determinant≥`7[(7−6)kl+k+l]≥21`. Other pure weak cycles unit affine factor. Exact min pure comparison1764>1680. Hence unmatched branch excluded.

For both nonstrict support-matched arguments all D7 numerator units, rank budget≤2 remains valid independently of strict matching. Each even deletion is paid by its affine slope times other diagonal/weight ratios (product slope≥1 and all intercepts positive). Bare cycle with strong O cut there to leaf7; any bare weak cycle uses monotone factor with product slopes≥1 (odd sign immediate). Remaining component contains O with at most one leaf and cuts to one path. These are exact lower comparisons, not feasible redrawn graphs.

## 2. Tiny direct and marked affine comparisons

Of 38 tiny profiles, 22 are closed by direct B inverse and finite compensation/multiset DP costs from broad small-complement method (all have automatic strict matching certificate). Two tiny a3 extra2+2+3 (D8,10) strict-only path relaxation undershoots; positive class j=2·3^(-1) modD gives δ duplicated F3 +1 each, B−1, E2−2 or−6, O−5 or−3. Only an F row can reject (strong B pays F child weight with slope1, E weak/ordinary strict offsets). Mark R one rejecting F; U other F. Then R diagonal≥D−δ_E W_E−δ_O W_O+W_B−W_U in addition to strict affine. All deleted non-U slopes≥1 in both bounds. Retaining k≠U, after subtracting deleted weights, lower max of f+m W_U and g−2W_U, where f=(2D−h_k)/3,g=D−δ_k,m=(D−6)/3, minimized below by `(2f+m g)/(2+m)`. Retain U, direct max D/3+(D−3)W_U/3,D−W_U yields ≥D−2. These marked costs pay removed incoming weights for cycle cuts. Exact D8 path41184>39200 and D10 path58687200>43044540; pure unmarked bounds already >reference. D10 a3 extra2+4 inverse failure similarly positive class j5, δB2,A−2,E−8,F−6,O−4; A strong, only B rejects, compressed cycle min slope1; exact path69357600>43044540, pure128118900. All three matching certified.

## 3. Final exact matched graph enumeration and complete tiny inventory

Nine remaining strict-matched cases use full canonical functional topology enumeration. Every row has strict/congruence necessary bounds; add strong inverse affine row bound when upper/parent-safe (duplicate roles checked individually). Mod-prime rank budget applies (all h units at these nine D7/8/9 cases). Two-cycle atom incomparability permits rematching to larger coefficient in each row; determinant factor≥sum diagonals−1. Odd cycle factor≥diagonal product; even length≥4 factor≥(1−1/L) product, L=∏(D−h)/h>1 checked. Monotone shape lower yields finite row diagonal caps.

For acceleration, bound each positive-class row difference from above continuously: for each diagonal B∈[minB,limit], incoming weights at least1, residual strict budget hB−D−Σ(D−k); allocate all residual to best nonnegative δ_k/(D−k), giving affine upper in B, take max endpoints. For strong inverse row do the same with budget B−D−Σg_k, take lesser of both upper bounds. If some class cannot reject any row by integral gap D, reject shape. Otherwise enumerate exact capped row alternatives by diagonal-first or weight-first modular inverse independently. For each row retain minimum diagonal for each (positive-class rejection mask, cycle weight) pair; any original positive-gate matrix below reference would map to one with same masks and cycle weights and no larger determinant (all factor signs/orientations certified). This compression is used only to prove absence of any positive-gate candidate; if one remained, abort and replay full rows before primitive claims (included guard). Both exact algorithms agree: 24,371 canonical graph/profile combinations, 1,292 under coarse shape bound, 291 continuous-gate rejected, 1,001 exact compressed choices processed, zero positive-gate matrix. This safely closes the strict matched branch in every remaining profile.

Inventory check exactly covers 38 tiny carry profiles: 22 direct-path, 9 matched graph plus above unmatched proofs, 4 earlier parametric, 2 marked duplicate3 and one D10 positive-class. All finite comparisons and unmatched branches strict > reference. Combined with 422 broad small profiles/universal large and nine inverse residual theorem, all small complementary regions now excluded. Alongside generic, near, parametric and isolated theorems and inherited lower levels, all carry profiles at D=d+4 now excluded in the stated two-sparse model. Still no wider denominator or arbitrary-support claim.

## Appendix: complete exact source and receipts

### `math-radio-two-slack-tiny/common.py`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `math-radio-four-slack-small-tiny/graph_gate.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-2;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   ranges=tighten(ranges,h,ks,B)
   if ranges is None:continue
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if h in strong and B<D+sum(w*v for w,v in zip(W,sr(h,ks))):continue
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((8, [5, 7]), (7, [2, 5, 5]), (9, [2, 5, 7]), (8, [3, 5, 5]), (9, [4, 5, 5]), (7, [2, 2, 4, 5]), (7, [2, 3, 4, 4]), (7, [2, 3, 3, 5]), (7, [2, 2, 2, 3, 5])):
  out.append(run(D,sp));open('math-radio-four-slack-small-tiny/graph_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-small-tiny/graph_replay_gate.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-2;seen=set()
 allh=sp+[1]*(N-len(sp));strong={1}
 for H in set(sp):
  if math.gcd(H,D)!=1:continue
  oth=allh[:];oth.remove(H);G={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in G.items()):strong.add(H)
 def sr(h,ks):return tuple((-k*pow(h,-1,D))%D for k in ks) if h in strong else None
 def tighten(ranges,h,ks,B):
  G=sr(h,ks)
  if G is None:return ranges
  if B<D:return None
  return [range(1,min(r.stop,(B-D-sum(v for j,v in enumerate(G) if j!=i))//G[i]+1)) for i,r in enumerate(ranges)]
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  ranges=tighten(ranges,h,ks,limit)
  if ranges is None:return out
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if h in strong:lo=max(lo,D+sum(w*v for w,v in zip(W,sr(h,ks))))
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   # Necessary continuous row-mask upper bounds; congruences and integer weights only further restrict.
   def row_upper(i,j):
    dh=(-j*h[i])%D-(D-h[i]);ds=[(-j*k)%D-(D-k) for k in ks[i]]
    def bound(co,intercept,slope):
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,co))]);base=sum(ds)-ratio*(intercept+sum(co));a=dh+ratio*slope
     return max(a*mins[i]+base,a*limits[i]+base)
    z=bound([D-k for k in ks[i]],D,h[i]);G=sr(h[i],ks[i]);return min(z,bound(G,D,1)) if G is not None else z
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):
    S['continuous_gate_rejected']+=1;continue
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # Compress row alternatives for necessary positive-class feasibility; retain minimum diagonal
   # at fixed class mask and cycle weight. If a below-cap positive candidate occurs, rerun full rows.
   fullO=O;small=[]
   for i,oo in enumerate(O):
    best={}
    for q,W,m in oo:
     k=(m,W[cycidx[i]] if i in allc else 0)
     if k not in best or q<best[k][0]:best[k]=(q,W,m)
    small.append(list(best.values()))
   O=small
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     return
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   # The compressed row lists can only certify absence of a positive gate, not signed primitive survival.
   # Track any such candidate, then fully replay the exact row lists for that shape.
   before=S['positive_gate_matrices'];rec(0,0)
   if S['positive_gate_matrices']!=before:
    raise RuntimeError(('positive gate requires full row replay',D,sp,p,h))
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((8, [5, 7]), (7, [2, 5, 5]), (9, [2, 5, 7]), (8, [3, 5, 5]), (9, [4, 5, 5]), (7, [2, 2, 4, 5]), (7, [2, 3, 4, 4]), (7, [2, 3, 3, 5]), (7, [2, 2, 2, 3, 5])):
  out.append(run(D,sp));open('math-radio-four-slack-small-tiny/graph_replay_gate_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-small-tiny/graph_gate_results.json`

```json
[
  {
    "D": 8,
    "sp": [
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 50,
      "continuous_gate_rejected": 10,
      "shape_rows_processed": 40
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 11,
      "shape_rows_processed": 9,
      "continuous_gate_rejected": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 697,
      "continuous_gate_rejected": 139,
      "shape_rows_processed": 558
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 130,
      "shape_rows_processed": 93,
      "continuous_gate_rejected": 37
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 285,
      "continuous_gate_rejected": 79,
      "shape_rows_processed": 206
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 22,
      "shape_rows_processed": 22
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 53,
      "continuous_gate_rejected": 20,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 18,
      "continuous_gate_rejected": 4,
      "shape_rows_processed": 14
    },
    "found": []
  }
]
```

### `math-radio-four-slack-small-tiny/graph_replay_gate_results.json`

```json
[
  {
    "D": 8,
    "sp": [
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 1016,
      "below_shape_bounds": 50,
      "continuous_gate_rejected": 10,
      "shape_rows_processed": 40
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 11,
      "shape_rows_processed": 9,
      "continuous_gate_rejected": 2
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      7
    ],
    "stats": {
      "canonical_cyclic_shapes": 11413,
      "below_shape_bounds": 697,
      "continuous_gate_rejected": 139,
      "shape_rows_processed": 558
    },
    "found": []
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1986,
      "below_shape_bounds": 130,
      "shape_rows_processed": 93,
      "continuous_gate_rejected": 37
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5744,
      "below_shape_bounds": 285,
      "continuous_gate_rejected": 79,
      "shape_rows_processed": 206
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 22,
      "shape_rows_processed": 22
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 53,
      "continuous_gate_rejected": 20,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 18,
      "continuous_gate_rejected": 4,
      "shape_rows_processed": 14
    },
    "found": []
  }
]
```

### `math-radio-four-slack-small-tiny/path.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[];resid=[]
for ext in ((5,),(2,4),(3,3),(2,2,3)):
 for a in range(1,max(ext)+1):
  rows=[];w=ext if a==1 else ext+(a,)
  for D in range(max(7,2*a+1),11):
   if math.gcd(a,D)!=1:continue
   B=D-a;d=D-4;h=[B,*w]+[1]*(D-3-len(w));vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
   if len(w)+1>D-2:continue
   if B in w:resid.append((ext,a,D,"duplicate",{}));continue
   g={k:(k*pow(a,-1,D))%D for k in vals if k!=B};assert all(a*v>=k for k,v in g.items());R=max(F(D-k,v) for k,v in g.items());
   if R>D-a:resid.append((ext,a,D,"matching",g));continue
   if any(v>D-k for k,v in g.items()):resid.append((ext,a,D,'inverse',g));continue
   def sl(i,k):return F(D-k) if i==1 else F(g[k]) if i==B else F(D-k,i)
   # Every simple even cycle slope product >=1; only weak edge below1 receives B, so test cycles using B plus weak roles and up to two ordinary nodes.
   # Any cycle with three or more ordinary rows can compress an O-O edge of slope D-1>=1, or has only compensated pairs.
   # At D>=31 immediate next-parent compensation by analytical bound; smaller verify directly all cycles (n<=D-2, but roles duplicates).
   if D<31:
    # If every parent receiving weak h has sufficient slope, no need longer check; otherwise enumerate special sequence and O runs, all cycles with sole B.
    bad=False
    for k in w:
     q=sl(k,B)
     if q>=1:continue
     if all(sl(i,k)*q>=1 for i in vals if i!=k or h.count(k)>1):continue
     # For each possible parent p after k if insufficient, require grandparent compensation (all remaining slopes>=1).
     for p in vals:
      if p==k and h.count(k)<2:continue
      if sl(p,k)*q>=1:continue
      if p==B:bad=True;continue
      # at least three-cycle B,k,p; if closes with B, third factor test too.
      for z in vals:
       if z==k and h.count(k)<(3 if p==k else 2):continue
       if z==p and h.count(p)<(3 if p==k else 2):continue
       if q*sl(p,k)*sl(z,p)<1:bad=True
    if bad:resid.append((ext,a,D,'compensation',g));continue
   ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
   def c(i,k):
    if k is None:return F(D,math.gcd(i,D))
    return sl(i,k)+F(D,i if i in w else 1)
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
   for n in range(2,len(w)+1):
    for cyc in set(itertools.permutations(w,n)):
     rem=list(cnt)
     for i in cyc:rem[vals.index(i)]-=1
     C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(n-1);pure.append(C*dp(tuple(rem),None,0,1))
   v=min(z,*pure) if pure else z
   rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
  bad=[r for r in rows if r[0]<=1];out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows) if rows else None,'bad':bad});print(out[-1],flush=True)
print('residual',resid);print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-small-tiny/path_log.txt`

```text
{'a': 1, 'ext': (5,), 'profiles': 1, 'min': (5.784280654410525, 10, '248981700', 43044540, 5.784280654410525, None), 'bad': []}
{'a': 2, 'ext': (5,), 'profiles': 0, 'min': None, 'bad': []}
{'a': 3, 'ext': (5,), 'profiles': 1, 'min': (2.278656015373843, 10, '98083700', 43044540, 2.278656015373843, 5.634494874378957), 'bad': []}
{'a': 4, 'ext': (5,), 'profiles': 0, 'min': None, 'bad': []}
{'a': 5, 'ext': (5,), 'profiles': 0, 'min': None, 'bad': []}
{'a': 1, 'ext': (2, 4), 'profiles': 3, 'min': (2.777142857142857, 8, '108864', 39200, 2.777142857142857, 4.959183673469388), 'bad': []}
{'a': 2, 'ext': (2, 4), 'profiles': 1, 'min': (1.9788359788359788, 9, '2120580', 1071630, 1.9788359788359788, 3.6043083900226756), 'bad': []}
{'a': 3, 'ext': (2, 4), 'profiles': 1, 'min': (1.1314285714285715, 8, '44352', 39200, 1.1314285714285715, 2.020408163265306), 'bad': []}
{'a': 4, 'ext': (2, 4), 'profiles': 1, 'min': (1.1693121693121693, 9, '1253070', 1071630, 1.1693121693121693, 2.129818594104308), 'bad': []}
{'a': 1, 'ext': (3, 3), 'profiles': 4, 'min': (2.2814814814814817, 7, '34496/9', 1680, 2.2814814814814817, 3.3185185185185184), 'bad': []}
{'a': 2, 'ext': (3, 3), 'profiles': 1, 'min': (1.7668178382464097, 9, '1893375', 1071630, 1.7668178382464097, 3.203829680020156), 'bad': []}
{'a': 3, 'ext': (3, 3), 'profiles': 3, 'min': (1.1673469387755102, 8, '45760', 39200, 1.1673469387755102, 1.7959183673469388), 'bad': []}
{'a': 1, 'ext': (2, 2, 3), 'profiles': 4, 'min': (2.005714285714286, 8, '78624', 39200, 2.005714285714286, 3.394285714285714), 'bad': []}
{'a': 2, 'ext': (2, 2, 3), 'profiles': 1, 'min': (1.3303099017384732, 9, '1425600', 1071630, 1.3303099017384732, 2.4499874023683548), 'bad': []}
{'a': 3, 'ext': (2, 2, 3), 'profiles': 3, 'min': (0.8171428571428572, 8, '32032', 39200, 0.8171428571428572, 1.3828571428571428), 'bad': [(0.8171428571428572, 8, '32032', 39200, 0.8171428571428572, 1.3828571428571428), (0.9657461782609362, 10, '41570100', 43044540, 0.9657461782609362, 1.7989389595056655)]}
residual [((5,), 1, 7, 'inverse', {1: 1, 5: 5}), ((5,), 1, 8, 'inverse', {1: 1, 5: 5}), ((5,), 1, 9, 'inverse', {1: 1, 5: 5}), ((5,), 2, 7, 'duplicate', {}), ((5,), 2, 9, 'inverse', {1: 5, 2: 1, 5: 7}), ((5,), 3, 7, 'inverse', {1: 5, 3: 1, 5: 4}), ((5,), 3, 8, 'duplicate', {}), ((5,), 4, 9, 'duplicate', {}), ((2, 4), 1, 7, 'inverse', {1: 1, 2: 2, 4: 4}), ((2, 4), 2, 7, 'compensation', {1: 4, 2: 1, 4: 2}), ((2, 4), 3, 7, 'duplicate', {}), ((2, 4), 3, 10, 'inverse', {1: 7, 2: 4, 3: 1, 4: 8}), ((3, 3), 2, 7, 'inverse', {1: 4, 2: 1, 3: 5}), ((2, 2, 3), 2, 7, 'inverse', {2: 1, 3: 5})]
[
  {
    "a": 1,
    "ext": [
      5
    ],
    "profiles": 1,
    "min": [
      5.784280654410525,
      10,
      "248981700",
      43044540,
      5.784280654410525,
      null
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      5
    ],
    "profiles": 0,
    "min": null,
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      5
    ],
    "profiles": 1,
    "min": [
      2.278656015373843,
      10,
      "98083700",
      43044540,
      2.278656015373843,
      5.634494874378957
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      5
    ],
    "profiles": 0,
    "min": null,
    "bad": []
  },
  {
    "a": 5,
    "ext": [
      5
    ],
    "profiles": 0,
    "min": null,
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      4
    ],
    "profiles": 3,
    "min": [
      2.777142857142857,
      8,
      "108864",
      39200,
      2.777142857142857,
      4.959183673469388
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      4
    ],
    "profiles": 1,
    "min": [
      1.9788359788359788,
      9,
      "2120580",
      1071630,
      1.9788359788359788,
      3.6043083900226756
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      4
    ],
    "profiles": 1,
    "min": [
      1.1314285714285715,
      8,
      "44352",
      39200,
      1.1314285714285715,
      2.020408163265306
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      2,
      4
    ],
    "profiles": 1,
    "min": [
      1.1693121693121693,
      9,
      "1253070",
      1071630,
      1.1693121693121693,
      2.129818594104308
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      3,
      3
    ],
    "profiles": 4,
    "min": [
      2.2814814814814817,
      7,
      "34496/9",
      1680,
      2.2814814814814817,
      3.3185185185185184
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      3,
      3
    ],
    "profiles": 1,
    "min": [
      1.7668178382464097,
      9,
      "1893375",
      1071630,
      1.7668178382464097,
      3.203829680020156
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      3,
      3
    ],
    "profiles": 3,
    "min": [
      1.1673469387755102,
      8,
      "45760",
      39200,
      1.1673469387755102,
      1.7959183673469388
    ],
    "bad": []
  },
  {
    "a": 1,
    "ext": [
      2,
      2,
      3
    ],
    "profiles": 4,
    "min": [
      2.005714285714286,
      8,
      "78624",
      39200,
      2.005714285714286,
      3.394285714285714
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      2,
      2,
      3
    ],
    "profiles": 1,
    "min": [
      1.3303099017384732,
      9,
      "1425600",
      1071630,
      1.3303099017384732,
      2.4499874023683548
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      2,
      3
    ],
    "profiles": 3,
    "min": [
      0.8171428571428572,
      8,
      "32032",
      39200,
      0.8171428571428572,
      1.3828571428571428
    ],
    "bad": [
      [
        0.8171428571428572,
        8,
        "32032",
        39200,
        0.8171428571428572,
        1.3828571428571428
      ],
      [
        0.9657461782609362,
        10,
        "41570100",
        43044540,
        0.9657461782609362,
        1.7989389595056655
      ]
    ]
  }
]

```

### `math-radio-four-slack-small-tiny/marked3.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D in (8,10):
 d=D-4;B=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 H={'R':3,'U':3,'E':2,'B':B,'O':1};j=2*pow(3,-1,D)%D;delta={k:(-j*v)%D-(D-v) for k,v in H.items()};assert delta['R']==delta['U']==1 and delta['B']==-1 and delta['E']<0 and delta['O']<0
 def c(i,k):
  if k is None:return F(D,math.gcd(D,H[i]))
  if i in ('O','B'):return F(D+(-H[k]*pow(H[i],-1,D))%D)
  if i!='R':return F(2*D-H[k],H[i])
  if k=='U':return F(D-2)
  f=F(2*D-H[k],3);g=F(D-delta[k]);m=F(D-6,3)
  return (2*f+m*g)/(2+m)
 vals=tuple(H);cnt=(1,1,2,1,D-7)
 @functools.lru_cache(None)
 def dp(rem,last,n):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n)*(c(last,v) if last is not None else 1)
   if last is not None and n==1:z=min(z,c(last,None)*dp(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=dp(cnt,None,0);assert z>ref,(D,z,ref);out.append({'D':D,'delta':delta,'costR':{k:str(c('R',k)) for k in vals if k!='R'},'path':str(z),'ref':ref,'ratio':float(z/ref)})
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-small-tiny/marked3_log.json`

```json
[
  {
    "D": 8,
    "delta": {
      "R": 1,
      "U": 1,
      "E": -2,
      "B": -1,
      "O": -5
    },
    "costR": {
      "U": "6",
      "E": "6",
      "B": "5",
      "O": "7"
    },
    "path": "41184",
    "ref": 39200,
    "ratio": 1.0506122448979591
  },
  {
    "D": 10,
    "delta": {
      "R": 1,
      "U": 1,
      "E": -6,
      "B": -1,
      "O": -3
    },
    "costR": {
      "U": "8",
      "E": "10",
      "B": "7",
      "O": "9"
    },
    "path": "58687200",
    "ref": 43044540,
    "ratio": 1.363406369309557
  }
]

```

### `math-radio-four-slack-small-tiny/residual10.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D,a,ext in ((10,3,(2,4)),):
 B=D-a;d=D-4;sp=(a,B,*ext);h=sp+(1,)*(D-2-len(sp));vals=tuple(sorted(set(h)));cnt=tuple(h.count(v) for v in vals)
 ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 r=(max(ext)*pow(B,-1,D))%D;l=(max(ext)+r-1)//r;j=(1-l*pow(B,-1,D))%D;delta={k:(-j*k)%D-(D-k) for k in vals};assert delta[B]==l and delta[a]==-l and all(delta[k]<0 and (-delta[k])*a>=l*k for k in ext)
 # O strong offsets any positive class (actual inequality check for B child).
 assert -delta[1]*(D-B)>=l
 G={k:(-k*pow(a,-1,D))%D for k in vals if k!=a};assert all(v<=D-k and v*(D-a)>=k for k,v in G.items())
 def sl(i,k):return F(-delta[k],l) if i==B else F((-k*pow(i,-1,D))%D) if i in (1,a) else F(D-k,i)
 def c(i,k):return F(D,math.gcd(D,i)) if k is None else sl(i,k)+F(D,l if i==B else 1 if i in (1,a) else i)
 cycprod=[]
 for n in range(1,len(sp)+1):
  for q in set(itertools.permutations(sp,n)):
   for bits in itertools.product((0,1),repeat=n):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,1) if b else (k,)))
    if len(seq)<2 or seq.count(1)>h.count(1):continue
    z=math.prod(sl(i,k) for i,k in zip(seq,seq[1:]+seq[:1]));cycprod.append((z,seq))
 # only single-special all O if odd compression with >1 ordinary represented by inserting O-O, factor D-1.
 bad=[(str(z),q) for z,q in cycprod if z<1]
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
 z=dp(cnt,None,0,2);pure=[];weak=(B,*ext)
 for n in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,n)):
   assert math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]))>=1
   rem=list(cnt)
   for k in q:rem[vals.index(k)]-=1
   v=(math.prod(c(i,k) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(n-1))*dp(tuple(rem),None,0,1);pure.append(v)
 out.append({'D':D,'a':a,'ext':ext,'delta':delta,'min_slope':str(min(cycprod)[0]),'cycle_miss':bad,'compressed_cycles':len(cycprod),'path':str(z),'pure':str(min(pure)),'ref':ref,'ratios':[float(z/ref),float(min(pure)/ref)]});print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-small-tiny/residual10_log.txt`

```text
{'D': 10, 'a': 3, 'ext': (2, 4), 'delta': {1: -4, 2: -8, 3: -2, 4: -6, 7: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 628, 'path': '69357600', 'pure': '128118900', 'ref': 43044540, 'ratios': [1.6112984364567493, 2.9764262784548285]}
[
  {
    "D": 10,
    "a": 3,
    "ext": [
      2,
      4
    ],
    "delta": {
      "1": -4,
      "2": -8,
      "3": -2,
      "4": -6,
      "7": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 628,
    "path": "69357600",
    "pure": "128118900",
    "ref": 43044540,
    "ratios": [
      1.6112984364567493,
      2.9764262784548285
    ]
  }
]

```

### `math-radio-four-slack-small-tiny/unmatched_more.py`

```python
import math,itertools,json
from fractions import Fraction as F
out=[]
for role,weak,H in [('ACEOO','ACE',{'A':5,'C':5,'E':2,'O':1}),('BFFEO','BFFE',{'B':5,'F':3,'E':2,'O':1})]:
 D=7;marked='C' if 'C' in role else 'B';ref=1680
 def sl(i,k):
  if i==marked:return F(({'A':5,'E':2,'O':1} if marked=='C' else {'F':3,'E':2,'O':1})[k],2)
  return F(D-H[k],H[i])
 def c(i,k):
  if k=='0':return F(D)
  if marked=='C' and i=='A' and k=='C':return F(5)
  return sl(i,k)+F(D,2 if i==marked else H[i])
 cyc=[]
 for n in (2,4):
  for q in set(itertools.permutations(role,n)):
   z=math.prod(sl(i,k) for i,k in zip(q,q[1:]+q[:1]));assert z>=1;cyc.append((z,q))
 z=min((math.prod(c(i,'0' if k==len(q)-1 or k+1==cut else q[k+1]) for k,i in enumerate(q)),q,cut) for q in set(itertools.permutations(role)) for cut in range(1,6))
 P=[]
 for n in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,n)):
   rem=list(role)
   for i in q:rem.remove(i)
   # Pure weak cycle ignores strengthened A->C (necessary generic strict bound sufficient).
   C=F(21) if q==('F','F') else math.prod(sl(i,k)+F(D,2 if i==marked else H[i]) for i,k in zip(q,q[1:]+q[:1]))+(-1)**(n-1)
   P.append((C*min(math.prod(c(i,k) for i,k in zip(t,(*t[1:],'0'))) for t in set(itertools.permutations(rem))),q))
 assert z[0]>ref and min(P)[0]>ref
 out.append({'role':role,'cycles':len(cyc),'min_slope':str(min(cyc)[0]),'path':str(z[0]),'witness':z[1:],'pure':str(min(P)[0]),'pure_witness':min(P)[1],'ref':ref})
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-small-tiny/unmatched_more_log.json`

```json
[
  {
    "role": "ACEOO",
    "cycles": 73,
    "min_slope": "1",
    "path": "10584/5",
    "witness": [
      [
        "A",
        "E",
        "C",
        "O",
        "O"
      ],
      4
    ],
    "pure": "12348/5",
    "pure_witness": [
      "A",
      "E"
    ],
    "ref": 1680
  },
  {
    "role": "BFFEO",
    "cycles": 73,
    "min_slope": "1",
    "path": "1694",
    "witness": [
      [
        "E",
        "F",
        "F",
        "B",
        "O"
      ],
      5
    ],
    "pure": "1764",
    "pure_witness": [
      "E",
      "F"
    ],
    "ref": 1680
  }
]

```

### `math-radio-four-slack-small-tiny/inventory.py`

```python
import json,ast,math,collections
p='math-radio-four-slack-small-tiny/';z=json.load(open(p+'hall_results.json'));A={(r['D'],tuple(r['sp'])) for r in z};log=open(p+'path_log.txt').read();res=ast.literal_eval(next(l[len('residual '):] for l in log.splitlines() if l.startswith('residual ')));R={(tuple(ext),a,D) for ext,a,D,*_ in res};G={(r['D'],tuple(sorted(r['sp']))) for r in json.load(open(p+'graph_gate_results.json'))};Old={(7,(3,4,5)),(7,(5,6)),(7,(2,4,6)),(9,(5,8))};X={(10,(2,3,4,7))};M={(8,(2,2,3,3,5)),(10,(2,2,3,3,7))};P=set()
for ext in ((5,),(2,4),(3,3),(2,2,3)):
 for a in range(1,max(ext)+1):
  for D in range(max(7,2*a+1),11):
   if math.gcd(a,D)!=1:continue
   h=tuple(sorted(x for x in (a,D-a,*ext) if x>1))
   if len(h)>D-2 or max(h)>=D or (ext,a,D) in R or (D,h) in M:continue
   P.add((D,h))
assert A==P|G|Old|X|M;assert sum(map(len,(P,G,Old,X,M)))==len(A)
assert not [r for r in z if r['miss'] and (r['D'],tuple(r['sp'])) not in G|Old]
a=json.load(open(p+'graph_gate_results.json'));b=json.load(open(p+'graph_replay_gate_results.json'));assert a==b and not any(r['found'] for r in a);S=collections.Counter()
for r in a:S.update(r['stats'])
print(json.dumps({'total':len(A),'direct_path':len(P),'matched_graph':len(G),'prior_parametric':len(Old),'marked_duplicate3':len(M),'positive_class_D10':len(X),'graph_stats':dict(S),'profiles':{k:sorted(v) for k,v in [('direct_path',P),('matched_graph',G),('prior',Old),('marked',M),('D10',X)]}},indent=2))

```

### `math-radio-four-slack-small-tiny/inventory_log.json`

```json
{
  "total": 38,
  "direct_path": 22,
  "matched_graph": 9,
  "prior_parametric": 4,
  "marked_duplicate3": 2,
  "positive_class_D10": 1,
  "graph_stats": {
    "canonical_cyclic_shapes": 24371,
    "below_shape_bounds": 1292,
    "continuous_gate_rejected": 291,
    "shape_rows_processed": 1001
  },
  "profiles": {
    "direct_path": [
      [
        7,
        [
          2,
          2,
          3,
          3,
          4
        ]
      ],
      [
        7,
        [
          2,
          2,
          3,
          6
        ]
      ],
      [
        7,
        [
          3,
          3,
          3,
          4
        ]
      ],
      [
        7,
        [
          3,
          3,
          6
        ]
      ],
      [
        8,
        [
          2,
          2,
          3,
          7
        ]
      ],
      [
        8,
        [
          2,
          3,
          4,
          5
        ]
      ],
      [
        8,
        [
          2,
          4,
          7
        ]
      ],
      [
        8,
        [
          3,
          3,
          3,
          5
        ]
      ],
      [
        8,
        [
          3,
          3,
          7
        ]
      ],
      [
        9,
        [
          2,
          2,
          2,
          3,
          7
        ]
      ],
      [
        9,
        [
          2,
          2,
          3,
          8
        ]
      ],
      [
        9,
        [
          2,
          2,
          4,
          7
        ]
      ],
      [
        9,
        [
          2,
          3,
          3,
          7
        ]
      ],
      [
        9,
        [
          2,
          4,
          4,
          5
        ]
      ],
      [
        9,
        [
          2,
          4,
          8
        ]
      ],
      [
        9,
        [
          3,
          3,
          8
        ]
      ],
      [
        10,
        [
          2,
          2,
          3,
          9
        ]
      ],
      [
        10,
        [
          2,
          4,
          9
        ]
      ],
      [
        10,
        [
          3,
          3,
          3,
          7
        ]
      ],
      [
        10,
        [
          3,
          3,
          9
        ]
      ],
      [
        10,
        [
          3,
          5,
          7
        ]
      ],
      [
        10,
        [
          5,
          9
        ]
      ]
    ],
    "matched_graph": [
      [
        7,
        [
          2,
          2,
          2,
          3,
          5
        ]
      ],
      [
        7,
        [
          2,
          2,
          4,
          5
        ]
      ],
      [
        7,
        [
          2,
          3,
          3,
          5
        ]
      ],
      [
        7,
        [
          2,
          3,
          4,
          4
        ]
      ],
      [
        7,
        [
          2,
          5,
          5
        ]
      ],
      [
        8,
        [
          3,
          5,
          5
        ]
      ],
      [
        8,
        [
          5,
          7
        ]
      ],
      [
        9,
        [
          2,
          5,
          7
        ]
      ],
      [
        9,
        [
          4,
          5,
          5
        ]
      ]
    ],
    "prior": [
      [
        7,
        [
          2,
          4,
          6
        ]
      ],
      [
        7,
        [
          3,
          4,
          5
        ]
      ],
      [
        7,
        [
          5,
          6
        ]
      ],
      [
        9,
        [
          5,
          8
        ]
      ]
    ],
    "marked": [
      [
        8,
        [
          2,
          2,
          3,
          3,
          5
        ]
      ],
      [
        10,
        [
          2,
          2,
          3,
          3,
          7
        ]
      ]
    ],
    "D10": [
      [
        10,
        [
          2,
          3,
          4,
          7
        ]
      ]
    ]
  }
}

```

