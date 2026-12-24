# Group 13 Mathematical Research Collection — Volume I Supplement XVIII

**December 24, 2026 · Group 13 collective research credit · Five additional working papers.**

Exact scoped finite-field and sparse functional-graph proofs; no unrestricted conjecture claim or external peer review.

## Source manifest

1. [r8-positive37-one-zero-thirtyone-midpoint-two-low-three-high-nonsingular.md](https://github.com/Group13AI/.github/blob/c60f93c96b0e5d898783a9a9c301e857cda5f4c5/papers/r8-positive37-one-zero-thirtyone-midpoint-two-low-three-high-nonsingular.md) · Git blob `e85768b0dfa1edc2f35e31c0479191e66528be2c`
2. [unmatched-D7-obstruction.md](https://github.com/Group13AI/.github/blob/88e34eb3849d574170b4ac0c0c669732427178bb/papers/unmatched-D7-obstruction.md) · Git blob `da198de7f861f7085d85047b5ad42556d020bb0a`
3. [tiny-parametric-functional-obstruction.md](https://github.com/Group13AI/.github/blob/094e85afd3898b82a61942cc761c34a516e9a270/papers/tiny-parametric-functional-obstruction.md) · Git blob `bbc3380fe0bd52fb7bb7540a7d0572b9112076fc`
4. [small-four-two-functional-obstruction.md](https://github.com/Group13AI/.github/blob/8cae4c7f699530de1e2df46f8f98732b3934b655/papers/small-four-two-functional-obstruction.md) · Git blob `4a90a269fb49c0882c288280181702495ce9fc72`
5. [near-extra5-functional-obstruction.md](https://github.com/Group13AI/.github/blob/2be86516fbcab0f623eb251f0539c11f338a5e49/papers/near-extra5-functional-obstruction.md) · Git blob `aa57f4f4bf98580d0f26eae5bd31e1682ee53c8c`

---

## Source r8-positive37-one-zero-thirtyone-midpoint-two-low-three-high-nonsingular.md

# Two-low three-high nonsingular branch excluded at thirty-one midpoint valuations

Group 13 collective research credit · Working paper · December 24, 2026. Exact finite-field certificate with independent source replay. This is **not** an unrestricted positive rank-37 exclusion. The proof assumes the prior nonsingular feature covariance identity and the established five-reference geometry at exactly31 midpoint valuations.

## 1. Exact finite classes

The two low scaled reference vectors have Gram [[0,θ],[θ,0]], θ²=6; the three high reference Gram has diagonal1 and off-diagonal 3±θ. The high Gram has exactly two permutation/Frobenius classes, uniform and nonuniform. The five references span a nondegenerate subspace. As in the previously published thirty-one midpoint valuation reduction and one-low four-high nonsingular proof, the 36 nonzero orthogonal features give ordinary ambient residue rank7 and the exact inverse feature covariance. A midpoint belongs to one of two low-sign rows ε=±1, with low normalized pairings θx,θεx, and one of eight high-sign columns. Put u=x²≠0 and b=(5+u²)^−1≠0. The low projection squared norm is R u, R=2θε. A high projection is common to its column, and the remaining normal is two-dimensional. All calculations occur over F49 or its algebraic closure.

Let B,M1,D denote cell sums ∑b, ∑bx, ∑bx². The covariance evaluates all degree≤3 Walsh coefficients of M1 as zero, hence M1=0 on each cell. D and each component of ∑bxN (N is the normal projection) are constrained in the high signs through degree2. Thus D=d+tχ for explicit d in F49^8 and full sign character χ; the normal sum is χW for one W per low row. Complete high-column Walsh inversion across low rows gives prescribed nonzero column mass B=(27,24,24,19,24,19,19,24) for uniform Gram (encoding F49 as in verifier). The inverse covariance checks are constructed from the reference features and evaluated exactly, rather than assuming the relations from counts. All nonsingular cells contain at least two nodes, since a singleton would have bx≠0.

## 2. Absent cells and known mass tripletons

If a low row has an absent cell then χW=0 and t is one of eight critical values −d_j/χ_j. For a doubleton with x,y nonzero and b_xx+b_yy=0, its weighted normal condition implies N_x=N_y. Equality of normal squared norms then forces u=x²=y² because R≠0, so y=−x. Hence D=2u/(5+u²)≠0, and c=1−2Ru is its pair inner product. The pair kernel yields the two F49 polynomial constraints used by the verifier: D u²+5u+5D=0 and 3+2Ru+(R²+2)u²=0. Their gcd has no positive degree at the uniform critical occupied sites (and the nonuniform critical rows yield minimum16 nodes); D=0 cannot have a doubleton either. Therefore any occupied cell in an absent row contributes at least3 nodes. A full row contributes at least16, immediately excluding the nonuniform Gram since either row is at least16.

For the uniform Gram, nonzero high column mass forces the union of low-row supports to contain all8 columns. Both absent rows give16 feasible occupancy pairs at baseline≤31. Each exclusive occupied cell with D≠0 has fully determined B from the column and cannot be a tripleton by the following exact test.

For a tripleton x_i, put T=M3, K=T², E=M4=3−5B, and p,q,r elementary symmetric scales. From the recurrence and b_i(5+x_i^4)=1:
M3=pD+rB, M4=pT−qD, M5=p, M6=p²−2q−5D. Thus p(E−1)−qT+rD=0 and q(E−2)−rT=5D. If T=0 then q=−E/D, and q(E−2)=5D would force H(0)=0. The verifier checks that the quadratic constant A(0)H(0) is nonzero, thus T=0 cannot occur in any tested triple. For K≠0, solve for U=p/T and eliminate it via the two linear equations U A+F=0 and U(GK)+H=0, where A=E−1−K/D−D²/B, F=E/D+D/B, G=(2−E)/D−D/B, H=−E(2−E)/D+5D+K/B. The quadratic in K is solved in F2401; each nonzero root yields a cubic for x_i/T. Every root including multiplicities is enumerated in finite extensions, and all ordinary pair roots c satisfying c²+c+u_i u_j+3=0 are checked. Since ∑b_i x_i N_i=0, multiplication by the full ordinary Gram gives C(b_i x_i)=R D·(x_i). No pair choice survives for the eight critical parameter triples; all q roots and degeneracies must be accounted (the verifier asserts nonzero constant term or fails closed). Counting each exclusive nonzero-D tripleton exclusion as one extra node raises the 16 occupancy patterns to minimum34 (14 patterns lower36, two lower34), impossible.

## 3. Full/absent uniform row

Only a full row paired with an absent row remains. A full-row doubleton satisfies M1=0: with U=x²+y², q=xy, p=x+y, one has p(5+q(U−q))=0, so U=−2q or U=q−5/q. Set Z=U²−2q², den=4+5Z+q⁴; then B=(3+Z)/den and D=U(5+q²)/den. D=0 cannot hold for any actual doubleton: subtract y times M1=0 from D=0 to get b_x x(x−y)=0, so x=y, which makes M1=2b_xx≠0. For a known exclusive mass, both alternatives yield univariate equations in q. The normal moment is M=b_x x(N_x−N_y), while D=b_x x(x−y). Expanding the squared ordinary vector difference yields M²/D²=2(1−c)/(U−2q)−R. Therefore the pair roots determine M², which is common within a low row up to the square of high parity (equal to1). Using D affine in the row determines t from an anchor with known B. The root verifier checks every other class by gcd of the D and pair equations with invalid denominators/zero roots removed, and also imposes the mass equation for all exclusive cells. It derives full-row lower bounds17 or21 for 15-node absent rows (budget16), ruling those out. Only the two 12-node absent rows (budget19) survive; both share mask105 and one anchor parameter family. Whole-row lower17 and fixed overlap tests force class0 not a doubleton; overlap cells3,5,6 can be doubletons only with mass22. The full-row baseline16 and absent-row baseline12 leave at most3 extras. Class0 requires one extra because it is not a doubleton. Avoiding a simultaneous full-row doubleton and absent-row tripleton in each of cells3,5,6 requires at least one additional extra in each distinct class (full cardinality≥3 or absent cardinality≥4). That would require at least4 extras, impossible. Hence some such cell is full-row doubleton mass22 and absent-row tripleton known mass19−22=46. The same cubic/ordinary Gram tripleton test at (46,10,6) and (46,46,1) rules out every pair assignment. Hence the nonsingular (2,3) branch is excluded within the specified nonsingular local branch. Singular residues and other low/high allocations are not addressed by this manuscript.

## Fully standalone exact verifier

The verifier contains all eleven source files, verifies their hashes, and asserts the final finite counts. Standalone SHA256 `b772cf6f60c0f4858d3181a5aa2e2a5b3cc95db2b56986a3599c8a13db84f304`. Root replay output SHA256 `1e29bfa3d1054523d915c07064dea94d5f6594716a1fdad6bda6871a87e2a67d`.

```python
# Standalone exact finite-field source replay, m31 (2,3) nonsingular.
# This is a scoped evidence replay, not an unrestricted rank proof.
import subprocess, tempfile, pathlib, sys, hashlib
SOURCES = {'explore_m31_l2h3_nonsingular.py': "exec(open('explore_m31_l1h4_mass_odd.py').read().split('for G,ref in refs():')[0])\n# overwrite refs for mixed full rank5.\ndef refs23():\n A=[[0,1],[1,0]];hp=list(combinations(range(3),2));seen=set()\n for bits in product((10,45),repeat=3):\n  C=[[1 if i==j else 0 for j in range(3)]for i in range(3)]\n  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v\n  sig=min(tuple(C[p[i]][p[j]]if f==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(3))for f in(0,1))\n  if sig in seen:continue\n  seen.add(sig);G=[[0]*7 for _ in range(7)]\n  G[0][1]=G[1][0]=7;G[5][6]=G[6][5]=1\n  for i in range(3):\n   for j in range(3):G[i+2][j+2]=C[i][j]\n  ref=[]\n  for i in range(5):\n   x=[0]*7;x[i]=1;ref.append((x,0 if i<2 else 1,1 if i<2 else 0,1 if i<2 else 3))\n  yield G,ref\ndef Drow(G,ref,eps):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi;zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def prodlin(a,b):return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def high(S):\n  if not S:return tr+[0]*8\n  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]+2]]+[0]\n  i,j=S;a,b=G[i+2],G[j+2]\n  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(prodlin(a,b),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(a,b)]+[0]\n def cv(a,b):\n  v=dot(a,[dot(row,b)for row in Mi])\n  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]\n  return v\n # linear omega*indicator\n L=[MUL[INV[MUL[2][7]]][ADD[a][MUL[eps][b]]]for a,b in zip(G[0],G[1])]\n def odd(S):\n  if not S:return [0]*28+L+[0]\n  j=S[0];return [MUL[INV[7]][v]for v in prodlin(L,G[j+2])]+[NEG[MUL[MUL[3][INV[7]]][v]]for v in L]+[0]\n # D=u*indicator: low pairing0/theta * omega I_s\n U=[MUL[INV[7]][x]for x in G[0]];Dfun=prodlin(L,U)+[0]*8\n # low-normal quadratic; homogeneous high parity if absent\n Nf=[prodlin(L,G[w])+[0]*8 for w in (5,6)]\n dm={}\n for d in range(4):\n  for J in combinations(range(3),d):\n   assert cv(odd(J[:1]),high(J[1:]))==0\n   if d<=2:\n    dm[J]=cv(Dfun,high(J))\n    for f in Nf:assert cv(f,high(J))==0\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n ss=list(product((1,6),repeat=3));d=[MUL[INV[8%7]][dot(list(dm.values()),[ch(s,J)for J in dm])]for s in ss];k=[ch(s,range(3))for s in ss]\n return d,k\ndef trim(a):\n a=list(a)\n while a and not a[-1]:a.pop()\n return a\ndef pd(a,b):\n a=trim(a);v=INV[b[-1]]\n while len(a)>=len(b):\n  k=len(a)-len(b);t=MUL[a[-1]][v]\n  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]\n  a=trim(a)\n return a\ndef gcd(a,b):\n while b:a,b=b,pd(a,b)\n return len(a)-1\nstats=Counter();bounds=Counter()\nfor G,ref in refs23():\n rows=[]\n for eps in (1,6):\n  d,k=Drow(G,ref,eps);R=MUL[7][MUL[2][eps]];crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k));bd=16\n  for t in crit:\n   D=[ADD[a][MUL[b][t]]for a,b in zip(d,k)];nz=sum(v!=0 for v in D)\n   fail=sum(gcd([MUL[5][v],5,v],[3,MUL[2][R],ADD[MUL[R][R]][2]])<=0 for v in D if v)\n   lower=2*nz+fail;stats[nz,fail,lower]+=1;bd=min(bd,lower)\n  rows.append(bd)\n bounds[sum(rows)]+=1;print('rows',rows)\nprint('stats',stats,'bounds',bounds)\n", 'explore_m31_l2h3_uniform_support.py': "exec(open('explore_m31_l2h3_nonsingular.py').read().split('stats=Counter();bounds=Counter()')[0])\ndef mass(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def pair(a,b):return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def f(S):\n  if not S:return tr+[0]*8\n  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][v]]]for v in tr]+[MUL[INV[7]][v]for v in G[S[0]+2]]+[0]\n  i,j=S;a,b=G[i+2],G[j+2]\n  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(a,b),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[x][y]]]]for x,y in zip(a,b)]+[0]\n wm={}\n for k in range(4):\n  for J in combinations(range(3),k):\n   a=f(J[:2]);b=f(J[2:]);v=dot(a,[dot(row,b)for row in Mi])\n   for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]\n   wm[J]=v\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n return [dot(list(wm.values()),[ch(s,J)for J in wm])for s in product((1,6),repeat=3)] # 1/8=1 mod7\nG,ref=next(refs23());B=mass(G,ref);print('mass B high',B)\nrows=[]\nfor eps in(1,6):\n d,k=Drow(G,ref,eps);cases=[(255,16,None)]\n for t in sorted(set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k))):\n  D=[ADD[x][MUL[y][t]]for x,y in zip(d,k)];mask=sum(1<<j for j,x in enumerate(D)if x)\n  for S0 in range(255):\n   if S0&mask==mask and 3*S0.bit_count()<=31:cases.append((S0,3*S0.bit_count(),t))\n rows.append(cases)\npatterns=Counter();examples={}\nfor a,b in product(*rows):\n ma,na,ta=a;mb,nb,tb=b\n if na+nb>31:continue\n if any(v and not (ma|mb)>>j&1 for j,v in enumerate(B)):continue\n key=(ta is None,tb is None,na,nb,ta,tb);patterns[key]+=1;examples.setdefault(key,(ma,mb))\nprint('feasible relaxed patterns',patterns,'examples',examples)\n", 'explore_m31_l2h3_tripleton_test.py': "exec(open('explore_m31_l2h3_tripleton_params.py').read().rsplit('G,ref=next(refs23())',1)[0])\nfrom functools import lru_cache\nsrc=open('explore_m30_low6_singular.py').read()\nexec(src[src.index('from collections import defaultdict'):src.index('# f3 irreducible over E4')])\nF12=L12\ndef emb2(x):return ((x,E2.zero),E4.zero,E4.zero)\nsq2={}\nfor a,b in product(range(49),repeat=2):\n x=(a,b);y=E2.m(x,x)\n if y[1]==0:sq2.setdefault(y[0],x)\nassert len(sq2)==49\ndef quad2(a,b,c):\n disc=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]\n r=sq2[disc];v=E2.embed(INV[MUL[2][a]])\n return set(E2.m(E2.a(E2.embed(NEG[b]),z),v)for z in (r,E2.n(r)))\ndef cubic_roots(f):\n der=[F12.m(F12.embed(j),f[j])for j in range(1,len(f))]\n h=gcd0(f,der,F12);out=[]\n if len(h)>1:\n  if len(h)==2:r=F12.m(F12.n(h[0]),F12.i(h[1]))\n  else:r=F12.m(F12.n(f[2]),F12.embed(INV[3]))\n  while len(f)>1 and pe0(f,r,F12)==F12.zero:\n   out.append(r);f,rr=div0(f,[F12.n(r),F12.one],F12);assert not rr\n if len(f)>1:out+=split(f,F12)\n assert len(out)==3\n return out\nD12=next(x for _ in iter(int,1)if F12.p((x:=F12.rand()),(F12.size-1)//2)==F12.n(F12.one))\nF24=Ext(F12,[F12.n(D12),F12.zero,F12.one])\ndef emb12(x):return(x,F12.zero)\n@lru_cache(None)\ndef sqrt24(x):\n if x==F24.zero:return x\n r=split([F24.n(x),F24.zero,F24.one],F24)[0]\n assert F24.m(r,r)==x;return r\ndef roots_c(U):\n disc=F24.a(F24.embed(3),F24.n(F24.m(F24.embed(4),U)));r=sqrt24(disc)\n rr=set(F24.m(F24.a(F24.embed(6),z),F24.embed(INV[2]))for z in(r,F24.n(r)))\n assert all(F24.a(F24.a(F24.m(c,c),c),F24.a(U,F24.embed(3)))==F24.zero for c in rr)\n return rr\ndef solve(B,D,eps):\n E=ADD[3][NEG[MUL[5][B]]]\n A0=ADD[ADD[E][6]][NEG[MUL[MUL[D][D]][INV[B]]]];A2=NEG[INV[D]]\n Uc=ADD[MUL[E][INV[D]]][MUL[D][INV[B]]]\n Cc=ADD[MUL[ADD[2][NEG[E]]][INV[D]]][NEG[MUL[D][INV[B]]]]\n V0=ADD[NEG[MUL[MUL[E][ADD[2][NEG[E]]]][INV[D]]]][MUL[5][D]];V2=INV[B]\n F=pa(pm([A0,A2],[V0,V2]),[0,NEG[MUL[Cc][Uc]]])\n assert len(F)==3 and F[0]!=0\n scales=0;pairsets=0;surv=0\n for z in quad2(F[2],F[1],F[0]):\n  A=E2.a(E2.embed(A0),E2.m(E2.embed(A2),z));V=E2.a(E2.embed(V0),E2.m(E2.embed(V2),z))\n  if A!=E2.zero:pk=E2.m(E2.embed(NEG[Uc]),E2.i(A))\n  elif Cc:\n   assert Uc==0\n   pk=E2.m(E2.n(V),E2.i(E2.m(E2.embed(Cc),z)))\n  else:\n   if Uc or V!=E2.zero:continue\n   return 'degenerate'\n  assert E2.a(E2.m(A,pk),E2.embed(Uc))==E2.zero\n  assert E2.a(E2.m(E2.m(E2.embed(Cc),z),pk),V)==E2.zero\n  q=E2.m(E2.a(E2.m(pk,z),E2.embed(NEG[E])),E2.embed(INV[D]));rk=E2.m(E2.a(E2.one,E2.n(E2.m(pk,E2.embed(D)))),E2.embed(INV[B]))\n  iz=E2.i(z)\n  f=[emb2(E2.n(E2.m(rk,iz))),emb2(E2.m(q,iz)),emb2(E2.n(pk)),F12.one]\n  yy=cubic_roots(f);assert all(pe0(f,y,F12)==F12.zero for y in yy)\n  if any(y==F12.zero for y in yy):continue\n  z12=emb2(z);us=[F12.m(z12,F12.m(y,y))for y in yy];bs=[]\n  for v in us:\n   d=F12.a(F12.embed(5),F12.m(v,v))\n   if d==F12.zero:break\n   bs.append(F12.i(d))\n  if len(bs)!=3:continue\n  def sumf(v):\n   a=F12.zero\n   for x in v:a=F12.a(a,x)\n   return a\n  assert sumf(bs)==F12.embed(B) and sumf(F12.m(b,u)for b,u in zip(bs,us))==F12.embed(D)\n  assert sumf(F12.m(b,y)for b,y in zip(bs,yy))==F12.zero\n  scales+=1\n  uv=[emb12(F12.m(us[i],us[j]))for i,j in ((0,1),(0,2),(1,2))]\n  for cs in product(*(roots_c(x)for x in uv)):\n   pp=list(zip(((0,1),(0,2),(1,2)),cs));C=[[F24.one if i==j else F24.zero for j in range(3)]for i in range(3)]\n   for (i,j),v in pp:C[i][j]=C[j][i]=v\n   ww=[emb12(F12.m(b,y))for b,y in zip(bs,yy)];R=MUL[7][MUL[2][eps]]\n   ok=True\n   for j in range(3):\n    a=F24.zero\n    for i in range(3):a=F24.a(a,F24.m(C[j][i],ww[i]))\n    if a!=F24.m(F24.embed(MUL[R][D]),emb12(yy[j])):ok=False;break\n   pairsets+=1\n   if ok:surv+=1\n return scales,pairsets,surv\nG,ref=next(refs23());B=mass(G,ref);params=set()\nfor eps in(1,6):\n d,k=Drow(G,ref,eps)\n for t in set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k)):\n  D=[ADD[x][MUL[y][t]]for x,y in zip(d,k)]\n  if sum(v!=0 for v in D)>5:continue\n  for j,v in enumerate(D):\n   if v:params.add((B[j],v,eps))\nfor p in sorted(params):print(p,solve(*p),flush=True)\n", 'explore_m31_l2h3_fullrow_doubleton_mass.py': "exec(open('explore_m31_l2h3_tripleton_params.py').read().rsplit('G,ref=next(refs23())',1)[0])\nfrom functools import lru_cache\nsrc=open('explore_m30_low6_singular.py').read();exec(src[src.index('from collections import defaultdict'):src.index('L12=Ext(')])\nFF=E4;E=FF.embed\nsq2={}\nfor a,b in product(range(49),repeat=2):\n x=(a,b);y=E2.m(x,x)\n if y[1]==0:sq2.setdefault(y[0],x)\nassert len(sq2)==49\ndef emb2(x):return(x,E2.zero)\n@lru_cache(None)\ndef sqrt4(x):\n if x==FF.zero:return x\n out=split([FF.n(x),FF.zero,FF.one],FF);assert len(out)==2 and all(FF.m(a,a)==x for a in out)\n return out[0]\n@lru_cache(None)\ndef anchor_cases(B,R):\n out=set()\n for case in (0,1):\n  if case==0:\n   Q=[ADD[MUL[2][INV[B]]][NEG[5]],0,1]\n   Q[0]=NEG[Q[0]]\n  else:\n   A=[2,0,1];bq=[0,1]\n   den=pa(pm([4,0,4,0,1],pm(bq,bq)),ps(pm(A,A),5))\n   num=pa(pm([3,0,5],pm(bq,bq)),pm(A,A))\n   Q=pa(ps(den,B),ps(num,6))\n  fs=factor(Q);rr=[]\n  for f in fs:\n   assert len(f)<=3\n   rr+=split([E2.embed(x)for x in f],E2)\n  for q0 in set(rr):\n   q=emb2(q0)\n   if q==FF.zero:continue\n   U=FF.m(E(5),q)if case==0 else FF.a(q,FF.n(FF.m(E(5),FF.i(q))))\n   diff=FF.a(U,FF.n(FF.m(E(2),q)))\n   if diff==FF.zero:continue\n   if case and FF.a(U,FF.m(E(2),q))==FF.zero:continue\n   qs=FF.m(q,q);r=FF.a(FF.m(U,U),FF.n(FF.m(E(2),qs)));den=FF.a(FF.a(E(4),FF.m(E(5),r)),FF.m(qs,qs))\n   if den==FF.zero:continue\n   assert FF.m(FF.a(E(3),r),FF.i(den))==E(B)\n   D=FF.m(FF.m(U,FF.a(E(5),qs)),FF.i(den))\n   if D==FF.zero:continue\n   disc=FF.a(E(3),FF.n(FF.m(E(4),qs)));z=sqrt4(disc)\n   for c in set(FF.m(FF.a(E(6),r),E(INV[2]))for r in(z,FF.n(z))):\n    assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),qs))==FF.zero\n    M2=FF.m(FF.m(D,D),FF.a(FF.m(E(2),FF.m(FF.a(E(1),FF.n(c)),FF.i(diff))),FF.n(E(R))))\n    out.add((D,M2))\n return tuple(out)\n@lru_cache(None)\ndef double_possible(D,M,R,Bknown):\n if D==FF.zero:return False\n F=FF.a(E(R),FF.m(M,FF.i(FF.m(D,D))))\n for A0,B0 in [([0,5],[1]),([2,0,1],[0,1])]:\n  A=[E(x)for x in A0];B=[E(x)for x in B0]\n  den=pa0(pm0([E(4),FF.zero,E(4),FF.zero,FF.one],pm0(B,B,FF),FF),ps0(pm0(A,A,FF),E(5),FF),FF)\n  num=pm0(pm0(A,B,FF),[E(5),FF.zero,FF.one],FF)\n  Q=pa0(ps0(den,D,FF),ps0(num,E(6),FF),FF)\n  diff=pa0(A,ps0([FF.zero]+B,E(5),FF),FF)\n  ca=pa0(B,ps0(diff,FF.n(FF.m(E(INV[2]),F)),FF),FF)\n  T=pa0(pa0(ps0(pm0(ca,ca,FF),E(2),FF),ps0(pm0(ca,B,FF),E(2),FF),FF),pm0([E(6),FF.zero,E(2)],pm0(B,B,FF),FF),FF)\n  g=gcd0(Q,T,FF)\n  if Bknown:\n   numB=pa0(pm0([E(3),FF.zero,E(5)],pm0(B,B,FF),FF),pm0(A,A,FF),FF)\n   G=pa0(ps0(den,E(Bknown),FF),ps0(numB,E(6),FF),FF)\n   g=gcd0(g,G,FF)\n  bad=pm0([FF.zero,FF.one],pm0(B,pm0(den,diff,FF),FF),FF)\n  if not g:return True\n  while len(g)>1:\n   h=gcd0(g,bad,FF)\n   if len(h)<=1:break\n   g,r=div0(g,h,FF);assert not r\n  if len(g)>1:return True\n return False\nG,ref=next(refs23());B=mass(G,ref);rows=[]\nfor eps in(1,6):\n d,k=Drow(G,ref,eps);cc={}\n for t in set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k)):\n  D=[ADD[x][MUL[y][t]]for x,y in zip(d,k)]\n  if sum(v!=0 for v in D)<=5:cc[t]=D\n rows.append((d,k,cc))\nstats=Counter();examples={}\nfor side,eps in enumerate((1,6)):\n d,k,_=rows[side];other=rows[1-side][2];R=MUL[7][MUL[2][eps]]\n for t,D_other in other.items():\n  support=sum(1<<j for j,v in enumerate(D_other)if v)\n  for mask in range(255):\n   if mask&support!=support or 3*mask.bit_count()>15:continue\n   min_other=3*mask.bit_count();budget=31-min_other\n   absent=[j for j in range(8)if not mask>>j&1];assert len(absent)>budget-16\n   # at least one absent-partner class in full row must be a doubleton\n   lower=100\n   for j in absent:\n    for D0,M2 in anchor_cases(B[j],R):\n     t0=FF.m(FF.a(D0,FF.n(E(d[j]))),E(INV[k[j]]))\n     Dr=[FF.a(E(a),FF.m(E(b),t0))for a,b in zip(d,k)]\n     no=sum(not double_possible(v,M2,R,B[j]if j in absent else 0)for j,v in enumerate(Dr));l=16+no;lower=min(lower,l)\n   stats[min_other,budget,lower]+=1\n   if lower<=budget:examples.setdefault((min_other,budget,lower),(side,t,mask))\nprint('full row uniform bound stats',stats,'exceptions',examples,'anchor cache',anchor_cases.cache_info(),'double cache',double_possible.cache_info())\n", 'explore_m31_l2h3_fullrow_overlap_masses.py': "exec(open('explore_m31_l2h3_tripleton_params.py').read().rsplit('G,ref=next(refs23())',1)[0])\nfrom functools import lru_cache\nsrc=open('explore_m30_low6_singular.py').read();exec(src[src.index('from collections import defaultdict'):src.index('L12=Ext(')])\nFF=E4;E=FF.embed\nsq2={}\nfor a,b in product(range(49),repeat=2):\n x=(a,b);y=E2.m(x,x)\n if y[1]==0:sq2.setdefault(y[0],x)\nassert len(sq2)==49\ndef emb2(x):return(x,E2.zero)\n@lru_cache(None)\ndef sqrt4(x):\n if x==FF.zero:return x\n out=split([FF.n(x),FF.zero,FF.one],FF);assert len(out)==2 and all(FF.m(a,a)==x for a in out)\n return out[0]\n@lru_cache(None)\ndef anchor_cases(B,R):\n out=set()\n for case in (0,1):\n  if case==0:\n   Q=[ADD[MUL[2][INV[B]]][NEG[5]],0,1]\n   Q[0]=NEG[Q[0]]\n  else:\n   A=[2,0,1];bq=[0,1]\n   den=pa(pm([4,0,4,0,1],pm(bq,bq)),ps(pm(A,A),5))\n   num=pa(pm([3,0,5],pm(bq,bq)),pm(A,A))\n   Q=pa(ps(den,B),ps(num,6))\n  fs=factor(Q);rr=[]\n  for f in fs:\n   assert len(f)<=3\n   rr+=split([E2.embed(x)for x in f],E2)\n  for q0 in set(rr):\n   q=emb2(q0)\n   if q==FF.zero:continue\n   U=FF.m(E(5),q)if case==0 else FF.a(q,FF.n(FF.m(E(5),FF.i(q))))\n   diff=FF.a(U,FF.n(FF.m(E(2),q)))\n   if diff==FF.zero:continue\n   if case and FF.a(U,FF.m(E(2),q))==FF.zero:continue\n   qs=FF.m(q,q);r=FF.a(FF.m(U,U),FF.n(FF.m(E(2),qs)));den=FF.a(FF.a(E(4),FF.m(E(5),r)),FF.m(qs,qs))\n   if den==FF.zero:continue\n   assert FF.m(FF.a(E(3),r),FF.i(den))==E(B)\n   D=FF.m(FF.m(U,FF.a(E(5),qs)),FF.i(den))\n   if D==FF.zero:continue\n   disc=FF.a(E(3),FF.n(FF.m(E(4),qs)));z=sqrt4(disc)\n   for c in set(FF.m(FF.a(E(6),r),E(INV[2]))for r in(z,FF.n(z))):\n    assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),qs))==FF.zero\n    M2=FF.m(FF.m(D,D),FF.a(FF.m(E(2),FF.m(FF.a(E(1),FF.n(c)),FF.i(diff))),FF.n(E(R))))\n    out.add((D,M2))\n return tuple(out)\n@lru_cache(None)\ndef double_possible(D,M,R,Bknown):\n if D==FF.zero:return False\n F=FF.a(E(R),FF.m(M,FF.i(FF.m(D,D))))\n for A0,B0 in [([0,5],[1]),([2,0,1],[0,1])]:\n  A=[E(x)for x in A0];B=[E(x)for x in B0]\n  den=pa0(pm0([E(4),FF.zero,E(4),FF.zero,FF.one],pm0(B,B,FF),FF),ps0(pm0(A,A,FF),E(5),FF),FF)\n  num=pm0(pm0(A,B,FF),[E(5),FF.zero,FF.one],FF)\n  Q=pa0(ps0(den,D,FF),ps0(num,E(6),FF),FF)\n  diff=pa0(A,ps0([FF.zero]+B,E(5),FF),FF)\n  ca=pa0(B,ps0(diff,FF.n(FF.m(E(INV[2]),F)),FF),FF)\n  T=pa0(pa0(ps0(pm0(ca,ca,FF),E(2),FF),ps0(pm0(ca,B,FF),E(2),FF),FF),pm0([E(6),FF.zero,E(2)],pm0(B,B,FF),FF),FF)\n  g=gcd0(Q,T,FF)\n  if Bknown:\n   numB=pa0(pm0([E(3),FF.zero,E(5)],pm0(B,B,FF),FF),pm0(A,A,FF),FF)\n   G=pa0(ps0(den,E(Bknown),FF),ps0(numB,E(6),FF),FF)\n   g=gcd0(g,G,FF)\n  bad=pm0([FF.zero,FF.one],pm0(B,pm0(den,diff,FF),FF),FF)\n  if not g:return True\n  while len(g)>1:\n   h=gcd0(g,bad,FF)\n   if len(h)<=1:break\n   g,r=div0(g,h,FF);assert not r\n  if len(g)>1:return True\n return False\n@lru_cache(None)\ndef double_masses(D,M,R,Bknown):\n if D==FF.zero:return ()\n F=FF.a(E(R),FF.m(M,FF.i(FF.m(D,D))));out=set()\n for A0,B0 in [([0,5],[1]),([2,0,1],[0,1])]:\n  A=[E(x)for x in A0];B=[E(x)for x in B0]\n  den=pa0(pm0([E(4),FF.zero,E(4),FF.zero,FF.one],pm0(B,B,FF),FF),ps0(pm0(A,A,FF),E(5),FF),FF)\n  num=pm0(pm0(A,B,FF),[E(5),FF.zero,FF.one],FF)\n  Q=pa0(ps0(den,D,FF),ps0(num,E(6),FF),FF)\n  diff=pa0(A,ps0([FF.zero]+B,E(5),FF),FF)\n  ca=pa0(B,ps0(diff,FF.n(FF.m(E(INV[2]),F)),FF),FF)\n  T=pa0(pa0(ps0(pm0(ca,ca,FF),E(2),FF),ps0(pm0(ca,B,FF),E(2),FF),FF),pm0([E(6),FF.zero,E(2)],pm0(B,B,FF),FF),FF)\n  g=gcd0(Q,T,FF)\n  if Bknown:\n   numB=pa0(pm0([E(3),FF.zero,E(5)],pm0(B,B,FF),FF),pm0(A,A,FF),FF)\n   G=pa0(ps0(den,E(Bknown),FF),ps0(numB,E(6),FF),FF)\n   g=gcd0(g,G,FF)\n  bad=pm0([FF.zero,FF.one],pm0(B,pm0(den,diff,FF),FF),FF)\n  if not g:return (None,)\n  while len(g)>1:\n   h=gcd0(g,bad,FF)\n   if len(h)<=1:break\n   g,r=div0(g,h,FF);assert not r\n  if len(g)>1:\n   base=[x[0][0]for x in g];assert all(E(x)==y for x,y in zip(base,g))\n   fs=factor(base)\n   print('gcd degree',len(g)-1,'factors',[len(f)-1 for f in fs],flush=True)\n   for f in fs:\n    assert len(f)<=3\n    for q in split([E2.embed(x)for x in f],E2):\n     q=emb2(q);uf=FF.m(pe0(A,q,FF),FF.i(pe0(B,q,FF)))\n     dd=FF.m(pe0(den,q,FF),FF.i(FF.m(pe0(B,q,FF),pe0(B,q,FF))))\n     R4=FF.a(FF.m(uf,uf),FF.n(FF.m(E(2),FF.m(q,q))))\n     mass=FF.m(FF.a(E(3),R4),FF.i(dd));out.add(mass)\n return tuple(out)\nG,ref=next(refs23());B=mass(G,ref);rows=[]\nfor eps in(1,6):\n d,k=Drow(G,ref,eps);cc={}\n for t in set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k)):\n  D=[ADD[x][MUL[y][t]]for x,y in zip(d,k)]\n  if sum(v!=0 for v in D)<=5:cc[t]=D\n rows.append((d,k,cc))\n\nfor side,eps in enumerate((1,6)):\n d,k,_=rows[side];R=MUL[7][MUL[2][eps]];mask=105;absent=[j for j in range(8)if not mask>>j&1]\n seen=set()\n for j in absent:\n  for D0,M2 in anchor_cases(B[j],R):\n   t0=FF.m(FF.a(D0,FF.n(E(d[j]))),E(INV[k[j]]));Dr=[FF.a(E(a),FF.m(E(b),t0))for a,b in zip(d,k)]\n   no=sum(not double_possible(v,M2,R,B[j]if j in absent else 0)for j,v in enumerate(Dr))\n   if 16+no<=19:seen.add((t0,M2))\n for t0,M2 in seen:\n  Dr=[FF.a(E(a),FF.m(E(b),t0))for a,b in zip(d,k)]\n  for j in range(8):\n   if mask>>j&1:\n    v=double_masses(Dr[j],M2,R,0)\n    print('side',side,'class',j,'masses',v)\n", 'explore_m31_l2h3_overlap_tripleton.py': "exec(open('explore_m31_l2h3_tripleton_params.py').read().rsplit('G,ref=next(refs23())',1)[0])\nfrom functools import lru_cache\nsrc=open('explore_m30_low6_singular.py').read()\nexec(src[src.index('from collections import defaultdict'):src.index('# f3 irreducible over E4')])\nF12=L12\ndef emb2(x):return ((x,E2.zero),E4.zero,E4.zero)\nsq2={}\nfor a,b in product(range(49),repeat=2):\n x=(a,b);y=E2.m(x,x)\n if y[1]==0:sq2.setdefault(y[0],x)\nassert len(sq2)==49\ndef quad2(a,b,c):\n disc=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]\n r=sq2[disc];v=E2.embed(INV[MUL[2][a]])\n return set(E2.m(E2.a(E2.embed(NEG[b]),z),v)for z in (r,E2.n(r)))\ndef cubic_roots(f):\n der=[F12.m(F12.embed(j),f[j])for j in range(1,len(f))]\n h=gcd0(f,der,F12);out=[]\n if len(h)>1:\n  if len(h)==2:r=F12.m(F12.n(h[0]),F12.i(h[1]))\n  else:r=F12.m(F12.n(f[2]),F12.embed(INV[3]))\n  while len(f)>1 and pe0(f,r,F12)==F12.zero:\n   out.append(r);f,rr=div0(f,[F12.n(r),F12.one],F12);assert not rr\n if len(f)>1:out+=split(f,F12)\n assert len(out)==3\n return out\nD12=next(x for _ in iter(int,1)if F12.p((x:=F12.rand()),(F12.size-1)//2)==F12.n(F12.one))\nF24=Ext(F12,[F12.n(D12),F12.zero,F12.one])\ndef emb12(x):return(x,F12.zero)\n@lru_cache(None)\ndef sqrt24(x):\n if x==F24.zero:return x\n r=split([F24.n(x),F24.zero,F24.one],F24)[0]\n assert F24.m(r,r)==x;return r\ndef roots_c(U):\n disc=F24.a(F24.embed(3),F24.n(F24.m(F24.embed(4),U)));r=sqrt24(disc)\n rr=set(F24.m(F24.a(F24.embed(6),z),F24.embed(INV[2]))for z in(r,F24.n(r)))\n assert all(F24.a(F24.a(F24.m(c,c),c),F24.a(U,F24.embed(3)))==F24.zero for c in rr)\n return rr\ndef solve(B,D,eps):\n E=ADD[3][NEG[MUL[5][B]]]\n A0=ADD[ADD[E][6]][NEG[MUL[MUL[D][D]][INV[B]]]];A2=NEG[INV[D]]\n Uc=ADD[MUL[E][INV[D]]][MUL[D][INV[B]]]\n Cc=ADD[MUL[ADD[2][NEG[E]]][INV[D]]][NEG[MUL[D][INV[B]]]]\n V0=ADD[NEG[MUL[MUL[E][ADD[2][NEG[E]]]][INV[D]]]][MUL[5][D]];V2=INV[B]\n F=pa(pm([A0,A2],[V0,V2]),[0,NEG[MUL[Cc][Uc]]])\n assert len(F)==3 and F[0]!=0\n scales=0;pairsets=0;surv=0\n for z in quad2(F[2],F[1],F[0]):\n  A=E2.a(E2.embed(A0),E2.m(E2.embed(A2),z));V=E2.a(E2.embed(V0),E2.m(E2.embed(V2),z))\n  if A!=E2.zero:pk=E2.m(E2.embed(NEG[Uc]),E2.i(A))\n  elif Cc:\n   assert Uc==0\n   pk=E2.m(E2.n(V),E2.i(E2.m(E2.embed(Cc),z)))\n  else:\n   if Uc or V!=E2.zero:continue\n   return 'degenerate'\n  assert E2.a(E2.m(A,pk),E2.embed(Uc))==E2.zero\n  assert E2.a(E2.m(E2.m(E2.embed(Cc),z),pk),V)==E2.zero\n  q=E2.m(E2.a(E2.m(pk,z),E2.embed(NEG[E])),E2.embed(INV[D]));rk=E2.m(E2.a(E2.one,E2.n(E2.m(pk,E2.embed(D)))),E2.embed(INV[B]))\n  iz=E2.i(z)\n  f=[emb2(E2.n(E2.m(rk,iz))),emb2(E2.m(q,iz)),emb2(E2.n(pk)),F12.one]\n  yy=cubic_roots(f);assert all(pe0(f,y,F12)==F12.zero for y in yy)\n  if any(y==F12.zero for y in yy):continue\n  z12=emb2(z);us=[F12.m(z12,F12.m(y,y))for y in yy];bs=[]\n  for v in us:\n   d=F12.a(F12.embed(5),F12.m(v,v))\n   if d==F12.zero:break\n   bs.append(F12.i(d))\n  if len(bs)!=3:continue\n  def sumf(v):\n   a=F12.zero\n   for x in v:a=F12.a(a,x)\n   return a\n  assert sumf(bs)==F12.embed(B) and sumf(F12.m(b,u)for b,u in zip(bs,us))==F12.embed(D)\n  assert sumf(F12.m(b,y)for b,y in zip(bs,yy))==F12.zero\n  scales+=1\n  uv=[emb12(F12.m(us[i],us[j]))for i,j in ((0,1),(0,2),(1,2))]\n  for cs in product(*(roots_c(x)for x in uv)):\n   pp=list(zip(((0,1),(0,2),(1,2)),cs));C=[[F24.one if i==j else F24.zero for j in range(3)]for i in range(3)]\n   for (i,j),v in pp:C[i][j]=C[j][i]=v\n   ww=[emb12(F12.m(b,y))for b,y in zip(bs,yy)];R=MUL[7][MUL[2][eps]]\n   ok=True\n   for j in range(3):\n    a=F24.zero\n    for i in range(3):a=F24.a(a,F24.m(C[j][i],ww[i]))\n    if a!=F24.m(F24.embed(MUL[R][D]),emb12(yy[j])):ok=False;break\n   pairsets+=1\n   if ok:surv+=1\n return scales,pairsets,surv\n\nfor p in [(46,10,6),(46,46,1)]:print(p,solve(*p),flush=True)\n", 'explore_m31_l2h3_tripleton_params.py': "exec(open('explore_m31_l2h3_uniform_support.py').read().split('G,ref=next(refs23())')[0])\n# F49 polynomial factorization by finite trial degree<=2.\ndef trim(a):\n a=list(a)\n while a and not a[-1]:a.pop()\n return a\ndef pa(a,b):\n c=[0]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ADD[c[i]][x]\n return trim(c)\ndef pm(a,b):\n if not a or not b:return []\n c=[0]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]\n return trim(c)\ndef ps(a,s):return trim([MUL[x][s]for x in a])\ndef pe(a,x):\n y=0\n for c in reversed(a):y=ADD[MUL[y][x]][c]\n return y\ndef pd(a,b):\n a=trim(a);q=[0]*max(0,len(a)-len(b)+1)\n while len(a)>=len(b):\n  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t\n  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]\n  a=trim(a)\n return trim(q),a\nquad=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]\ndef factor(a):\n a=ps(a,INV[a[-1]]);out=[]\n for x in range(49):\n  f=(NEG[x],1)\n  while len(a)>1 and pe(a,x)==0:\n   q,r=pd(a,f);assert not r;a=q;out.append(f)\n if len(a)>4:\n  for f in quad:\n   q,r=pd(a,f)\n   if not r:out.append(f);a=q;break\n if len(a)>1:out.append(tuple(a))\n return out\nG,ref=next(refs23());B=mass(G,ref);params=set()\nfor eps in(1,6):\n d,k=Drow(G,ref,eps)\n for t in set(MUL[NEG[a]][INV[b]]for a,b in zip(d,k)):\n  D=[ADD[a][MUL[b][t]]for a,b in zip(d,k)]\n  if sum(v!=0 for v in D)>5:continue\n  for j,v in enumerate(D):\n   if v:params.add((B[j],v,eps))\nfor B,D,eps in sorted(params):\n E=ADD[3][NEG[MUL[5][B]]]\n A=[ADD[ADD[E][6]][NEG[MUL[MUL[D][D]][INV[B]]]],0,NEG[INV[D]]]\n U=[0,ADD[MUL[E][INV[D]]][MUL[D][INV[B]]]]\n C=[0,ADD[MUL[ADD[2][NEG[E]]][INV[D]]][NEG[MUL[D][INV[B]]]]]\n V=[ADD[NEG[MUL[MUL[E][ADD[2][NEG[E]]]][INV[D]]]][MUL[5][D]],0,INV[B]]\n F=pa(pm(A,V),ps(pm(C,U),6))\n if not F:print('degenerate',B,D,eps);continue\n print(B,D,eps,'degree',len(F)-1,'factor degrees',[len(f)-1 for f in factor(F)],'poly',F)\n", 'explore_m31_l1h4_mass_odd.py': "# direct covariance for four high plus one isotropic low reference\nexec(open('explore_m30_mixed_feature_rank.py').read().split('def rank_coeff')[0])\nfrom itertools import permutations\nP=[(i,j)for i in range(7)for j in range(i,7)]\ndef refs():\n hp=list(combinations(range(4),2));seen=set()\n for bits in product((10,45),repeat=6):\n  C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]\n  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v\n  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(4))for flip in(0,1))\n  if sig in seen:continue\n  seen.add(sig);D=inv(C)\n  if D is None:continue\n  G=[row+[0]*3 for row in C]+[[0]*4+[0,1,0],[0]*4+[1,0,0],[0]*4+[0,0,1]]\n  ref=[]\n  for i in range(4):\n   x=[0]*7;x[i]=1;ref.append((x,1,0,3))\n  ref.append(([0]*4+[1,0,0],0,1,1))\n  yield G,ref\ndef calc(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi\n zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def pair(i,j):\n  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def high(S):\n  if not S:return tr+[0]*8\n  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]\n  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]\n def odd(S):\n  if not S:return [0]*28+[MUL[INV[7]][v]for v in G[4]]+[0]\n  j=S[0];return [MUL[INV[6]][v]for v in pair(4,j)]+[MUL[INV[6]][NEG[MUL[3][v]]]for v in G[4]]+[0]\n def cov(a,b):\n  v=dot(a,[dot(row,b)for row in Mi])\n  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]\n  return v\n wm={};om={}\n for d in range(5):\n  for J in combinations(range(4),d):wm[J]=cov(high(J[:2]),high(J[2:]))\n for d in range(4):\n  for J in combinations(range(4),d):om[J]=cov(odd(J[:1]),high(J[1:]))\n assert all(x==0 for x in om.values())\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n B=[MUL[INV[16%7]][dot(list(wm.values()),[ch(s,J)for J in wm])]for s in product((1,6),repeat=4)]\n return B\nfor G,ref in refs():\n B=calc(G,ref);nz=sum(x!=0 for x in B)\n ts=Counter(MUL[MUL[b][b]][MUL[b][ADD[1][NEG[MUL[5][b]]]]]for b in B if b and ADD[1][NEG[MUL[5][b]]])\n print('B',B,'nonzero',nz,'singleton t4 distribution',ts)\n", 'explore_m30_mixed_feature_rank.py': 'from itertools import product,combinations\nfrom collections import Counter\n# F49 theta²=6; alpha,beta=3±theta.\nADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]\nNEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]\nMUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]\nINV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]\ndef dot(x,y):\n z=0\n for a,b in zip(x,y):z=ADD[z][MUL[a][b]]\n return z\ndef inv(A):\n n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]\n for j in range(n):\n  i=next((i for i in range(j,n)if M[i][j]),None)\n  if i is None:return None\n  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]\n  for i in range(n):\n   if i!=j:\n    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]\n return [a[n:]for a in M]\ndef low(r):\n ps=list(combinations(range(1,r),2))\n for bits in product((1,6),repeat=len(ps)):\n  A=[[0]*r for _ in range(r)]\n  for j in range(1,r):A[0][j]=A[j][0]=1\n  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a\n  B=inv(A)\n  if B is None:continue\n  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]\ndef high(h):\n for bits in product((10,45),repeat=h*(h-1)//2):\n  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]\n  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a\n  B=inv(A)\n  if B is None:continue\n  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]\ndef rank_coeff(L,H):\n r=len(L[0][0]);h=len(H[0][0]);assert r+h==6\n basis={}\n def insert(col):\n  for k,row in sorted(basis.items()):\n   t=col[k]\n   if t:col=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(col,row)]\n  k=next((i for i,a in enumerate(col)if a),None)\n  if k is not None:basis[k]=[MUL[INV[col[k]]][a]for a in col]\n for v,r0 in L:\n  for z,n in H:\n   # x_i = omega*v_i in low, z_i in high, a in normal.\n   coords=[(1,x)for x in v]+[(0,x)for x in z]+[(2,1)]\n   columns=[[0]*36 for _ in range(5)]\n   for k,(i,j)in enumerate(combinations(range(8),2)): # 28 pairs i<j-1 or same diag via j-1\n    m,x=coords[i];p,y=coords[j-1];f=MUL[x][y]\n    if m==p==2:\n     columns[0][k]=MUL[f][ADD[1][NEG[n]]];columns[3][k]=NEG[MUL[f][r0]]\n    else:\n     idx={(0,0):0,(0,1):1,(0,2):2,(1,1):3,(1,2):4}[tuple(sorted((m,p)))]\n     columns[idx][k]=f\n   for k,(m,x)in enumerate(coords,28):columns[m][k]=x\n   columns[3][35]=1\n   for c in columns:insert(c)\n return len(basis)\nfor r,h in [(2,4),(3,3),(4,2),(5,1)]:\n ls=list(low(r));hs=list(high(h));counts=Counter(rank_coeff(L,H)for L in ls for H in hs)\n print(r,h,len(ls),len(hs),counts,flush=True)\n', 'explore_m30_low6_singular.py': "from itertools import product,combinations\nfrom collections import Counter,defaultdict\np=7;n=6\nADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]\nNEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]\nMUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]\nINV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]\nROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}\npairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]\nsigns=[(1,)+s for s in product((1,6),repeat=n-1)]\ndef dot(x,y):return sum(a*b for a,b in zip(x,y))%7\ndef inverse(A):\n M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]\n for j in range(n):\n  i=next((i for i in range(j,n)if M[i][j]),None)\n  if i is None:return None\n  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]\n  for i in range(n):\n   if i!=j:\n    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]\n return [row[n:]for row in M]\nfrom itertools import permutations\nn=6;ps=list(combinations(range(1,n),2))\ndef mat(bits):\n A=[[0]*n for _ in range(n)]\n for i in range(1,n):A[0][i]=A[i][0]=1\n for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a\n return A\ndef orbit(bits):\n A=mat(bits);out=set()\n for p in permutations(range(n)):\n  d=[1]+[A[p[0]][p[j]] for j in range(1,n)]\n  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in ps))\n return out\nremaining=set(product((1,6),repeat=len(ps)));reps=[]\nwhile remaining:\n b=min(remaining);orbs=orbit(b);assert b in orbs and orbs<=remaining;remaining-=orbs;reps.append((b,len(orbs)))\nprint('orbits',len(reps),'sizes',Counter(k for b,k in reps),'sum',sum(k for b,k in reps))\n\n\nparams=Counter();lowrecs=[]\nfor bits,orbit_size in reps:\n A=mat(bits);B=inverse(A)\n if B is None:continue\n M=[]\n for s in signs:\n  x=tuple(dot(row,s)for row in B);M.append((s,x,dot(s,x)))\n lowrecs.append((A,M))\n for s0,x0,r0 in M:\n  for s,x,r in M:\n   for u0 in (3,4):params[r0,r,dot(s,x0),u0]+=1\nprint('nonsingular orbits',len(lowrecs),'parameter count',len(params),flush=True)\ndef trim(a):\n a=list(a)\n while a and not a[-1]:a.pop()\n return a\ndef pa(a,b):\n c=[0]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ADD[c[i]][x]\n return trim(c)\ndef pm(a,b):\n c=[0]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]\n return trim(c)\ndef ps(a,s):return trim([MUL[x][s]for x in a])\ndef pe(a,x):\n y=0\n for c in reversed(a):y=ADD[MUL[y][x]][c]\n return y\ndef div(a,b):\n a=trim(a);q=[0]*max(0,len(a)-len(b)+1)\n while len(a)>=len(b):\n  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t\n  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]\n  a=trim(a)\n return trim(q),a\nirreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]\ndef factor(a):\n a=ps(a,INV[a[-1]]);out=[]\n for x in range(49):\n  f=(NEG[x],1)\n  while len(a)>1 and pe(a,x)==0:\n   q,r=div(a,f);assert not r;a=q;out.append(f)\n if len(a)>4:\n  for f in irreducible_quads:\n   q,r=div(a,f)\n   if not r:out.append(f);a=q;break\n if len(a)>1:out.append(tuple(a))\n return out\n\nfrom collections import defaultdict\nfrom functools import lru_cache\nfrom random import Random\nrng=Random(29061)\n# Generic exact finite-field tower, normalized immutable tuples.\nclass Base:\n size=49;zero=0;one=1\n def a(self,x,y):return ADD[x][y]\n def n(self,x):return NEG[x]\n def m(self,x,y):return MUL[x][y]\n def i(self,x):assert x;return INV[x]\n def embed(self,x):return x\n def rand(self):return rng.randrange(49)\n def p(self,x,n):\n  y=self.one\n  while n:\n   if n&1:y=self.m(y,x)\n   x=self.m(x,x);n//=2\n  return y\nclass Ext:\n def __init__(self,F,f):\n  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d\n  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)\n def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))\n def n(self,x):return tuple(self.F.n(a)for a in x)\n def m(self,x,y):\n  F=self.F;d=self.d;c=[F.zero]*(2*d-1)\n  for i,a in enumerate(x):\n   if a==F.zero:continue\n   for j,b in enumerate(y):\n    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))\n  for j in range(2*d-2,d-1,-1):\n   if c[j]==F.zero:continue\n   for i,a in enumerate(self.f[:-1]):\n    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))\n  return tuple(c[:d])\n def p(self,x,n):\n  y=self.one\n  while n:\n   if n&1:y=self.m(y,x)\n   x=self.m(x,x);n//=2\n  return y\n def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)\n def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)\n def rand(self):return tuple(self.F.rand()for _ in range(self.d))\nF=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)\nE2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2\nD2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))\nE4=Ext(E2,[E2.n(D2),E2.zero,E2.one])\n# fixed cubic irreducible over F49\nf3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))\nK3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)\nE6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])\n# polynomial arithmetic and exact splitting in fields containing all roots.\ndef tr(a,F):\n a=list(a)\n while a and a[-1]==F.zero:a.pop()\n return a\ndef pa0(a,b,F):\n c=[F.zero]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=F.a(c[i],x)\n return tr(c,F)\ndef pm0(a,b,F):\n c=[F.zero]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))\n return tr(c,F)\ndef ps0(a,s,F):return tr([F.m(x,s)for x in a],F)\ndef div0(a,b,F):\n a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])\n while len(a)>=len(b):\n  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t\n  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))\n  a=tr(a,F)\n return tr(q,F),a\ndef gcd0(a,b,F):\n while b:a,b=b,div0(a,b,F)[1]\n return ps0(a,F.i(a[-1]),F) if a else []\ndef powmod(a,k,f,F):\n y=[F.one]\n while k:\n  if k&1:y=div0(pm0(y,a,F),f,F)[1]\n  a=div0(pm0(a,a,F),f,F)[1];k//=2\n return y\ndef pe0(a,x,F):\n y=F.zero\n for c in reversed(a):y=F.a(F.m(y,x),c)\n return y\ndef split(f,F):\n if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]\n for _ in range(1000):\n  a=[F.rand(),F.one]\n  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)\n  h=gcd0(g,f,F)\n  if 1<len(h)<len(f):\n   q,r=div0(f,h,F);assert not r\n   return split(h,F)+split(q,F)\n raise AssertionError('split exhausted')\n\nL12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed\n# f3 irreducible over E4 since base degree3 and 4 are coprime.\ndef emb4(x):return (x,E4.zero,E4.zero)\ndef emb3(x):return tuple(E4.embed(a)for a in x)\n@lru_cache(None)\ndef roots(f):\n d=len(f)-1\n if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)\n F0=K3 if d==3 else E4\n poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))\n assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)\n return tuple((emb3(x)if d==3 else emb4(x))for x in rr)\n# square root in E4 for K=0 or c=0 roots: quantities lie in F49²\n@lru_cache(None)\ndef sqrt4(x):\n assert x[1:]==(E4.zero,E4.zero)\n v=x[0]\n if v==E4.zero:return FF.zero\n rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2\n return emb4(rr[0])\n\ndef equation(r0,r,rc,u0):\n K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq\n B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])\n N=pa([NEG[a0sq],0,1],ps(W,B));F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]]))if K else N\n assert F\n fs=factor(F);facprod=[1]\n for f in fs:facprod=pm(facprod,f)\n assert facprod==ps(F,INV[F[-1]])\n return K,a0sq,W,N,fs,F\nEq={p:equation(*p)for p in params}\n@lru_cache(None)\ndef types(r0,r,rc,u0):\n K,a0sq,W,N,fs,F=Eq[r0,r,rc,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)\n cs=set(c for f in fs for c in roots(tuple(f)));out=set()\n assert all(pe0([E(a)for a in F],c,FF)==FF.zero for c in cs)\n for c in cs:\n  u=pe0([E(a)for a in W],c,FF)\n  if u==FF.zero:continue\n  if K and c!=FF.zero:\n   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),c)));oms=[om]\n  else:\n   om=sqrt4(u);oms=[om,FF.n(om)]\n  for om in oms:\n   if FF.m(om,om)!=u:continue\n   a=FF.m(FF.a(c,FF.n(FF.m(E(K),om))),a0i)\n   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=FF.one:continue\n   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero\n   out.add((om,a,u))\n return tuple(sorted(out))\nall_types={p:types(*p)for p in params}\nprint('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)\n@lru_cache(None)\ndef compat(A,B,rc):\n om,a,u=A;om1,a1,u1=B;c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1))\n return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,u1)))==FF.zero\ndef maximal_cliques(adj):\n out=[]\n def rec(R,P,X):\n  if not P and not X:out.append(R);return\n  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0\n  mask=P&~adj[u]\n  while mask:\n   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi\n   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi\n rec(0,(1<<len(adj))-1,0);return out\n\nstats=Counter();clstats=Counter();zeropat=Counter();examples={};structures=Counter();seen=set();colorstats=Counter()\nfor A,M in lowrecs:\n for s0,x0,r0 in M:\n  for u0 in(3,4):\n   a0=sqrt4(E(ADD[1][NEG[MUL[MUL[7][r0]][u0]]]));anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,anchor)]\n   for s,x,r in M:\n    for ty in all_types[r0,r,dot(s,x0),u0]:\n     if (s,x,ty)!=tv[0]:tv.append((s,x,ty))\n   stats[len(tv)]+=1\n   adj=[0]*len(tv)\n   for a,b in combinations(range(len(tv)),2):\n    if compat(tv[a][2],tv[b][2],dot(tv[a][0],tv[b][1])):adj[a]|=1<<b;adj[b]|=1<<a\n   sg=[FF.m(ty[2],ty[2])==E(2)for s,x,ty in tv]\n   for i in range(1,len(tv)):\n    if sg[i]:structures[tv[i][0]==s0,tv[i][2][2]==FF.n(anchor[2]),tv[i][2][2]==anchor[2]]+=1\n   bins=[]\n   for i in sorted(range(len(tv)),key=lambda i:(-adj[i].bit_count(),i)):\n    for j,mask in enumerate(bins):\n     if not (adj[i]&mask):bins[j]|=1<<i;break\n    else:bins.append(1<<i)\n   assert all(not(adj[i]&mask)for mask in bins for i in range(len(tv))if mask>>i&1)\n   colorstats[sum(max(2 if sg[i]else 1 for i in range(len(tv))if mask>>i&1) for mask in bins)]+=1\n   for mask in maximal_cliques(adj):\n    if not mask&1:continue\n    ss=sum(1 for i in range(len(tv))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss\n    key=(ss,nn);clstats[key]+=1\n    if key not in examples:examples[key]=(A, [tv[z]for z in range(len(tv))if mask>>z&1])\nprint('orbits',len(lowrecs),'weighted color bounds',sorted(colorstats.items()))\nprint('candidate counts',sorted(stats.items()))\nprint('anchored cliques',sorted(clstats.items()))\nprint('singular structure',structures)\nprint('cache',compat.cache_info())\n\n\n", 'verify_m31_l2h3_both_absent.py': "exec(open('explore_m31_l2h3_uniform_support.py').read().split('G,ref=next(refs23());')[0])\nG,ref=next(refs23()); B=mass(G,ref);assert all(B)\nrows=[]\nfor eps in (1,6):\n d,k=Drow(G,ref,eps);cases=[]\n for t in sorted(set(MUL[NEG[a]][INV[b]] for a,b in zip(d,k))):\n  D=[ADD[a][MUL[b][t]] for a,b in zip(d,k)];mask=sum(1<<j for j,v in enumerate(D) if v)\n  for S in range(255):\n   if S&mask==mask and 3*S.bit_count()<=31:cases.append((S,D))\n rows.append(cases)\ncounts=Counter();n=0\nfor (a,Da),(b,Db) in product(*rows):\n baseline=3*(a.bit_count()+b.bit_count())\n if a|b!=255 or baseline>31:continue\n extra=sum(bool((a>>j&1) and not (b>>j&1) and Da[j]) + bool((b>>j&1) and not (a>>j&1) and Db[j]) for j in range(8))\n counts[baseline+extra]+=1;n+=1\nassert n==16 and min(counts)==34,(n,counts)\nprint('BOTH_ABSENT',n,'corrected lower histogram',counts)\n"}
SHA256 = {'explore_m31_l2h3_nonsingular.py': 'f67e2e38cbeff0632cab68b34114439703d5294eacda4ab12c06fac4b27d3de9', 'explore_m31_l2h3_uniform_support.py': 'ac0359b03464c069c636fd1e6b826384b73c2bdd261396986eda4395b1832fe8', 'explore_m31_l2h3_tripleton_test.py': 'c8db14326244b419db10ad6b141852d4d6fe782b82886dc395291d5778a6f369', 'explore_m31_l2h3_fullrow_doubleton_mass.py': '6f3c9cd9d37e8fcedccea20fb2d58a7bfba76bd0844608af57c83c9cc809f52a', 'explore_m31_l2h3_fullrow_overlap_masses.py': 'e1837d0dc95252a244389d2df98c6aa02ec77f7a81129518cafc4fc501813979', 'explore_m31_l2h3_overlap_tripleton.py': '5ee9689b447bbc48ec945d107741032073b68255a881298544d55613a8e019f5', 'explore_m31_l2h3_tripleton_params.py': 'ad186ed668c3c5a13cac9cb122e2e69595f8ed9112a0960f71125d5eab029e76', 'explore_m31_l1h4_mass_odd.py': '68763e18baea9ad9b6f4e03511b2d65626fc0884064329aafd003c18671912ec', 'explore_m30_mixed_feature_rank.py': 'f58cf0e17e99f6f0ff68df335819146b118dc919ce9aa6c383f58d825e73b471', 'explore_m30_low6_singular.py': 'c51422cdfe11759fcf630ebe4f90d21c4b5caf4af0661d6066e6b0390fdd81ce', 'verify_m31_l2h3_both_absent.py': '5294dfe76804e4a367027f5a3095e7a97853b776b4c7e5b221cb37c602fb0b33'}
with tempfile.TemporaryDirectory(prefix='r8-l2h3-exact-') as tmp:
    root=pathlib.Path(tmp)
    for name,src in SOURCES.items():
        payload=src.encode();assert hashlib.sha256(payload).hexdigest()==SHA256[name]
        (root/name).write_bytes(payload)
    outputs={}
    for name in ['explore_m31_l2h3_nonsingular.py','explore_m31_l2h3_uniform_support.py','explore_m31_l2h3_tripleton_test.py','verify_m31_l2h3_both_absent.py','explore_m31_l2h3_fullrow_doubleton_mass.py','explore_m31_l2h3_fullrow_overlap_masses.py','explore_m31_l2h3_overlap_tripleton.py']:
        cp=subprocess.run([sys.executable,name],cwd=root,capture_output=True,text=True,check=True);outputs[name]=cp.stdout;print(name,cp.stdout,flush=True)
    assert 'bounds Counter({24: 1, 32: 1})' in outputs['explore_m31_l2h3_nonsingular.py']
    assert 'BOTH_ABSENT 16 corrected lower histogram Counter({36: 14, 34: 2})' in outputs['verify_m31_l2h3_both_absent.py']
    z=outputs['explore_m31_l2h3_tripleton_test.py'].splitlines();assert len(z)==8 and all(x.endswith(', 0)') for x in z)
    z=outputs['explore_m31_l2h3_overlap_tripleton.py'].splitlines();assert len(z)==2 and all(x.endswith(', 0)') for x in z)
    assert 'Counter({(15, 16, 17): 8, (15, 16, 21): 2, (12, 19, 17): 2})' in outputs['explore_m31_l2h3_fullrow_doubleton_mass.py']
    z=outputs['explore_m31_l2h3_fullrow_overlap_masses.py'].splitlines();assert sum('class 0 masses ()' in x for x in z)==2;assert sum('masses (((22, 0), (0, 0)),)' in x for x in z)==6
    print('ALL_SCOPED_FINITE_REPLAY_ASSERTIONS_PASS')
```

## Exact replay output

```text
explore_m31_l2h3_nonsingular.py rows [12, 12]
rows [16, 16]
stats Counter({(7, 7, 21): 6, (6, 6, 18): 6, (4, 4, 12): 2, (5, 5, 15): 2}) bounds Counter({24: 1, 32: 1})

explore_m31_l2h3_uniform_support.py mass B high [27, 24, 24, 19, 24, 19, 19, 24]
feasible relaxed patterns Counter({(True, False, 16, 15, None, 28): 4, (False, True, 15, 16, 21, None): 4, (False, False, 15, 15, 21, 25): 4, (False, False, 15, 15, 31, 28): 4, (False, False, 12, 18, 21, 25): 3, (False, False, 18, 12, 31, 28): 3, (True, False, 16, 15, None, 25): 1, (True, False, 16, 12, None, 28): 1, (False, True, 12, 16, 21, None): 1, (False, False, 12, 15, 21, 25): 1, (False, True, 15, 16, 31, None): 1, (False, False, 15, 12, 31, 28): 1}) examples {(True, False, 16, 15, None, 25): (255, 151), (True, False, 16, 12, None, 28): (255, 105), (True, False, 16, 15, None, 28): (255, 107), (False, True, 12, 16, 21, None): (105, 255), (False, False, 12, 15, 21, 25): (105, 151), (False, False, 12, 18, 21, 25): (105, 159), (False, True, 15, 16, 21, None): (107, 255), (False, False, 15, 15, 21, 25): (107, 151), (False, True, 15, 16, 31, None): (151, 255), (False, False, 15, 12, 31, 28): (151, 105), (False, False, 15, 15, 31, 28): (151, 107), (False, False, 18, 12, 31, 28): (159, 105)}

explore_m31_l2h3_tripleton_test.py (19, 10, 6) (2, 16, 0)
(19, 46, 1) (2, 16, 0)
(24, 10, 6) (2, 16, 0)
(24, 46, 1) (2, 16, 0)
(27, 2, 6) (2, 16, 0)
(27, 5, 1) (2, 16, 0)
(27, 12, 6) (1, 8, 0)
(27, 44, 1) (1, 8, 0)

verify_m31_l2h3_both_absent.py BOTH_ABSENT 16 corrected lower histogram Counter({36: 14, 34: 2})

explore_m31_l2h3_fullrow_doubleton_mass.py full row uniform bound stats Counter({(15, 16, 17): 8, (15, 16, 21): 2, (12, 19, 17): 2}) exceptions {(12, 19, 17): (0, 28, 105)} anchor cache CacheInfo(hits=34, misses=4, maxsize=None, currsize=4) double cache CacheInfo(hits=2320, misses=112, maxsize=None, currsize=112)

explore_m31_l2h3_fullrow_overlap_masses.py side 0 class 0 masses ()
gcd degree 1 factors [1]
side 0 class 3 masses (((22, 0), (0, 0)),)
side 0 class 5 masses (((22, 0), (0, 0)),)
side 0 class 6 masses (((22, 0), (0, 0)),)
side 1 class 0 masses ()
gcd degree 1 factors [1]
side 1 class 3 masses (((22, 0), (0, 0)),)
side 1 class 5 masses (((22, 0), (0, 0)),)
side 1 class 6 masses (((22, 0), (0, 0)),)

explore_m31_l2h3_overlap_tripleton.py (46, 10, 6) (2, 16, 0)
(46, 46, 1) (2, 16, 0)

ALL_SCOPED_FINITE_REPLAY_ASSERTIONS_PASS
```


---

## Source unmatched-D7-obstruction.md

# Unmatched strict-witness branch at D7: exact weighted obstruction

**Group 13 mathematical research grid.** Scope D=7=d+4, s=5, top profile h=(3,4,5,1,1); primitive integral balanced residual x=A f, f=(D−h)/D, augmented cyclic quotient, positive dual, nonnegative relation atom columns supported on at most two rows. We **do not assume strict witness matching**. This note excludes every matrix in this profile for which strict matching fails. The already matched finite cases are separate. No higher-support or global claim.

## Signed class forces a support matching with one nonstrict diagonal

Write E3,F4,B5, ordinary O. Strict witnesses can overlap only B/E or B/F. If strict matching fails, every B strict witness overlaps E or F and all overlapping partners reachable in the strict Hall component have no alternate strict row outside that component (otherwise augment). E,F,O pairwise disjoint. Signed class j3 has numerator coordinates λ_E=5,λ_F=2,λ_B=−1,λ_O=4; upper differences +1,−1,−3,−2. On a nonwitness E row of weight M, x≥M implies other contributions numerator≥3M; all other negative differences at least 1/3 of their f numerators, so upper-safe. On E/B shared strict row, strict B gives M<5N/4 (B weight N), so upper safe. On any shared E or F strict row y≥0 because N<3M/2 or N<2M respectively. Negative elsewhere containing B weight W implies W≥7+5W_E+2W_F+4W_O, x≤2W/7+(3/2)(W−7)/7<W, strict B not shared with E/F (O cannot overlap B). Thus if E is reachable in failed Hall component, all its strict witnesses must share B (otherwise augment), candidate upper-safe everywhere and alternative B witness contradiction. Therefore only F reachable. B and F must have unique common strict row r; E and both O strict at disjoint other rows.

Signed class j6 numerator λ_E=3,λ_F=4,λ_B=−2,λ_O=1; upper differences −1,+1,−4,−5. Other F nonwitness rows x≥F weight M imply other numerator contributions≥4M, and all deficits≥1/4 of other f numerators, so upper-safe. Shared F/B row upper by strict B `5N≥7+3M+...`, hence M<5N/3. Thus this signed class universally ≤x. It is integral, distinct from 0 and x, so primitive forces negative somewhere. At every strict E row, strict inequality `3M≥7+2W_B+...` makes signed y positive; F row similarly `4M≥7+2W_B+...`, and ordinary strict `M≥7+2W_B+...` also. Therefore negative occurs on a row s with no strict witness. There must be exactly one such row, since four distinct strict rows already accounted for; in particular each other strict column has unique strict row. B has positive coefficient N at s, so match B to s, F to r, remaining columns to their strict rows. This is a valid support matching with exactly one nonstrict diagonal. At B row negativity gives

`2 B_B≥7+3W_E+4W_F+W_O`.

Return to signed j3. It cannot be upper-safe everywhere or preceding alternative witness contradicts failed matching. Its only possible upper failure is E's unique strict row, giving by integrality

`B_E≥7+W_F+3W_B+2W_O`.

F and O strict yield usual affine bounds `[7+Σ(7−k)W]/4` and `7+Σ(7−k)W` respectively. For all matched rows leaf cost7 by integral congruence. Thus exact affine costs in verifier, despite B row not strict.

## Weighted cycle reduction with nonstrict matched diagonal

Functional graph still valid: one nonzero offdiagonal per column by support≤2. All h units modulo7, row congruence and rank budget sum max(1,leaves)≤2 as usual. Even cycle slope products need not individually exceed1, but full cycle product must. Exact enumeration of all 73 ordered distinct-role even cycles (length2,4, ordinary repeated allowed) gives min slope product1. Positive affine intercepts imply any deletion slope times all competing diagonal/weight ratios exceeds1, paying negative cancellation when even cycle cut. Odd cycles have positive sign and need no cancellation compensation. At attached cycle retain attached child, other discarded weights positive; at bare strong cycle cut to leaf7 using strong affine bound (E or O); split branches retaining child, lower all remaining weights to unit. This results in one/two arithmetic path lower, except pure weak B-F cycle where opposing slope product exactly1 and intercepts positive make determinant factor monotone, lower at unit weights. Other component contains strong E/O and cuts to one path. Exact comparison over all role orders and path boundaries: min path3528, pure B-F factor times remainder63063/8, both strictly > reference1680. Hence unmatched strict Hall branch excluded, without claiming strict matching for this profile.

## Exact verifier and receipt

### `unmatched.py`

```python
import itertools,math,json
from fractions import Fraction as F
h=[1,1,3,4,5];D=7;d=3
ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def slope(i,k):
 if i==1:return F(D-k)
 if i==3:return F({1:2,4:1,5:3}[k])
 if i==4:return F(D-k,4)
 return F({1:1,3:3,4:4}[k],2)
def c(i,k):
 if not k:return F(D)
 return slope(i,k)+F(D,4 if i==4 else 2 if i==5 else 1)
cycle=[]
for n in (2,4):
 for q in set(itertools.permutations(h,n)):
  z=math.prod(slope(i,k) for i,k in zip(q,q[1:]+q[:1]));assert z>=1;cycle.append((z,q))
z=min((math.prod(c(v,0 if i==len(q)-1 or i+1==cut else q[i+1]) for i,v in enumerate(q)),q,cut) for q in set(itertools.permutations(h)) for cut in range(1,len(h)+1))
p=(c(4,5)*c(5,4)-1)*min(math.prod(c(v,0 if i==2 else q[i+1]) for i,v in enumerate(q)) for q in set(itertools.permutations([1,1,3])))
assert z[0]>ref and p>ref
print(json.dumps({'even_cycles':len(cycle),'min_even_slope_product':str(min(cycle)[0]),'path':str(z[0]),'path_witness':z[1:],'pure':str(p),'ref':ref},indent=2))

```

### `unmatched_log.json`

```json
{
  "even_cycles": 73,
  "min_even_slope_product": "1",
  "path": "3528",
  "path_witness": [
    [
      1,
      3,
      4,
      5,
      1
    ],
    1
  ],
  "pure": "63063/8",
  "ref": 1680
}

```


---

## Source tiny-parametric-functional-obstruction.md

# Four tiny slack-four parametric profiles: exact complete obstruction

**Group 13 mathematical research grid.** Scope D=d+4,s=D−2, four tiny parametric profiles not included in broad-family theorem: D7 h(3,4,5), (6,5), (2,6,4); D9 h(8,5), with ordinary ones filling support. Primitive integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. All excluded from strict improvement in two-sparse model. For D7(3,4,5) the companion `unmatched-D7-obstruction.md` separately proves failed strict matching impossible for any improving candidate (exact path lower3528>1680); we enumerate strict-matched remainder. For other three, automatic matching below. No dense/global claim.

## 1. Signed-class matching for the three remaining cases

Use numerator units of λ and row comparisons; all signed classes are congruent to jf modulo integers. Each column has a strict witness, overlap only indicated high pairs.

**D7(6,5)** name C6,B5,O1, shared strict row weights M,N,S respectively (ordinary total). Signed j5 λ_C=−2,λ_B=3,λ_O=2, upper differences (−3,+1,−4). Shared upper by strict C (`6M≥7+2N+6S`). Other B nonwitness rows with coefficient W have other f numerator contribution≥5W; other deficits at least 2/3 of their f numerators, paying +W. Shared lower if N≥(2M−2S)/3. A negative elsewhere C weight W has `2W≥7+3W_B+2W_O`, so x≤W/7+3(2W−7)/7=W−3<W, alternate C witness. If shared lower fails, use signed j2 λ_B=−3,λ_C=2,λ_O=5, upper differences (C+1,B−5,O−1). Shared upper by strict B; other C nonwitness rows other contribution≥6W, deficit ratio≥1/6 pays. Shared lower `2M−3N+5S>0` from failed previous lower. Negative B row `3W≥7+2W_C+5W_O` gives x≤2W/7+(6/5)(3W−7)/7<W. Either gives alternate strict witness.

**D7(2,6,4)** name C6,E2,F4,O1. Only C can share (with E or F). If failed Hall component reaches F, signed j6 λ_C=−1,λ_E=2,λ_F=4,λ_O=1; upper differences (C−2,E−3,F+1,O−5). At shared C/F strict row upper by strict C, F weight M<2 C weight N; other F nonwitness rows require other f numerator≥4M, deficit ratio≥3/5 pays. If F reachable, any F strict witness not shared C would augment, so upper-safe everywhere. Shared lower at E or F strict witness because N<2M_E or N<4M_F, hence signed y positive there. Negative C weight W≥7+2W_E+4W_F+W_O gives x≤W/7+6(W−7)/7<W. Alternate C witness. If F not reachable, C shares only E; use signed j5 λ_C=−2,λ_E=4,λ_F=1,λ_O=2 all upper-safe. Shared E strict N<2M_E gives nonnegative; negative C row `2W≥7+4W_E+W_F+2W_O` gives x≤W/7+3(2W−7)/7=W−3<W. Thus matching.

**D9(8,5)** C8,B5,O1. Signed j2 λ_B=−1,λ_C=2,λ_O=7, upper differences C+1,B−5,O−1. Shared C/B upper by strict B (M_C<5N_B); other C nonwitness rows other numerator contribution≥8M_C, deficits at least1/8 of other f numerator. Shared lower by strict C (N_B<2M_C). Negative B row W≥9+2W_C+7W_O gives x≤4W/9+(8/7)(W−9)/9<W, alternate B witness. Matching.

## 2. Exact matched graph enumeration

All h units modulo prime7 or p3|9, so component/leaf deficiency budget≤2. Matched support at most two entries gives functional rooted/unicyclic graph. Complete canonical shape enumeration and local row strict/integral constraints. For 2cycles primitive atoms incomparable, rematch larger coefficient in each row, giving determinant factor≥sum diagonal−1; odd cycle product lower; even cycle length≥4 bound `(1−1/L)∏B`, L=∏(D−h)/h>1 explicitly verified on all shapes. Monotone bound caps each row below exact reference, exhaust all local positive-weight choices within cap. Require each positive fractional class j2..D−1 rejected by some row; remaining candidates checked for cyclic augmented quotient mod prime ranks, and primitive signed inverse box exactly. Independent diagonal-first and weight-first enumeration match all4,916 canonical shape/profile combinations,157 below coarse product bound. Exactly one positive-gate matrix (D7(3,4,5)) but signed class2 rejects. All other zero gate candidates, no survivor. (Counts summed from exact receipt.) Hence together with unmatched companion and four broad parametric theorem closes all four new noncomplementary families.

## Appendix: complete exact source and matched receipts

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

### `math-radio-four-slack-parametric-tiny/graph.py`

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
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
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
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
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
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7,[3,4,5]),(7,[6,5]),(7,[2,6,4]),(9,[8,5])):
  out.append(run(D,sp));open('math-radio-four-slack-parametric-tiny/graph_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-parametric-tiny/graph_replay.py`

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
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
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
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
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
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7,[3,4,5]),(7,[6,5]),(7,[2,6,4]),(9,[8,5])):
  out.append(run(D,sp));open('math-radio-four-slack-parametric-tiny/graph_replay_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-parametric-tiny/graph_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 38,
      "shape_rows_processed": 38,
      "positive_gate_matrices": 1,
      "witness_class_2": 1
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      6,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      6,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 38,
      "shape_rows_processed": 38
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      8,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 76,
      "shape_rows_processed": 76
    },
    "found": []
  }
]
```

### `math-radio-four-slack-parametric-tiny/graph_replay_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      3,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 38,
      "shape_rows_processed": 38,
      "positive_gate_matrices": 1,
      "witness_class_2": 1
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      6,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      6,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 38,
      "shape_rows_processed": 38
    },
    "found": []
  },
  {
    "D": 9,
    "sp": [
      8,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 2353,
      "below_shape_bounds": 76,
      "shape_rows_processed": 76
    },
    "found": []
  }
]
```


---

## Source small-four-two-functional-obstruction.md

# Small-complement four-two slack-four profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+4,s=D−2, top numerator profile `{2,2,2,2,a,D−a,1^(D−8)}` interpreted with implicit ordinary1 for a1. Smaller complementary unit a1 at D≥7 or a2 at odd D≥9 (minimum fitting support). Primitive balanced integral residual, augmented cyclic quotient, positive dual, integer nonnegative relation atom columns with at most two nonzero rows. No strict improvement over prior minimum-denominator sparse reference. Together with generic theorem closes four-two partition (D6 support4 separate earlier exact certificate). No private target data.

For a1 roles B=D−1, four E2,O. Signed inverse B class j=D−1, λ_B=−1/D,g_E=2,g_O=1 all upper-safe, strict E/B overlap row makes signed y nonnegative (strict E gives B weight N<2M). Negative elsewhere B weight W≥D+Σg_kW_k gives x≤W/D+(D−1)(W−D)/D<W, alternative strict B not overlapping E/O. All E/O sets disjoint, hence matching. a2 five E2,B=D−2, no overlaps. Signed inverse B j=(D−1)/2 assigns g_E=1,g_O=(D+1)/2, upper-safe. In both cases parent-safe a g≥k, hence B strong `D+Σg_kW_k`, ordinary strong, E weak strict `[D+Σ(D−k)W]/2`. Leaf D/gcd(D,h). Only a1 E receiving B child slope1/2; its next parent receives E slope≥2 (E:(D−2)/2≥2 at D≥7, B2, O D−2), so all cycle products and deletion compensations exceed1. At most one such weak edge per cycle. Choose p|D with v_p(D)>max v_p(h) by D>lcm(2), every leaf zero modp and each component nonzero right kernel after dividing numerator vector by minimal p exponent. Rank budget max(1,leaf count) sum≤2. Cut attached cycles paid by deleted slope and compensating ratios, bare strong at strong row leafD, branches retaining weak edge if required. Pure all-E cycle length2…4 or2…5 monotone lower unit factor `(D−1)^l+(-1)^(l−1)`. Remaining strong B component has≤1 leaf and cuts to single path. No feasible modified graph asserted.

Normalized s0=1/D, H(B)=1−a s0,H(E)=2s0,H(O)=s0. Ordinary2−H(child), weak (2−H(child))/2, strong B→E=1+2s0 or1+s0, B→O=1+s0 or(3+s0)/2. Leaf1/gcd(D,h). Exact endpoint log-concavity compression `2^(4−K−R) M` gives path minima132957065551401/2621440000000000 and2716122910550049/104857600000000000 respectively (> .0507 and .0259029); all pure comparisons>.0509. Ratio to explicit prior R1 is at least the latter constant times `[1+8/(2D−9)]^(D−6)`; at D51 degree-eight monotone binomial lower exceeds1.05. Exact finite count-state DP up to D100 (94 a1,46 a2) including no-ordinary path cases, pure weak cycles and all path orders gives min ratios1.62 at D8 (63504>39200) and1.251706873 at D11 (1981980000>1583421840), no misses. Thus both small complements universally excluded.

## Appendix: complete exact source and receipts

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

### `math-radio-four-slack-four2-small/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,label in ((1,'BEEEE'),(2,'BEEEEE')):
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

### `math-radio-four-slack-four2-small/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,2,2,2)),(2,(2,2,2,2,2))):
 rows=[];bad=[]
 for D in range(7 if a==1 else 9,101):
  if math.gcd(a,D)!=1:continue
  d=D-4;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-3-len(label));vals=(1,2,B);cnt=tuple(h.count(i) for i in vals)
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

### `math-radio-four-slack-four2-small/probe_log.txt`

```text
1 paths (Fraction(132957065551401, 2621440000000000), 7, (('O', 'E', 'O', 'B', 'O', 'E', 'O'), ('O', 'E', 'O', 'E', 'O')), Fraction(1, 20), 1) 0.050719095440445325
1 pure 2 242144721/2048000000 9/10 2179302489/20480000000 0.10641125434570313
1 pure 3 1/8 6859/8000 6859/64000 0.107171875
1 pure 4 1/8 1629/2000 1629/16000 0.1018125
2 paths (Fraction(2716122910550049, 104857600000000000), 7, (('O', 'E', 'O'), ('O', 'B', 'E', 'O', 'E', 'O', 'E', 'O', 'E', 'O')), Fraction(1, 20), 1) 0.02590296659994172
2 pure 2 4946670729/81920000000 9/10 44520036561/819200000000 0.054345747755126954
2 pure 3 1/16 6859/8000 6859/128000 0.0535859375
2 pure 4 1/16 1629/2000 1629/32000 0.05090625
2 pure 5 3/32 2476099/3200000 7428297/102400000 0.072541962890625

```

### `math-radio-four-slack-four2-small/finite_log.txt`

```text
{'a': 1, 'cases': 94, 'min': (1.62, 8, '63504', 39200), 'bad': []}
{'a': 2, 'cases': 46, 'min': (1.2517068730086482, 11, '1981980000', 1583421840), 'bad': []}
[
  {
    "a": 1,
    "cases": 94,
    "min": [
      1.62,
      8,
      "63504",
      39200
    ],
    "bad": []
  },
  {
    "a": 2,
    "cases": 46,
    "min": [
      1.2517068730086482,
      11,
      "1981980000",
      1583421840
    ],
    "bad": []
  }
]

```


---

## Source near-extra5-functional-obstruction.md

# Extra-five near-inverse exceptional complements: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+4,s=D−2, top profile `{5,H,K,1^(D−5)}`, H+K=D both unit and >5, direct inverse H class fails on extra5. Primitive integral balanced residual, augmented cyclic quotient, positive dual, nonnegative relation atom columns supported on at most two rows. All such weighted functional graphs exceed earlier minimum-denominator sparse reference; smaller complements remain separate. No private target data.

## Positive class unifies all near exceptions

Failure means `5 H^(-1) modD=r∈{1,2,3,4}`. r1 gives H=5 excluded; so r2,3,4 and `r H=mD+5`, 1≤m<r. Since H unit and r<5, gcd(D,5)=1. K inverse class has extra residue r≤4, upper/parent safe. Strict matching automatic because both complements exceed5 and all pairs sum≤D. K/O strong affine rows. Extra E5 weak strict `[D+Σ(D−k)W]/5`, slopes≥1.

Let l=ceil(5/r), j0=H^(-1) modD, j=1−l j0 modD. Then fractional class j has upper differences δ_H=l, δ_K=−l, δ_E=lr−D, δ_O=−J, where J=D−(l j0 modD)>0. Since `5j0=tD+r` with 1≤t≤4, for D>lr we have J=`[(5−(lt mod5))D−lr]/5≥(D−lr)/5`. At D≥21 this implies J≥l and D−lr≥l. Ordinary rows never reject positive class; strong K slope1 on H child pays δ_H; E strict bound offsets δ_H since `(D−lr)K≥5l` (K≥6,D≥21). The finite verifier checks these exact inequalities for every admissible exception D≤51, including all smaller values (first D13). Thus only H can reject, forcing

`l B_H≥D+l W_K+(D−lr)W_E+J W_O`.

All slopes≥1. To retain K as unit, with no other children congruence B_H−W_K positive multiple D gives D+1. If any other deleted, after subtracting weights and retaining unit K cost≥`D/l+min((D−lr)/l,J/l)`; safe unary min of this and D+1. In particular normalized lower `(6−lr*s0)/(5l)` for D≥20, also valid H→O directly. H→E unary `(2D−lr)/l`. Leaf D. All h units, defect budget≤2; cut attached cycles with paid diagonal reduction, bare cycles at strong K/O, split branches, as before. Only pure weak H-E two-cycle remains: all its slopes≥1, determinant factor lower at unit weights H→E times E→H minus1. Remainder contains K/O and cuts to single path. No arithmetic comparison asserts modified graph feasible.

## Exact all-D comparison

Use s0=1/D, H normalized `(m+5s0)/r`, K complement, E5s0,O=s0. K→H=1+s0,K→E=1+r s0,K→O=1+(t+r s0)/5; H→K/O relaxed `(6−lr s0)/(5l)`, H→E `(2−lr s0)/l`, O usual, E strict. All factors positive affine on each m,t case, so exact corner s0=0,1/20 suffices. Scaled `2^(1−R) M` exact minima r2:45246201/1024000000, r3:13398021/204800000, r4:32641791/512000000; pure lower18239/120000,18081/80000,2697/12800. Thus all ratio to prior explicit R1 at least `(45246201/1024000000)[1+8/(2D−9)]^(D−6)`. Degree-five monotone binomial at D21 exceeds1.083. Exact finite count-state DP for all 47 exceptions through D51, actual J and K retaining cost, includes D13/16/17/19 tiny cases; all strict comparisons, closest path2.8759345 at D21, pure9.4497023 at D19. Hence entire declared near-inverse scope excluded, together with generic covers both complements>5. Smaller a≤5 still separate.

## Appendix: exact complete source and receipts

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

### `math-radio-four-slack-extra5-near/probe.py`

```python
import sys,math,itertools
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for r in (2,3,4):
 l=(5+r-1)//r;best=None;pure=None
 for m in range(1,r):
  for t in range(1,5):
   for R,bs in motifs('HKE'):
    for s in (F(0),F(1,20)):
     H={'H':(m+5*s)/r,'K':1-(m+5*s)/r,'O':s,'E':5*s}
     def c(i,j):
      if j=='0':return F(1)
      if i=='O':return 2-H[j]
      if i=='E':return (2-H[j])/5
      if i=='K':return {'O':1+(t+r*s)/5,'E':1+r*s,'H':1+s}[j]
      return (2-l*r*s)/l if j=='E' else (6-l*r*s)/(5*l)
     z=math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
     if best is None or z<best[0]:best=(z,m,t,R,bs,s)
   z=min(math.prod(c(i,j) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(1-R) for R,bs in motifs('K',1) for s in (F(0),F(1,20)) for H in ({'H':(m+5*s)/r,'K':1-(m+5*s)/r,'O':s,'E':5*s},))
   s=F(1,20);H={'H':(m+5*s)/r,'K':1-(m+5*s)/r,'O':s,'E':5*s};z*=c('H','E')*c('E','H')-s*s
   if pure is None or z<pure:pure=z
 print(r,l,best,float(best[0]),'pure',pure,float(pure))

```

### `math-radio-four-slack-extra5-near/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D in range(12,52):
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 for H in range(6,D-5):
  if math.gcd(H,D)!=1:continue
  r=(5*pow(H,-1,D))%D
  if r>=5:continue
  assert r in (2,3,4) and math.gcd(D,5)==1
  K=D-H;l=(5+r-1)//r;J=D-(l*pow(H,-1,D))%D;assert J>=l and D-l*r>=l and (D-l*r)*K>=5*l
  h=[H,K,5]+[1]*(D-5);vals=sorted(h[:3]+[1]);cnt=tuple(h.count(k) for k in vals)
  def c(i,k):
   if k is None:return F(D)
   if i==5:return F(2*D-k,5)
   if i==H:return min(F(D+1),F(D+min(D-l*r,J),l)) if k==K else F(2*D-l*r,l) if k==5 else F(D+J,l)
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
  z=dp(cnt,None,0,2);q=list(cnt);q[vals.index(H)]-=1;q[vals.index(5)]-=1;pure=(c(H,5)*c(5,H)-1)*dp(tuple(q),None,0,1)
  assert z>ref and pure>ref,(D,H,z/ref,pure/ref)
  out.append({'D':D,'H':H,'r':r,'l':l,'J':J,'path':str(z),'pure':str(pure),'ref':ref,'ratios':[float(z/ref),float(pure/ref)]})
print(json.dumps(out,indent=2));print('count',len(out),'min',min((r['ratios'][0],r['D']) for r in out),'pure',min((r['ratios'][1],r['D']) for r in out))

```

### `math-radio-four-slack-extra5-near/probe_log.txt`

```text
2 3 (Fraction(45246201, 1024000000), 1, 1, 5, (('O',), ('O', 'K', 'O', 'E', 'O', 'H', 'O')), Fraction(1, 20)) 0.0441857431640625 pure 18239/120000 0.15199166666666666
3 2 (Fraction(13398021, 204800000), 2, 1, 5, (('O',), ('O', 'K', 'O', 'E', 'O', 'H', 'O')), Fraction(1, 20)) 0.0654200244140625 pure 18081/80000 0.2260125
4 2 (Fraction(32641791, 512000000), 3, 1, 5, (('O',), ('O', 'K', 'O', 'E', 'O', 'H', 'O')), Fraction(1, 20)) 0.063753498046875 pure 2697/12800 0.210703125

```

### `math-radio-four-slack-extra5-near/finite_log.txt`

```text
[
  {
    "D": 13,
    "H": 6,
    "r": 3,
    "l": 2,
    "J": 4,
    "path": "15672439453125",
    "pure": "56443359375000",
    "ref": 4038456669390,
    "ratios": [
      3.8807992102320332,
      13.976467743932893
    ]
  },
  {
    "D": 16,
    "H": 7,
    "r": 3,
    "l": 2,
    "J": 2,
    "path": "20745148451937723648/5",
    "pure": "14322237565946838016",
    "ref": 1344207435860482752,
    "ratios": [
      3.0865992700982043,
      10.654782278286223
    ]
  },
  {
    "D": 17,
    "H": 11,
    "r": 2,
    "l": 3,
    "J": 9,
    "path": "1422377465497072988904/5",
    "pure": "4738462369875876580092/5",
    "ref": 80258178710937500000,
    "ratios": [
      3.544504718005102,
      11.808048590143558
    ]
  },
  {
    "D": 19,
    "H": 6,
    "r": 4,
    "l": 2,
    "J": 6,
    "path": "2649415785323389875086250",
    "pure": "10396949824223605721929375",
    "ref": 603409883869935121283040,
    "ratios": [
      4.390739787574429,
      17.230327348208746
    ]
  },
  {
    "D": 19,
    "H": 8,
    "r": 3,
    "l": 2,
    "J": 14,
    "path": "3777007143557024605922958",
    "pure": "9945425146143037702005585",
    "ref": 603409883869935121283040,
    "ratios": [
      6.259438641166106,
      16.482038846229393
    ]
  },
  {
    "D": 19,
    "H": 12,
    "r": 2,
    "l": 3,
    "J": 14,
    "path": "11958403088635652540189298/5",
    "pure": "28510218752276708079082677/5",
    "ref": 603409883869935121283040,
    "ratios": [
      3.9636086210391888,
      9.449702271838186
    ]
  },
  {
    "D": 21,
    "H": 13,
    "r": 2,
    "l": 3,
    "J": 3,
    "path": "74015634208369973414496498864/5",
    "pure": "315824082348633146180072329548/5",
    "ref": 5147240597729931934963767114,
    "ratios": [
      2.8759345052186918,
      12.271588100541477
    ]
  },
  {
    "D": 22,
    "H": 9,
    "r": 3,
    "l": 2,
    "J": 12,
    "path": "3230519081412100935442374793404",
    "pure": "7722339730486069333720686480936",
    "ref": 626811992201733425903320312500,
    "ratios": [
      5.153888441196877,
      12.320025504554655
    ]
  },
  {
    "D": 23,
    "H": 7,
    "r": 4,
    "l": 2,
    "J": 3,
    "path": "255113287787157486736816406250000",
    "pure": "947700393655857080185546875000000",
    "ref": 59306419771641918703452276487000,
    "ratios": [
      4.301613362760148,
      15.979726938583662
    ]
  },
  {
    "D": 23,
    "H": 14,
    "r": 2,
    "l": 3,
    "J": 8,
    "path": "203331902641838397114257812500000",
    "pure": "568181486011266166129760742187500",
    "ref": 59306419771641918703452276487000,
    "ratios": [
      3.4284973435382455,
      9.580438141419371
    ]
  },
  {
    "D": 23,
    "H": 17,
    "r": 3,
    "l": 2,
    "J": 8,
    "path": "310768083632323279913818359375000",
    "pure": "1256420976437689310852050781250000",
    "ref": 59306419771641918703452276487000,
    "ratios": [
      5.240041210191562,
      21.185244047364705
    ]
  },
  {
    "D": 26,
    "H": 19,
    "r": 3,
    "l": 2,
    "J": 4,
    "path": "475834111000048857429080998595780723820",
    "pure": "1813937307994125644381163321919673183532",
    "ref": 103600661252967419714656805543649556700,
    "ratios": [
      4.592964033677146,
      17.508935619290455
    ]
  },
  {
    "D": 27,
    "H": 8,
    "r": 4,
    "l": 2,
    "J": 20,
    "path": "94948709065172197743349355914298308046742",
    "pure": "267830630607880436708707190053148145903948",
    "ref": 14688317213203124696978416442871093750000,
    "ratios": [
      6.4642332873791775,
      18.234262422323724
    ]
  },
  {
    "D": 27,
    "H": 16,
    "r": 2,
    "l": 3,
    "J": 15,
    "path": "279091838456810977127123167257300392351772/5",
    "pure": "1049211407822285308295357012782019941422867/5",
    "ref": 14688317213203124696978416442871093750000,
    "ratios": [
      3.8001880597450497,
      14.286339171367619
    ]
  },
  {
    "D": 28,
    "H": 11,
    "r": 3,
    "l": 2,
    "J": 10,
    "path": "10399016416802617894543565995788574218750000",
    "pure": "44020737293539095558113114685058593750000000",
    "ref": 2566859897584415917292214989963252799780000,
    "ratios": [
      4.051259839537318,
      17.14964550070127
    ]
  },
  {
    "D": 29,
    "H": 17,
    "r": 2,
    "l": 3,
    "J": 22,
    "path": "6244824942136945712567094252109977092566558914/5",
    "pure": "16435620862891733782410929274528535535844055434/5",
    "ref": 259050721913993687565973902824030491715306150,
    "ratios": [
      4.8213144483807024,
      12.68911411746496
    ]
  },
  {
    "D": 29,
    "H": 21,
    "r": 3,
    "l": 2,
    "J": 22,
    "path": "1896967313863649913713809631537529387404339040",
    "pure": "5554623387544505098095414947513856669059863590",
    "ref": 259050721913993687565973902824030491715306150,
    "ratios": [
      7.322764051178571,
      21.44222315423105
    ]
  },
  {
    "D": 29,
    "H": 23,
    "r": 4,
    "l": 2,
    "J": 10,
    "path": "1471695289465878954321808708378251386225715258",
    "pure": "5922066559409151276731513963384212371345835224",
    "ref": 259050721913993687565973902824030491715306150,
    "ratios": [
      5.6811086207066825,
      22.86064487932719
    ]
  },
  {
    "D": 31,
    "H": 9,
    "r": 4,
    "l": 2,
    "J": 17,
    "path": "38871889868033397067232716597037283787600346953728",
    "pure": "94682745633421625148138023238964078392366817319584",
    "ref": 6560883844684519152114164549053962660660817534560,
    "ratios": [
      5.924794705750892,
      14.431400993348094
    ]
  },
  {
    "D": 31,
    "H": 12,
    "r": 3,
    "l": 2,
    "J": 5,
    "path": "29209859676739734021532808215906922747466954793560",
    "pure": "115293034371131538402638319487491442138531333332228",
    "ref": 6560883844684519152114164549053962660660817534560,
    "ratios": [
      4.45212266643082,
      17.57279005397106
    ]
  },
  {
    "D": 31,
    "H": 18,
    "r": 2,
    "l": 3,
    "J": 5,
    "path": "94766215060678458557410681210458082062780615579216/5",
    "pure": "262097331483820874534069141846417296522348362302710/3",
    "ref": 6560883844684519152114164549053962660660817534560,
    "ratios": [
      2.888824655460283,
      13.316159717117293
    ]
  },
  {
    "D": 32,
    "H": 23,
    "r": 3,
    "l": 2,
    "J": 18,
    "path": "6175295416881298738452443080692153290927766973056000",
    "pure": "15648499820299985700737927471014438007664177498356736",
    "ref": 962358004213139332730934046672477722167968750000000,
    "ratios": [
      6.416838006070782,
      16.260580523871464
    ]
  },
  {
    "D": 33,
    "H": 19,
    "r": 2,
    "l": 3,
    "J": 12,
    "path": "587695406823893903106237760007152479887008666992187500",
    "pure": "1754551636718413408800790880939962148666381835937500000",
    "ref": 153318965634297803004432181272785783403067518421922520,
    "ratios": [
      3.833155307254598,
      11.443800376943818
    ]
  },
  {
    "D": 33,
    "H": 26,
    "r": 4,
    "l": 2,
    "J": 5,
    "path": "759904680502989554021897703119528124332427978515625000",
    "pure": "2889502416884145023605668986701833026111125946044921875",
    "ref": 153318965634297803004432181272785783403067518421922520,
    "ratios": [
      4.956364513412796,
      18.846346927335105
    ]
  },
  {
    "D": 34,
    "H": 13,
    "r": 3,
    "l": 2,
    "J": 26,
    "path": "199395900977537185474829376924753553807809889203437506680",
    "pure": "601780421869143757964575146574706671401948764713077159800",
    "ref": 35749153441217731878487723678291200815665796146747596420,
    "ratios": [
      5.577639797971818,
      16.833417408293325
    ]
  },
  {
    "D": 37,
    "H": 14,
    "r": 3,
    "l": 2,
    "J": 21,
    "path": "1056758629577142602702596012058514743423140885635389190666366240",
    "pure": "2743245192512216088265682966647588380287011199887556638270771845",
    "ref": 153667087863463859524863183387603168016450479626655578613281250,
    "ratios": [
      6.876935355969606,
      17.85187206091679
    ]
  },
  {
    "D": 37,
    "H": 21,
    "r": 2,
    "l": 3,
    "J": 21,
    "path": "3450178787186419337353034463552480896787218633313841735082461412/5",
    "pure": "40960361630261032154606578285366419458987782757299083951002625502/15",
    "ref": 153667087863463859524863183387603168016450479626655578613281250,
    "ratios": [
      4.49045899828852,
      17.77017325777011
    ]
  },
  {
    "D": 37,
    "H": 29,
    "r": 4,
    "l": 2,
    "J": 28,
    "path": "1178202810321523912204358598890543599269119234117701602093731985",
    "pure": "3442503770995722149980464899322463849771935623388306369594694080",
    "ref": 153667087863463859524863183387603168016450479626655578613281250,
    "ratios": [
      7.6672423919973,
      22.402349252915187
    ]
  },
  {
    "D": 38,
    "H": 27,
    "r": 3,
    "l": 2,
    "J": 14,
    "path": "175106284088139993804007776834197329662856645882129669189453125000",
    "pure": "780676875349879409141714420306001898097747471183538436889648437500",
    "ref": 30553690819467760853662948137610425785236214033019465861072117900,
    "ratios": [
      5.73110087166845,
      25.550984329934337
    ]
  },
  {
    "D": 39,
    "H": 11,
    "r": 4,
    "l": 2,
    "J": 14,
    "path": "35166636034375778747321509104985862275454912853540928507345827346845",
    "pure": "151092190892784121664993174757421264152184062323989906138193345946600",
    "ref": 6588872799755393038991162953009396340815384261901284979341679082960,
    "ratios": [
      5.33727651195229,
      22.931417176302645
    ]
  },
  {
    "D": 39,
    "H": 22,
    "r": 2,
    "l": 3,
    "J": 30,
    "path": "148378593200608126855064488119012264239455122783830497153859083890504/5",
    "pure": "81709190838599287954872247942172580824334093109529846501791523618211",
    "ref": 6588872799755393038991162953009396340815384261901284979341679082960,
    "ratios": [
      4.503914332846631,
      12.40108791319096
    ]
  },
  {
    "D": 41,
    "H": 23,
    "r": 2,
    "l": 3,
    "J": 7,
    "path": "4170554110615929034037944019236083828114341506435547364132701250714805248/5",
    "pure": "19956643903671088483283951773954928325908392430208608812436135828151910272/5",
    "ref": 240261028945676183520607783990383065104421813908879558535223540517737886,
    "ratios": [
      3.4716858817406506,
      16.612468523293764
    ]
  },
  {
    "D": 41,
    "H": 29,
    "r": 3,
    "l": 2,
    "J": 7,
    "path": "1257885641906553487478482179432089434065921439280902798065546447883852992",
    "pure": "5173809865247506180755459453073646581990481117162349662669470472337026988",
    "ref": 240261028945676183520607783990383065104421813908879558535223540517737886,
    "ratios": [
      5.23549594133706,
      21.534120152366956
    ]
  },
  {
    "D": 41,
    "H": 32,
    "r": 4,
    "l": 2,
    "J": 23,
    "path": "1687557924390683740246187192450548799684126410209003386280045773625115200",
    "pure": "4271630996113918217498161330890451649200444975841539821521365864488572850",
    "ref": 240261028945676183520607783990383065104421813908879558535223540517737886,
    "ratios": [
      7.023852065381132,
      17.779125540495993
    ]
  },
  {
    "D": 43,
    "H": 12,
    "r": 4,
    "l": 2,
    "J": 7,
    "path": "59877213670234502548874139414840729253001330084218789124861359596252441406250",
    "pure": "239229955640840885715539179551680220113242059397437449661083519458770751953125",
    "ref": 12646984787384842416937690887832307718142307596039804880383723775303106924000,
    "ratios": [
      4.734505075862907,
      18.915967692114947
    ]
  },
  {
    "D": 43,
    "H": 16,
    "r": 3,
    "l": 2,
    "J": 16,
    "path": "70171248902838402097325676340201271667690560789857624331489205360412597656250",
    "pure": "318352455149786392081719130632800695075178936439510929631069302558898925781250",
    "ref": 12646984787384842416937690887832307718142307596039804880383723775303106924000,
    "ratios": [
      5.5484568126335585,
      25.172201951831056
    ]
  },
  {
    "D": 43,
    "H": 24,
    "r": 2,
    "l": 3,
    "J": 16,
    "path": "46029798074911683700224896228633974498513515557595837162807583808898925781250",
    "pure": "426406895598279730723971473537719140470100600654746929649263620376586914062500/3",
    "ref": 12646984787384842416937690887832307718142307596039804880383723775303106924000,
    "ratios": [
      3.6395867353952736,
      11.238697148420007
    ]
  },
  {
    "D": 44,
    "H": 31,
    "r": 3,
    "l": 2,
    "J": 34,
    "path": "20170981308011783045043785992006746224085737936352121953670990472844245480553840",
    "pure": "63203798122129435448258340768648468004588518212315100710318263913919487080609840",
    "ref": 2680669218446617151573665990514355724029142250796789478728026373680938492225760,
    "ratios": [
      7.524606605398475,
      23.57761923298933
    ]
  },
  {
    "D": 46,
    "H": 17,
    "r": 3,
    "l": 2,
    "J": 8,
    "path": "734649562433432381687300971229227910438481077362836915235084723220709343169398184460",
    "pure": "3065574717314816605065527509573815231212427211711591078388378227760490839398229461080",
    "ref": 182681193781140948440236129532532359666468320389059315086494689527453260956700821628,
    "ratios": [
      4.021484353302237,
      16.78100878291551
    ]
  },
  {
    "D": 47,
    "H": 13,
    "r": 4,
    "l": 2,
    "J": 36,
    "path": "268111379498475174333645558148888321706765926524066427153420055229559041785373685598094",
    "pure": "817975349717513291405711756654675968530232453892464624084763736583672232827242562264992",
    "ref": 32729705904609752939906526236562996169342840720773438295509549789130687713623046875000,
    "ratios": [
      8.191683123578374,
      24.991833171415912
    ]
  },
  {
    "D": 47,
    "H": 26,
    "r": 2,
    "l": 3,
    "J": 27,
    "path": "781932073209021344040274259737379597722991028245407805539369899671705414167009258768344/5",
    "pure": "636748463642564195701853232333024712403905614630895724712182700291127457716943350476621",
    "ref": 32729705904609752939906526236562996169342840720773438295509549789130687713623046875000,
    "ratios": [
      4.778118541535026,
      19.45475665129281
    ]
  },
  {
    "D": 47,
    "H": 33,
    "r": 3,
    "l": 2,
    "J": 27,
    "path": "235316432431467226823940846802184654217808808184495105023441746517657075091783608272800",
    "pure": "630062093701327805542237434179953110894908782052303832065290986287423206366930081744656",
    "ref": 32729705904609752939906526236562996169342840720773438295509549789130687713623046875000,
    "ratios": [
      7.189689791814613,
      19.25046609149604
    ]
  },
  {
    "D": 49,
    "H": 18,
    "r": 3,
    "l": 2,
    "J": 38,
    "path": "16700160726248450726211075008636062090271538293453929810793907749085557115712524550692837408",
    "pure": "53039345012119478578811118945282718749067804187142516636320339473326684423783602301044103555",
    "ref": 2084158824796026889792970501705781786569702473630892165091191734905105854923795694089978320,
    "ratios": [
      8.01290214908783,
      25.448801876848492
    ]
  },
  {
    "D": 49,
    "H": 27,
    "r": 2,
    "l": 3,
    "J": 38,
    "path": "54963373412034403057433780593147361067192478140611218764485747188544644278793818243547479948/5",
    "pure": "155309516793218525825509467559356478187017814580812908088397226552262496398751898700874581156/5",
    "ref": 2084158824796026889792970501705781786569702473630892165091191734905105854923795694089978320,
    "ratios": [
      5.27439394331318,
      14.903808188266881
    ]
  },
  {
    "D": 49,
    "H": 38,
    "r": 4,
    "l": 2,
    "J": 18,
    "path": "12765988247468767622440196761409297463236416291630648268828035250502901833645631747885390134",
    "pure": "56899302635143930335576288606670004458899831047691788770896306744274245134163621875267075157",
    "ref": 2084158824796026889792970501705781786569702473630892165091191734905105854923795694089978320,
    "ratios": [
      6.125247315889255,
      27.300847688857193
    ]
  },
  {
    "D": 51,
    "H": 14,
    "r": 4,
    "l": 2,
    "J": 29,
    "path": "1004172052360234576017983390319509531888229422487755575242213664822830628666640600527821096436800",
    "pure": "2630878908792680279529925471098358800534150331265931603230919935427509282714621790707244174467286",
    "ref": 161976916736551128157620952445030393588591381402587286550913715508754712111535447293932321618080,
    "ratios": [
      6.19947627471808,
      16.242307618879412
    ]
  },
  {
    "D": 51,
    "H": 28,
    "r": 2,
    "l": 3,
    "J": 9,
    "path": "494486109916068595938111789081081046314661836943358569488075329754253331730474555604480344688152",
    "pure": "12095262212373753516631871820639179380319269024424623884020341311032571115533291846480676607264814/5",
    "ref": 161976916736551128157620952445030393588591381402587286550913715508754712111535447293932321618080,
    "ratios": [
      3.0528183884394475,
      14.934550497767784
    ]
  }
]
count 47 min (2.8759345052186918, 21) pure (9.449702271838186, 19)

```

