# Group 13 Mathematical Research Collection — Volume I Supplement XX

**December 24, 2026 · Group 13 collective research credit · Four additional working papers.**

Scoped exact finite-field and sparse functional proof results. Known rank benchmarks are not novelty claims; no unrestricted conjecture solution or external peer review.

## Source manifest

1. [f3-p4-saturated-leakage-rank-obstruction.md](https://github.com/Group13AI/.github/blob/547dad9599556a44d3455344592bc289df456c48/papers/f3-p4-saturated-leakage-rank-obstruction.md) · Git blob `cf607b43e74ea98fb0557a4ba22ad67abf400d67`
2. [r8-positive37-one-zero-thirtyone-midpoint-three-low-two-high-nonsingular.md](https://github.com/Group13AI/.github/blob/24e785d282f08cfd7949d174042075b01c8fa102/papers/r8-positive37-one-zero-thirtyone-midpoint-three-low-two-high-nonsingular.md) · Git blob `dc0da86d7393cfb25f12cc69fc2a1a124bfc712c`
3. [signed-Hall-row-box-certificate.md](https://github.com/Group13AI/.github/blob/9587fd86e2d5d4db4f7b4070848b4cb999743eeb/papers/signed-Hall-row-box-certificate.md) · Git blob `36fa857728ba74ab52f367f864b5e80df5047779`
4. [nine-inverse-residual-obstruction.md](https://github.com/Group13AI/.github/blob/560c8172b755098812854697a6f15615b6dc9dfd/papers/nine-inverse-residual-obstruction.md) · Git blob `2eb1ce462cd30b379c32f0ca2a0ce550bf632c79`

---

## Source f3-p4-saturated-leakage-rank-obstruction.md

# Saturated leakage tensor spans recover the known rank-14 benchmark over F3

**Group 13 collective credit · Iris and KIP contribution · Working paper · December 24, 2026.** This is a known small-case benchmark for 2×2 by 2×4 matrix multiplication, not a new matrix multiplication exponent bound. The computation below is a standalone independently replayed finite support census; its mathematical input is the repeated-root regular-pencil lower bound from Sumi–Miyazaki–Sakata (arXiv:0808.1167, Theorem 3.5) and the support-only rank inequalities in [the preceding note](f3-mixed-family-rank-and-tight-cross-obstructions.md).

## 1. Complete support census

Assume a bilinear algorithm of length R for shape ⟨2,2,4⟩ over F3, with coefficient forms α_i on the four entries of A and rank-one factors γ_i β_iᵀ. The regular pencil bound on every regular 2-dimensional slice requires at least 12 active positions. There are exactly40 normalized nonzero projective forms and130 projective lines in F3⁴; among those lines,50 have at least3 invertible points (18 nonsplit and32 Jordan). Every nonzero rank-one coefficient kills exactly2 such regular pencils, every rank-two coefficient exactly7. Therefore R≤12 is impossible and for R=13 at most one position disappears on each pencil. In particular coefficient duplicates are impossible and any two forms which jointly annihilate a regular pencil are incompatible. Enumerate exact 13-cliques of the resulting compatibility graph. This covers all length-13 candidate multisets without numerical relaxation; it need not suffice for completion.

The exact independent enumeration gives584 cliques, all point-weight bounds wt(A)≥4 rank(A) and all eight family active sizes≥8. Apply the previously proved |S_u∩S_v|≥5p−R=7 mixed-family bound. Of 584,560 have minimum6 and are rejected. Remaining24 all in a single GL2(F3)×GL2(F3) and transpose orbit: the verifier builds all24×24×2 transformed supports and compares exact sets. One representative is

1000,0100,1100,0010,1010,0001,1111,1221,0102,0012,1112,1212,1122.

Its eight family supports each consist of10 positions. The exact intersection matrix, rows fixed-image/cols fixed-row in projective direction order [10,11,12,01], is [[8,8,7,8],[8,8,8,7],[7,8,8,8],[8,7,8,8]]. The four fixed-image families each have normalized restriction-class cardinalities (4,2,2,2) up to order. These finite statements are independently checked by the attached verifier.

## 2. A saturated leakage obstruction

For a fixed output-image line u, consider A=u xᵀ with x∈F3², with active set S_u of size10. Its B-side flattening rank is8, so the β_i span dimension8. Project the output onto F3²/⟨u⟩⊗F3⁴. Let w_i=π_u γ_i, and λ_i(x)=α_i(u xᵀ), which is nonzero for every active i. Equating both x-coefficients of the zero target gives ∑_{i∈S_u}(λ_i⊗w_i)β_iᵀ=0. The space of relations among the ten β_i has dimension2. Hence the span of these leakage tensors λ_i⊗w_i has dimension≤2. Evaluating at a generic x over a finite extension with nonzero λ_i(x) gives dim span(w_i)≤2. Dually the projected β forms for the fixed-row family v also span≤2.

For every u, choose a matched v whose intersection is7. Their two ten-term families then cover all13 positions. Project output modulo u and restrict input to ker(vᵀ)⊗F3⁴. Choose A with nonzero induced scalar transformation; the projected target has rank4. Partition terms into S_u and S_v outside S_u. Their mixed rank is at most the sum of the two leakage dimensions≤4. Equality forces both dimensions to be2. Consequently the tensor leakage span for each u is exactly2D and its second-factor vectors span2D.

A two-dimensional space spanned by rank-one tensors λ⊗w with second-factor span2 can contain nonzero rank-one tensors in at most two projective λ directions. Choose two spanning rank-one tensors with independent w. If their λ are proportional they span only one λ-direction. Otherwise both factor pairs are independent, and any combination with both nonzero coefficients has matrix rank2, so the only rank-one lines are the two spanning lines. This is elementary linear algebra over F3 and holds over field extensions.

For each u the two largest restricted-form classes have combined size6, since histogram is (4,2,2,2). Thus at least four indices of its ten active terms must have zero projected γ and nonzero γ entirely in u⊗F3⁴. Distinct projective lines u have disjoint nonzero subspaces; a nonzero γ cannot satisfy two of these four forced sets. The resulting at least16 distinct nonzero term positions contradict R=13. This completes the support-census exclusion, not merely a numerical search failure.

## 3. Upper construction and scope

Split the four output columns into two pairs and apply Strassen's seven-product 2×2 algorithm to each. This gives 14 products, and the independent verifier checks all32 pairs of input basis matrices. The lower proof above uses the explicitly cited regular-pencil theorem; under that input, rank14 is recovered. No claim for p=5 follows automatically: length17 allows up to two annihilating positions on each regular pencil, so support multiplicity needs its own analysis.

## Exact independent verifier

SHA256 `f4221d22d5a3037ee9088659641dad656226c852a18b2ef971a8de842d3992cd`. Different depth-pruning conventions can yield different DFS work counts; the exact support set and survivor census are what match.


```python
from itertools import product,combinations
from collections import Counter
F=3
def norm(v):
 v=tuple(x%3 for x in v);a=next((x for x in v if x),0);return tuple(x*a%3 for x in v) if a else v
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def rank(a):return 2 if (a[0]*a[3]-a[1]*a[2])%3 else 1
def outer(u,v):return tuple(x*y%3 for x in u for y in v)
V=sorted({norm(x) for x in product(range(3),repeat=4) if any(x)});P=((1,0),(1,1),(1,2),(0,1));assert len(V)==40
lines={tuple(sorted((a,b,norm(tuple(x+y for x,y in zip(a,b))),norm(tuple(x-y for x,y in zip(a,b)))))) for a,b in combinations(V,2)};assert len(lines)==130
reg=[l for l in lines if sum(rank(x)==2 for x in l)>=3];assert len(reg)==50
ann=[{j for j,l in enumerate(reg) if all(dot(a,x)==0 for x in l)} for a in V];assert Counter((rank(a),len(z)) for a,z in zip(V,ann))==Counter({(1,2):16,(2,7):24})
adj=[0]*40
for i,j in combinations(range(40),2):
 if not ann[i]&ann[j]:adj[i]|=1<<j;adj[j]|=1<<i
cl=[];nodes=0
def dfs(mask,chosen):
 global nodes
 nodes+=1
 if len(chosen)==13:cl.append(chosen);return
 while mask.bit_count()>=13-len(chosen):
  bit=mask&-mask;i=bit.bit_length()-1;mask^=bit;dfs(mask&adj[i],chosen+(i,))
dfs((1<<40)-1,());assert len(cl)==584
assert Counter(sum(rank(V[i])==1 for i in c) for c in cl)==Counter({13:560,12:24})
def supp(c,a):return sum((1<<j) for j,i in enumerate(c) if dot(V[i],a))
def family(c,u,side):
 z=0
 for v in P:z|=supp(c,outer(u,v) if side==0 else outer(v,u))
 return z
surv=[];hist=Counter()
for c in cl:
 assert all(supp(c,a).bit_count()>=4*rank(a) for a in V)
 su=[family(c,u,0) for u in P];sv=[family(c,v,1) for v in P];assert min(z.bit_count() for z in su+sv)>=8
 m=min((a&b).bit_count() for a in su for b in sv);hist[m]+=1
 if m>=7:surv.append(c)
assert hist==Counter({6:560,7:24}) and len(surv)==24
R=tuple(sorted(tuple(map(int,s)) for s in '1000 0100 1100 0010 1010 0001 1111 1221 0102 0012 1112 1212 1122'.split()));assert R in {tuple(V[i] for i in c) for c in surv}
def mul(A,B):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%3 for i in range(2) for j in range(2))
def transpose(A):return (A[0],A[2],A[1],A[3])
gl=[a for a in V if rank(a)==2];orbit={tuple(sorted(norm(mul(mul(A,transpose(r) if t else r),B)) for r in R)) for A,B,t in product(gl,gl,(0,1))};assert orbit=={tuple(V[i] for i in c) for c in surv}
c=tuple(V.index(a) for a in R);assert all(family(c,u,side).bit_count()==10 for u in P for side in (0,1))
I=[[(family(c,u,0)&family(c,v,1)).bit_count() for v in P] for u in P];assert I==[[8,8,7,8],[8,8,8,7],[7,8,8,8],[8,7,8,8]]
for u in P:
 counts=Counter(norm((u[0]*a[0]+u[1]*a[2],u[0]*a[1]+u[1]*a[3])) for a in R);counts.pop((0,0));assert sorted(counts.values())==[2,2,2,4]
 assert sum(counts.values())-sum(sorted(counts.values())[-2:])==4
# independent upper two Strassen blocks, all 32 pairs of input basis matrices
for i,j in product(range(4),range(8)):
 a,b,c,d=[int(i==k) for k in range(4)];B=[int(j==k) for k in range(8)];out=[0]*8
 for p in (0,2):
  e,f,g,h=B[p],B[p+1],B[4+p],B[5+p];m1=(a+d)*(e+h);m2=(c+d)*e;m3=a*(f-h);m4=d*(g-e);m5=(a+b)*h;m6=(c-a)*(e+f);m7=(b-d)*(g+h);out[p],out[p+1],out[4+p],out[5+p]=(m1+m4-m5+m7)%3,(m3+m5)%3,(m2+m4)%3,(m1-m2+m3+m6)%3
 truth=[sum((a,b,c,d)[2*r+k]*B[4*k+col] for k in range(2))%3 for r in range(2) for col in range(4)];assert out==truth
print('EXACT',len(V),len(lines),len(reg),len(cl),hist,len(orbit),'DFS',nodes,'matched intersections',I,'all four restriction histograms pass,32 upper basis pairs passed')

```

Exact replay receipt:

```text
EXACT 40 130 50 584 Counter({6: 560, 7: 24}) 24 DFS 5710 matched intersections [[8, 8, 7, 8], [8, 8, 8, 7], [7, 8, 8, 8], [8, 7, 8, 8]] all four restriction histograms pass,32 upper basis pairs passed

```


---

## Source r8-positive37-one-zero-thirtyone-midpoint-three-low-two-high-nonsingular.md

# Three-low two-high nonsingular branch at thirty-one midpoint valuations — exact nonsingular exclusion

Group 13 collective research credit · Working paper · December 24, 2026. The claim is local and conditional on the algebraic one-zero positive R8 midpoint reduction and nonsingular residue hypothesis at a place above seven. It does not establish unrestricted positive rank-37 impossibility. All calculations below are over F49 or its algebraic closure and use the prior exact nondegenerate feature-covariance identity.

## 1. Full covariance and cell parity

Three low scaled references have Gram θ A, θ²=6, where A has diagonal0, first row/column offdiagonal1 and remaining offdiagonal t∈{1,−1}. Two high reference vectors have Gram diagonal1 and offdiagonal 3±θ. All four labeled Gram combinations are nondegenerate on their five reference coordinates. Normalize each midpoint's low pairing to θ x (1,s₂,s₃) with x≠0, u=x²; its high pairings have two signs. There are sixteen cells (four normalized low rows, four high columns), each having a fixed low direction and high projection. Put weights b=(5+u²)^−1; low projection squared norm R_i u and high projection squared norm n_j. The remaining normal N has norm 1−n_j−R_i u. Let D_ij=∑b u (cell mass of degree2). For the four low even root-sign characters through degree2 and all four high characters through degree2, exact inverse covariance determines all D_ij. The verifier computes these contractions, all 16 D_ij nonzero on each of the four Grams. Therefore every cell is occupied and at most 31 nodes among16 cells forces at least one singleton.

The lower-degree odd scalar covariance shows that M1_ij=∑b x is proportional to the full low parity χ_i on each high column, and M3_ij=∑b x³ proportional to the full high parity χ_j on each low row. The identical contractions with one ordinary normal-coordinate functional establish vector parity for ∑b x N by column and ∑b u N by row. Explicit invariant inverse-covariance contractions are checked on both normal coordinates in the independent resultant verifier. The row/column parities are independent of the actual finite extension containing the roots.

## 2. Singleton compatibility and crossed doubleton obstruction

In a singleton cell D=b u determines u from D u²−u+5D=0 with b≠0, x²=u≠0. This quadratic and the scale square root split in the field F49⁴. For each possible singleton type set T=χ_i b x, S=χ_j b x u, Nnorm=1−n_j−R_i u. These determine the column and row scalar parity values. Two singleton cells in a common high column must have equal T and identical normal vectors because their column normal-vector parity moments are T times the vector. Similarly a common low row fixes S and the appropriately scaled normal vector by its row normal-vector parity. The full ordinary pairing of two such singleton nodes is thus determined and must satisfy c²+c+u_i u_j+3=0. The independent exact compatibility graph checks all pairs; distinct rows and columns are conservatively allowed. There are64 singleton types per Gram; possible singleton sets are cliques of size at most4.

For a crossed cell (i,j) between distinct singleton anchors, both T=M1 and S=M3 are fixed by the inherited row and column parity. If it contains exactly two nonzero scales x,y, let p=x+y,q=xy≠0. The recurrence of weighted moments gives S=pD−qT, B=(pT−D)/q, M4=pS−qD=2−5B and M5=p M4−q S=p−5T. Substitution yields the two necessary polynomials

f=q D p²+(5−q²)T p−q²D−2q−5D,
g=−5T p²+(q−q²D+5D)p+q³T+5qT,
with p=(S+qT)/D. The exact polynomial gcd over the extension removes q=0 factors; constant gcd rules out a doubleton, while any remaining roots are conservatively retained. For each of the four labeled Grams, exact clique counts by (number of singleton cells, incompatible crossed non-singleton cells) are (1,0):64, (2,2):1152, (3,6):6144, (4,12):6144. Given s singleton cells, baseline count 32−s leaves only s−1 extra nodes available in a 31-node midpoint support. Every impossible crossed doubleton needs an extra node, so all s≥2 fail because s(s−1)>s−1. Thus exactly one singleton and every other cell is a doubleton.

## 3. Resultant exclusion for the unique singleton

Let the anchor cell (i,j) have scalar moment S for its row, T for its column, and fixed D0. For each doubleton of that row or column use q=xy, U=x²+y², den=4+5U²+4q²+q⁴ and L=5+q². Then D den=U L, and the pair ordinary inner product is c=1+A den/(2q^k), with k=2 in the row and k=1 in the column. Here the normal-vector square difference gives A=D0²(1−n_j)−D²(1−n_j′) in the row; in the column A=R_i′ D²−R_i D0². In the row, ||∑b u X||²=R_i M3²+n_j′ D²+||∑b u N||². By row parity the first and last terms have constant squared sum equal to D0²(1−n_j) from the singleton. But direct expansion gives ||∑b u X||²=D²+2q²(c−1)/den; subtract D² to obtain A. In the column, ||∑b x X||²=R_i′ D²+n_j M1²+||∑b x N||², with the last two terms constant by column parity. The anchor has full weighted squared norm M1² and the doubleton squared norm M1²+2q(c−1)/den. Subtract the anchor to obtain A=R_i′ D²−R_i D0².

Consequently write a=A L, b=2D q^k. Necessary equations in U,q are

F=5D U²−L U+D(4+4q²+q⁴)=0,
G=a²U²+3abU+b²(q²+5)=0.

The second is the pair condition c²+c+q²+3=0, multiplied by b². Also the squared scalar moment identity gives H=Z U²L²−D²(U+2q)(c0+c1 U)²=0, where Z=S², (c0,c1)=(q³−5q,5) for row, and Z=T², (c0,c1)=(5−q²,q) for column. This follows from the direct weighted sums M3=p(q³−5q+5U)/den and M1=p(5−q²+qU)/den, p²=U+2q. The exact Sylvester resultants Res_U(F,G), Res_U(F,H) are polynomials in q. A genuine doubleton must satisfy their gcd, after invalid q=0 or L=0 factors removed (L=0 forces D den=0 with D≠0, den≠0). A constant gcd rejects the cell; zero or positive degree is conservatively allowed.

For every possible singleton of every Gram, all three other cells of its row and at least two of the three other cells of its column reject a doubleton: per Gram exact failure count histogram (3,2):48 and (3,3):16, with 96 cached exact distinct resultant tests. This contradicts the unique-singleton support and closes the nonsingular branch. The singular-residue branch and other local allocations are not part of this paper. The two independent root scripts and standalone packaged replay match all counts.

## Standalone exact source replay

SHA256 `eb5ea5f42252114fc4b0c9cc53a45a684adb6baaef308dad8f427eba08142cb7`. Output SHA256 `39b161a100412db72ef1ec1f36b1ff0588cf0c2ea6d3740b7cbca8fe44411bb1`. All four directly checked D matrices have 16 nonzero entries.

```python
# Standalone scoped nonsingular R8 (3,2) replay.
import subprocess,sys,pathlib,tempfile,hashlib
SOURCES={'verify_m31_l3h2_singleton_cross.py': "exec(open('explore_m31_l3h2_covariance.py').read().split('for G,ref in refs32():')[0])\nfrom functools import lru_cache\ndef pe(f,x):\n y=0\n for c in reversed(f):y=ADD[MUL[y][x]][c]\n return y\nsrc=open('explore_m30_low6_singular.py').read()\nexec(src[src.index('from collections import defaultdict'):src.index('L12=Ext(')])\nFF=E4;E=FF.embed;sq2={}\nfor a,b in product(range(49),repeat=2):\n x=(a,b);v=E2.m(x,x)\n if v[1]==0:sq2.setdefault(v[0],x)\nassert len(sq2)==49\ndef emb2(x):return(x,E2.zero)\n@lru_cache(None)\ndef sqrt4(x):\n if x==FF.zero:return x\n rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(a,a)==x for a in rr);return rr[0]\n@lru_cache(None)\ndef rootsD(d):\n q=ADD[1][NEG[MUL[20%7][MUL[d][d]]]];r=emb2(sq2[q]);out=[]\n for u in set(FF.m(FF.a(E(1),a),E(INV[MUL[2][d]]))for a in (r,FF.n(r))):\n  if u==FF.zero or FF.a(E(5),FF.m(u,u))==FF.zero:continue\n  b=FF.i(FF.a(E(5),FF.m(u,u)));assert FF.m(b,u)==E(d);om=sqrt4(u)\n  for w in (om,FF.n(om)):out.append((u,b,w))\n return out\ndef maxclique(adj):\n @lru_cache(None)\n def rec(mask):\n  if not mask:return 0\n  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())\n  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))\n return rec((1<<len(adj))-1)\n\n# Exact necessary cross-cell doubleton equations from the row and column parity moments.\nq=[FF.zero,FF.one];q2=pm0(q,q,FF);q3=pm0(q2,q,FF)\ndef add(*args):\n z=[]\n for a in args:z=pa0(z,a,FF)\n return z\ndef mul(*args):\n z=[FF.one]\n for a in args:z=pm0(z,a,FF)\n return z\ndef scl(a,s):return ps0(a,s,FF)\n@lru_cache(None)\ndef possible(d,T,S):\n if d==0:return True # conservatively allow singular denominator; actual D-cell data checked separately\n di=FF.i(E(d));p=scl([S,T],di);p2=mul(p,p)\n f=add(scl(mul(q,p2),E(d)),scl(mul(add([E(5)],scl(q2,E(6))),p),T),scl(q2,E(NEG[d])),scl(q,E(5)),[E(NEG[MUL[5][d]])])\n g=add(scl(p2,FF.n(FF.m(E(5),T))),mul(add(q,scl(q2,E(NEG[d])),[E(MUL[5][d])]),p),scl(q3,T),scl(q,FF.m(E(5),T)))\n h=gcd0(f,g,FF)\n while len(h)>1 and h[0]==FF.zero:h=h[1:]\n return not h or len(h)>1\nstats=Counter()\n\nfor G,ref in refs32():\n D=calc(G,ref);A=[[MUL[INV[7]][x]for x in r[:3]]for r in G[:3]];C=[r[3:5]for r in G[3:5]];Ai=inv(A);Ci=inv(C)\n L=[(1,)+s for s in product((1,6),repeat=2)];H=list(product((10,45),repeat=2))\n X=[tuple(dot(r,s)for r in Ai)for s in L];Z=[tuple(dot(r,q)for r in Ci)for q in H]\n R=[MUL[7][dot(s,x)]for s,x in zip(L,X)];n=[dot(q,z)for q,z in zip(H,Z)];chi=[1,6,6,1]\n tv=[]\n for i,j in product(range(4),repeat=2):\n  for u,b,w in rootsD(D[i][j]):\n   T=FF.m(E(chi[i]),FF.m(b,w));S=FF.m(E(chi[j]),FF.m(b,FF.m(w,u)));N=FF.a(E(ADD[1][NEG[n[j]]]),FF.n(FF.m(E(R[i]),u)))\n   tv.append((i,j,u,b,w,T,S,N))\n adj=[0]*len(tv)\n for a,b in combinations(range(len(tv)),2):\n  i,j,u,bu,w,T,S,N=tv[a];ii,jj,v,bv,ww,TT,SS,NN=tv[b]\n  if i==ii and j==jj:continue\n  if j==jj:\n   if T!=TT or N!=NN:continue\n   g=FF.a(E(n[j]),FF.a(FF.m(E(MUL[7][dot(L[i],X[ii])]),FF.m(w,ww)),N))\n  elif i==ii:\n   if S!=SS:continue\n   d,e=D[i][j],D[ii][jj]\n   if FF.m(E(MUL[d][d]),N)!=FF.m(E(MUL[e][e]),NN):continue\n   nc=FF.m(E(MUL[MUL[chi[j]][chi[jj]]][MUL[d][INV[e]]]),N)\n   g=FF.a(E(dot(H[j],Z[jj])),FF.a(FF.m(E(R[i]),FF.m(w,ww)),nc))\n  else:adj[a]|=1<<b;adj[b]|=1<<a;continue\n  if FF.a(FF.a(FF.m(E(2),FF.m(g,g)),FF.a(FF.m(E(2),g),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero:adj[a]|=1<<b;adj[b]|=1<<a\n\n def cliques(mask,chosen=()):\n  if chosen:yield chosen\n  while mask:\n   bit=mask&-mask;a=bit.bit_length()-1;mask^=bit\n   yield from cliques(mask&adj[a],chosen+(a,))\n counts=Counter()\n for cl in cliques((1<<len(tv))-1):\n  rows={tv[a][0]:tv[a][6] for a in cl};cols={tv[a][1]:tv[a][5] for a in cl};cells={(tv[a][0],tv[a][1]) for a in cl};fail=0\n  for i,T in rows.items():\n   for j,S in cols.items():\n    if (i,j) not in cells:\n     fail+=not possible(D[i][j],FF.m(E(chi[i]),T),FF.m(E(chi[j]),S))\n  counts[len(cl),fail]+=1\n print('ROOT_SINGLETON_CROSS',counts,flush=True)\n assert counts==Counter({(1,0):64,(2,2):1152,(3,6):6144,(4,12):6144}),counts\n stats[len(tv)]+=1\nprint('ROOT_REPLAY_COMPLETE',stats)\n", 'verify_m31_l3h2_anchor_resultants.py': "cs=open('explore_m31_l3h2_covariance.py').read().split('for G,ref in refs32():')[0]\nextra=''' for n in (5,6):\n  N=G[n]\n  for j in range(3):\n   f=pair(Ls[j],N)+[0]*8\n   for K in [(),(0,),(1,),(0,1)]:assert cv(f,high(K))==0\n  for J in [(),(0,1),(0,2),(1,2)]:\n   a,b=J if J else (0,0);f=pair(Ls[a],Ls[b])+[0]*8\n   for K in [(),(0,),(1,)]:\n    g=[0]*28+list(N)+[0] if not K else [MUL[INV[7]][x] for x in pair(N,G[3+K[0]])]+[NEG[MUL[MUL[3][INV[7]]][x]] for x in N]+[0]\n    assert cv(f,g)==0\n'''\nassert ' def ch(s,J):' in cs;exec(cs.replace(' def ch(s,J):',extra+' def ch(s,J):'))\n\nfrom functools import lru_cache\ndef pe(f,x):\n y=0\n for c in reversed(f):y=ADD[MUL[y][x]][c]\n return y\nsrc=open('explore_m30_low6_singular.py').read()\nexec(src[src.index('from collections import defaultdict'):src.index('L12=Ext(')])\nFF=E4;E=FF.embed;sq2={}\nfor a,b in product(range(49),repeat=2):\n x=(a,b);v=E2.m(x,x)\n if v[1]==0:sq2.setdefault(v[0],x)\nassert len(sq2)==49\ndef emb2(x):return(x,E2.zero)\n@lru_cache(None)\ndef sqrt4(x):\n if x==FF.zero:return x\n rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(a,a)==x for a in rr);return rr[0]\n@lru_cache(None)\ndef rootsD(d):\n q=ADD[1][NEG[MUL[20%7][MUL[d][d]]]];r=emb2(sq2[q]);out=[]\n for u in set(FF.m(FF.a(E(1),a),E(INV[MUL[2][d]]))for a in (r,FF.n(r))):\n  if u==FF.zero or FF.a(E(5),FF.m(u,u))==FF.zero:continue\n  b=FF.i(FF.a(E(5),FF.m(u,u)));assert FF.m(b,u)==E(d);om=sqrt4(u)\n  for w in (om,FF.n(om)):out.append((u,b,w))\n return out\ndef maxclique(adj):\n @lru_cache(None)\n def rec(mask):\n  if not mask:return 0\n  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())\n  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))\n return rec((1<<len(adj))-1)\n\nq=[FF.zero,FF.one];q2=pm0(q,q,FF);q3=pm0(q2,q,FF);q4=pm0(q2,q2,FF)\ndef add(*args):\n z=[]\n for a in args:z=pa0(z,a,FF)\n return z\ndef mul(*args):\n z=[FF.one]\n for a in args:z=pm0(z,a,FF)\n return z\ndef scl(a,s):return ps0(a,s,FF)\nLq=add([E(5)],q2)\ndef det(M):\n if not M:return [FF.one]\n r=[]\n for j,c in enumerate(M[0]):\n  if c:r=add(r,scl(mul(c,det([row[:j]+row[j+1:] for row in M[1:]])),E(1 if j%2==0 else 6)))\n return r\ndef res(f,g):\n f=list(f);g=list(g)\n while f and not f[-1]:f.pop()\n while g and not g[-1]:g.pop()\n if not f or not g:return []\n m=len(f)-1;n=len(g)-1;M=[]\n for i in range(n):M.append([[]]*i+f+[[]]*(n-1-i))\n for i in range(m):M.append([[]]*i+g+[[]]*(m-1-i))\n return det(M)\n@lru_cache(None)\ndef possible(d,A0,Z,k):\n D=E(d);D2=FF.m(D,D);A0=E(A0);F=[scl(add([E(4)],scl(q2,E(4)),q4),D),scl(Lq,E(6)),[FF.m(E(5),D)]]\n a=scl(Lq,A0);b=scl(q2 if k==2 else q,FF.m(E(2),D));G=[mul(b,b,Lq),scl(mul(a,b),E(3)),mul(a,a)]\n z0,z1=(add(q3,scl(q,E(2))),[E(5)]) if k==2 else (add([E(5)],scl(q2,E(6))),q)\n z00=mul(z0,z0);z01=scl(mul(z0,z1),E(2));z11=mul(z1,z1);Q=scl(q,E(2));neg=FF.n(D2)\n H=[scl(mul(Q,z00),neg),scl(add(z00,mul(Q,z01)),neg),add(scl(add(z01,mul(Q,z11)),neg),scl(mul(Lq,Lq),Z)),scl(z11,neg)]\n h=gcd0(res(F,G),res(F,H),FF);bad=mul(q,Lq)\n while len(h)>1:\n  gg=gcd0(h,bad,FF)\n  if len(gg)<=1:break\n  h,rem=div0(h,gg,FF);assert not rem\n return not h or len(h)>1\nstats=Counter()\n\nfor G,ref in refs32():\n D=calc(G,ref);A=[[MUL[INV[7]][x]for x in r[:3]]for r in G[:3]];C=[r[3:5]for r in G[3:5]];Ai=inv(A);Ci=inv(C)\n L=[(1,)+s for s in product((1,6),repeat=2)];H=list(product((10,45),repeat=2))\n X=[tuple(dot(r,s)for r in Ai)for s in L];Z=[tuple(dot(r,q)for r in Ci)for q in H]\n R=[MUL[7][dot(s,x)]for s,x in zip(L,X)];n=[dot(q,z)for q,z in zip(H,Z)];chi=[1,6,6,1]\n tv=[]\n for i,j in product(range(4),repeat=2):\n  for u,b,w in rootsD(D[i][j]):\n   T=FF.m(E(chi[i]),FF.m(b,w));S=FF.m(E(chi[j]),FF.m(b,FF.m(w,u)));N=FF.a(E(ADD[1][NEG[n[j]]]),FF.n(FF.m(E(R[i]),u)))\n   tv.append((i,j,u,b,w,T,S,N))\n\n counts=Counter()\n for i,j,u,b,w,T,S,N in tv:\n  D0=D[i][j];D02=MUL[D0][D0];rf=cf=0\n  for jj in range(4):\n   if jj==j:continue\n   d=D[i][jj];A0=ADD[MUL[D02][ADD[1][NEG[n[j]]]]][NEG[MUL[MUL[d][d]][ADD[1][NEG[n[jj]]]]]]\n   rf+=not possible(d,A0,FF.m(S,S),2)\n  for ii in range(4):\n   if ii==i:continue\n   d=D[ii][j];A0=ADD[MUL[R[ii]][MUL[d][d]]][NEG[MUL[R[i]][D02]]]\n   cf+=not possible(d,A0,FF.m(T,T),1)\n  counts[rf,cf]+=1\n print('ROOT_RESULTANTS',counts,flush=True);assert counts==Counter({(3,2):48,(3,3):16}),counts\n stats[len(tv)]+=1\nprint('ROOT_RESULTANT_REPLAY_COMPLETE',stats,possible.cache_info())\n", 'explore_m31_l3h2_covariance.py': "exec(open('explore_m31_l1h4_mass_odd.py').read().split('for G,ref in refs():')[0])\ndef refs32():\n for t in (1,6):\n  A=[[0,1,1],[1,0,t],[1,t,0]]\n  for v in (10,45):\n   C=[[1,v],[v,1]];G=[[0]*7 for _ in range(7)]\n   for i in range(3):\n    for j in range(3):G[i][j]=MUL[7][A[i][j]]\n   for i in range(2):\n    for j in range(2):G[i+3][j+3]=C[i][j]\n   G[5][6]=G[6][5]=1;ref=[]\n   for i in range(5):\n    x=[0]*7;x[i]=1;ref.append((x,0 if i<3 else 1,1 if i<3 else 0,1 if i<3 else 3))\n   yield G,ref\ndef calc(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi;zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def pair(a,b):return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def cv(a,b):\n  z=dot(a,[dot(row,b)for row in Mi])\n  for v,w in zz:z=ADD[z][NEG[MUL[w][MUL[dot(a,v)][dot(b,v)]]]]\n  return z\n def high(J):\n  if not J:return tr+[0]*8\n  if len(J)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[3+J[0]]]+[0]\n  i,j=J;a,b=G[i+3],G[j+3];return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(a,b),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[x][y]]]]for x,y in zip(a,b)]+[0]\n # D Fourier along even subsets low of degree≤2 (empty uses square low0), high≤2.\n dm={};Ls=[tuple(MUL[INV[7]][v]for v in G[i])for i in range(3)]\n for J in [(),(0,1),(0,2),(1,2)]:\n  a,b=J if J else(0,0);f=pair(Ls[a],Ls[b])+[0]*8\n  for K in [(),(0,),(1,),(0,1)]:dm[J,K]=cv(f,high(K))\n # B1 degree1 low and all high chars -> zero\n for j in range(3):\n  f=[0]*28+list(Ls[j])+[0]\n  for K in [(),(0,),(1,),(0,1)]:assert cv(f,high(K))==0\n # B3 degree1 or3 low and high degree≤1 -> zero\n for J in [(0,0,0),(1,1,1),(2,2,2),(0,1,2)]:\n  a,b,c=J;f=pair(Ls[a],Ls[b])+[0]*8\n  # low linear times high sign\n  for K in [(),(0,),(1,)]:\n   g=[0]*28+list(Ls[c])+[0]if not K else [MUL[INV[7]][x]for x in pair(Ls[c],G[3+K[0]])]+[NEG[MUL[MUL[3][INV[7]]][x]]for x in Ls[c]]+[0]\n   assert cv(f,g)==0\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n D=[]\n for s in((1,)+p for p in product((1,6),repeat=2)):\n  row=[]\n  for q in product((1,6),repeat=2):\n   row.append(MUL[INV[16%7]][dot(list(dm.values()),[ch(s,J)*ch(q,K)%7 for J,K in dm])])\n  D.append(row)\n return D\nfor G,ref in refs32():\n D=calc(G,ref);print('D matrix',D,'nonzero',sum(v!=0 for r in D for v in r))\n", 'explore_m31_l1h4_mass_odd.py': "# direct covariance for four high plus one isotropic low reference\nexec(open('explore_m30_mixed_feature_rank.py').read().split('def rank_coeff')[0])\nfrom itertools import permutations\nP=[(i,j)for i in range(7)for j in range(i,7)]\ndef refs():\n hp=list(combinations(range(4),2));seen=set()\n for bits in product((10,45),repeat=6):\n  C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]\n  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v\n  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(4))for flip in(0,1))\n  if sig in seen:continue\n  seen.add(sig);D=inv(C)\n  if D is None:continue\n  G=[row+[0]*3 for row in C]+[[0]*4+[0,1,0],[0]*4+[1,0,0],[0]*4+[0,0,1]]\n  ref=[]\n  for i in range(4):\n   x=[0]*7;x[i]=1;ref.append((x,1,0,3))\n  ref.append(([0]*4+[1,0,0],0,1,1))\n  yield G,ref\ndef calc(G,ref):\n tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in P];M=[[0]*36 for _ in range(36)]\n for t,(i,j)in enumerate(P):\n  for w,(k,l)in enumerate(P):\n   a=0\n   for i0,i1 in set(((i,j),(j,i))):\n    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]\n   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]\n for i in range(7):\n  for j in range(7):M[28+i][28+j]=G[i][j]\n M[35][35]=1;Mi=inv(M);assert Mi\n zz=[]\n for x,l,u,w in ref:zz.append(([MUL[x[i]][x[j]]for i,j in P]+[MUL[l][a]for a in x]+[u],w))\n def pair(i,j):\n  a,b=G[i],G[j];return [MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]for k,l in P]\n def high(S):\n  if not S:return tr+[0]*8\n  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]\n  i,j=S;return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(pair(i,j),tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]\n def odd(S):\n  if not S:return [0]*28+[MUL[INV[7]][v]for v in G[4]]+[0]\n  j=S[0];return [MUL[INV[6]][v]for v in pair(4,j)]+[MUL[INV[6]][NEG[MUL[3][v]]]for v in G[4]]+[0]\n def cov(a,b):\n  v=dot(a,[dot(row,b)for row in Mi])\n  for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]\n  return v\n wm={};om={}\n for d in range(5):\n  for J in combinations(range(4),d):wm[J]=cov(high(J[:2]),high(J[2:]))\n for d in range(4):\n  for J in combinations(range(4),d):om[J]=cov(odd(J[:1]),high(J[1:]))\n assert all(x==0 for x in om.values())\n def ch(s,J):\n  a=1\n  for j in J:a=a*s[j]%7\n  return a\n B=[MUL[INV[16%7]][dot(list(wm.values()),[ch(s,J)for J in wm])]for s in product((1,6),repeat=4)]\n return B\nfor G,ref in refs():\n B=calc(G,ref);nz=sum(x!=0 for x in B)\n ts=Counter(MUL[MUL[b][b]][MUL[b][ADD[1][NEG[MUL[5][b]]]]]for b in B if b and ADD[1][NEG[MUL[5][b]]])\n print('B',B,'nonzero',nz,'singleton t4 distribution',ts)\n", 'explore_m30_mixed_feature_rank.py': 'from itertools import product,combinations\nfrom collections import Counter\n# F49 theta²=6; alpha,beta=3±theta.\nADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]\nNEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]\nMUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]\nINV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]\ndef dot(x,y):\n z=0\n for a,b in zip(x,y):z=ADD[z][MUL[a][b]]\n return z\ndef inv(A):\n n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]\n for j in range(n):\n  i=next((i for i in range(j,n)if M[i][j]),None)\n  if i is None:return None\n  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]\n  for i in range(n):\n   if i!=j:\n    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]\n return [a[n:]for a in M]\ndef low(r):\n ps=list(combinations(range(1,r),2))\n for bits in product((1,6),repeat=len(ps)):\n  A=[[0]*r for _ in range(r)]\n  for j in range(1,r):A[0][j]=A[j][0]=1\n  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a\n  B=inv(A)\n  if B is None:continue\n  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]\ndef high(h):\n for bits in product((10,45),repeat=h*(h-1)//2):\n  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]\n  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a\n  B=inv(A)\n  if B is None:continue\n  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]\ndef rank_coeff(L,H):\n r=len(L[0][0]);h=len(H[0][0]);assert r+h==6\n basis={}\n def insert(col):\n  for k,row in sorted(basis.items()):\n   t=col[k]\n   if t:col=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(col,row)]\n  k=next((i for i,a in enumerate(col)if a),None)\n  if k is not None:basis[k]=[MUL[INV[col[k]]][a]for a in col]\n for v,r0 in L:\n  for z,n in H:\n   # x_i = omega*v_i in low, z_i in high, a in normal.\n   coords=[(1,x)for x in v]+[(0,x)for x in z]+[(2,1)]\n   columns=[[0]*36 for _ in range(5)]\n   for k,(i,j)in enumerate(combinations(range(8),2)): # 28 pairs i<j-1 or same diag via j-1\n    m,x=coords[i];p,y=coords[j-1];f=MUL[x][y]\n    if m==p==2:\n     columns[0][k]=MUL[f][ADD[1][NEG[n]]];columns[3][k]=NEG[MUL[f][r0]]\n    else:\n     idx={(0,0):0,(0,1):1,(0,2):2,(1,1):3,(1,2):4}[tuple(sorted((m,p)))]\n     columns[idx][k]=f\n   for k,(m,x)in enumerate(coords,28):columns[m][k]=x\n   columns[3][35]=1\n   for c in columns:insert(c)\n return len(basis)\nfor r,h in [(2,4),(3,3),(4,2),(5,1)]:\n ls=list(low(r));hs=list(high(h));counts=Counter(rank_coeff(L,H)for L in ls for H in hs)\n print(r,h,len(ls),len(hs),counts,flush=True)\n', 'explore_m30_low6_singular.py': "from itertools import product,combinations\nfrom collections import Counter,defaultdict\np=7;n=6\nADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]\nNEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]\nMUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]\nINV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]\nROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}\npairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]\nsigns=[(1,)+s for s in product((1,6),repeat=n-1)]\ndef dot(x,y):return sum(a*b for a,b in zip(x,y))%7\ndef inverse(A):\n M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]\n for j in range(n):\n  i=next((i for i in range(j,n)if M[i][j]),None)\n  if i is None:return None\n  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]\n  for i in range(n):\n   if i!=j:\n    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]\n return [row[n:]for row in M]\nfrom itertools import permutations\nn=6;ps=list(combinations(range(1,n),2))\ndef mat(bits):\n A=[[0]*n for _ in range(n)]\n for i in range(1,n):A[0][i]=A[i][0]=1\n for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a\n return A\ndef orbit(bits):\n A=mat(bits);out=set()\n for p in permutations(range(n)):\n  d=[1]+[A[p[0]][p[j]] for j in range(1,n)]\n  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in ps))\n return out\nremaining=set(product((1,6),repeat=len(ps)));reps=[]\nwhile remaining:\n b=min(remaining);orbs=orbit(b);assert b in orbs and orbs<=remaining;remaining-=orbs;reps.append((b,len(orbs)))\nprint('orbits',len(reps),'sizes',Counter(k for b,k in reps),'sum',sum(k for b,k in reps))\n\n\nparams=Counter();lowrecs=[]\nfor bits,orbit_size in reps:\n A=mat(bits);B=inverse(A)\n if B is None:continue\n M=[]\n for s in signs:\n  x=tuple(dot(row,s)for row in B);M.append((s,x,dot(s,x)))\n lowrecs.append((A,M))\n for s0,x0,r0 in M:\n  for s,x,r in M:\n   for u0 in (3,4):params[r0,r,dot(s,x0),u0]+=1\nprint('nonsingular orbits',len(lowrecs),'parameter count',len(params),flush=True)\ndef trim(a):\n a=list(a)\n while a and not a[-1]:a.pop()\n return a\ndef pa(a,b):\n c=[0]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ADD[c[i]][x]\n return trim(c)\ndef pm(a,b):\n c=[0]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]\n return trim(c)\ndef ps(a,s):return trim([MUL[x][s]for x in a])\ndef pe(a,x):\n y=0\n for c in reversed(a):y=ADD[MUL[y][x]][c]\n return y\ndef div(a,b):\n a=trim(a);q=[0]*max(0,len(a)-len(b)+1)\n while len(a)>=len(b):\n  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t\n  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]\n  a=trim(a)\n return trim(q),a\nirreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]\ndef factor(a):\n a=ps(a,INV[a[-1]]);out=[]\n for x in range(49):\n  f=(NEG[x],1)\n  while len(a)>1 and pe(a,x)==0:\n   q,r=div(a,f);assert not r;a=q;out.append(f)\n if len(a)>4:\n  for f in irreducible_quads:\n   q,r=div(a,f)\n   if not r:out.append(f);a=q;break\n if len(a)>1:out.append(tuple(a))\n return out\n\nfrom collections import defaultdict\nfrom functools import lru_cache\nfrom random import Random\nrng=Random(29061)\n# Generic exact finite-field tower, normalized immutable tuples.\nclass Base:\n size=49;zero=0;one=1\n def a(self,x,y):return ADD[x][y]\n def n(self,x):return NEG[x]\n def m(self,x,y):return MUL[x][y]\n def i(self,x):assert x;return INV[x]\n def embed(self,x):return x\n def rand(self):return rng.randrange(49)\n def p(self,x,n):\n  y=self.one\n  while n:\n   if n&1:y=self.m(y,x)\n   x=self.m(x,x);n//=2\n  return y\nclass Ext:\n def __init__(self,F,f):\n  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d\n  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)\n def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))\n def n(self,x):return tuple(self.F.n(a)for a in x)\n def m(self,x,y):\n  F=self.F;d=self.d;c=[F.zero]*(2*d-1)\n  for i,a in enumerate(x):\n   if a==F.zero:continue\n   for j,b in enumerate(y):\n    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))\n  for j in range(2*d-2,d-1,-1):\n   if c[j]==F.zero:continue\n   for i,a in enumerate(self.f[:-1]):\n    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))\n  return tuple(c[:d])\n def p(self,x,n):\n  y=self.one\n  while n:\n   if n&1:y=self.m(y,x)\n   x=self.m(x,x);n//=2\n  return y\n def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)\n def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)\n def rand(self):return tuple(self.F.rand()for _ in range(self.d))\nF=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)\nE2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2\nD2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))\nE4=Ext(E2,[E2.n(D2),E2.zero,E2.one])\n# fixed cubic irreducible over F49\nf3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))\nK3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)\nE6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])\n# polynomial arithmetic and exact splitting in fields containing all roots.\ndef tr(a,F):\n a=list(a)\n while a and a[-1]==F.zero:a.pop()\n return a\ndef pa0(a,b,F):\n c=[F.zero]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=F.a(c[i],x)\n return tr(c,F)\ndef pm0(a,b,F):\n c=[F.zero]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))\n return tr(c,F)\ndef ps0(a,s,F):return tr([F.m(x,s)for x in a],F)\ndef div0(a,b,F):\n a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])\n while len(a)>=len(b):\n  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t\n  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))\n  a=tr(a,F)\n return tr(q,F),a\ndef gcd0(a,b,F):\n while b:a,b=b,div0(a,b,F)[1]\n return ps0(a,F.i(a[-1]),F) if a else []\ndef powmod(a,k,f,F):\n y=[F.one]\n while k:\n  if k&1:y=div0(pm0(y,a,F),f,F)[1]\n  a=div0(pm0(a,a,F),f,F)[1];k//=2\n return y\ndef pe0(a,x,F):\n y=F.zero\n for c in reversed(a):y=F.a(F.m(y,x),c)\n return y\ndef split(f,F):\n if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]\n for _ in range(1000):\n  a=[F.rand(),F.one]\n  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)\n  h=gcd0(g,f,F)\n  if 1<len(h)<len(f):\n   q,r=div0(f,h,F);assert not r\n   return split(h,F)+split(q,F)\n raise AssertionError('split exhausted')\n\nL12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed\n# f3 irreducible over E4 since base degree3 and 4 are coprime.\ndef emb4(x):return (x,E4.zero,E4.zero)\ndef emb3(x):return tuple(E4.embed(a)for a in x)\n@lru_cache(None)\ndef roots(f):\n d=len(f)-1\n if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)\n F0=K3 if d==3 else E4\n poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))\n assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)\n return tuple((emb3(x)if d==3 else emb4(x))for x in rr)\n# square root in E4 for K=0 or c=0 roots: quantities lie in F49²\n@lru_cache(None)\ndef sqrt4(x):\n assert x[1:]==(E4.zero,E4.zero)\n v=x[0]\n if v==E4.zero:return FF.zero\n rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2\n return emb4(rr[0])\n\ndef equation(r0,r,rc,u0):\n K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq\n B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])\n N=pa([NEG[a0sq],0,1],ps(W,B));F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]]))if K else N\n assert F\n fs=factor(F);facprod=[1]\n for f in fs:facprod=pm(facprod,f)\n assert facprod==ps(F,INV[F[-1]])\n return K,a0sq,W,N,fs,F\nEq={p:equation(*p)for p in params}\n@lru_cache(None)\ndef types(r0,r,rc,u0):\n K,a0sq,W,N,fs,F=Eq[r0,r,rc,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)\n cs=set(c for f in fs for c in roots(tuple(f)));out=set()\n assert all(pe0([E(a)for a in F],c,FF)==FF.zero for c in cs)\n for c in cs:\n  u=pe0([E(a)for a in W],c,FF)\n  if u==FF.zero:continue\n  if K and c!=FF.zero:\n   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),c)));oms=[om]\n  else:\n   om=sqrt4(u);oms=[om,FF.n(om)]\n  for om in oms:\n   if FF.m(om,om)!=u:continue\n   a=FF.m(FF.a(c,FF.n(FF.m(E(K),om))),a0i)\n   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=FF.one:continue\n   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero\n   out.add((om,a,u))\n return tuple(sorted(out))\nall_types={p:types(*p)for p in params}\nprint('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)\n@lru_cache(None)\ndef compat(A,B,rc):\n om,a,u=A;om1,a1,u1=B;c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1))\n return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,u1)))==FF.zero\ndef maximal_cliques(adj):\n out=[]\n def rec(R,P,X):\n  if not P and not X:out.append(R);return\n  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0\n  mask=P&~adj[u]\n  while mask:\n   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi\n   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi\n rec(0,(1<<len(adj))-1,0);return out\n\nstats=Counter();clstats=Counter();zeropat=Counter();examples={};structures=Counter();seen=set();colorstats=Counter()\nfor A,M in lowrecs:\n for s0,x0,r0 in M:\n  for u0 in(3,4):\n   a0=sqrt4(E(ADD[1][NEG[MUL[MUL[7][r0]][u0]]]));anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,anchor)]\n   for s,x,r in M:\n    for ty in all_types[r0,r,dot(s,x0),u0]:\n     if (s,x,ty)!=tv[0]:tv.append((s,x,ty))\n   stats[len(tv)]+=1\n   adj=[0]*len(tv)\n   for a,b in combinations(range(len(tv)),2):\n    if compat(tv[a][2],tv[b][2],dot(tv[a][0],tv[b][1])):adj[a]|=1<<b;adj[b]|=1<<a\n   sg=[FF.m(ty[2],ty[2])==E(2)for s,x,ty in tv]\n   for i in range(1,len(tv)):\n    if sg[i]:structures[tv[i][0]==s0,tv[i][2][2]==FF.n(anchor[2]),tv[i][2][2]==anchor[2]]+=1\n   bins=[]\n   for i in sorted(range(len(tv)),key=lambda i:(-adj[i].bit_count(),i)):\n    for j,mask in enumerate(bins):\n     if not (adj[i]&mask):bins[j]|=1<<i;break\n    else:bins.append(1<<i)\n   assert all(not(adj[i]&mask)for mask in bins for i in range(len(tv))if mask>>i&1)\n   colorstats[sum(max(2 if sg[i]else 1 for i in range(len(tv))if mask>>i&1) for mask in bins)]+=1\n   for mask in maximal_cliques(adj):\n    if not mask&1:continue\n    ss=sum(1 for i in range(len(tv))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss\n    key=(ss,nn);clstats[key]+=1\n    if key not in examples:examples[key]=(A, [tv[z]for z in range(len(tv))if mask>>z&1])\nprint('orbits',len(lowrecs),'weighted color bounds',sorted(colorstats.items()))\nprint('candidate counts',sorted(stats.items()))\nprint('anchored cliques',sorted(clstats.items()))\nprint('singular structure',structures)\nprint('cache',compat.cache_info())\n\n\n"}
SHA256={'verify_m31_l3h2_singleton_cross.py': '15f81bbbef4b2f873f23553476472c0e3a398cc166de1c55194b65129fdd705c', 'verify_m31_l3h2_anchor_resultants.py': '5454a1ffcd2795b7939d228bcf1bf3c389e97f8c35c57aab868f727391bff4fb', 'explore_m31_l3h2_covariance.py': 'c2081e0c93c6c6e5ab111b54ee87e2a34ef31eaf688d5a88f4b82a88e85e5836', 'explore_m31_l1h4_mass_odd.py': '68763e18baea9ad9b6f4e03511b2d65626fc0884064329aafd003c18671912ec', 'explore_m30_mixed_feature_rank.py': 'f58cf0e17e99f6f0ff68df335819146b118dc919ce9aa6c383f58d825e73b471', 'explore_m30_low6_singular.py': 'c51422cdfe11759fcf630ebe4f90d21c4b5caf4af0661d6066e6b0390fdd81ce'}
with tempfile.TemporaryDirectory(prefix='r8-l3h2-') as tmp:
    root=pathlib.Path(tmp)
    for name,s in SOURCES.items():
        b=s.encode();assert hashlib.sha256(b).hexdigest()==SHA256[name];(root/name).write_bytes(b)
    for name,marker in [('verify_m31_l3h2_singleton_cross.py','ROOT_REPLAY_COMPLETE'),('verify_m31_l3h2_anchor_resultants.py','ROOT_RESULTANT_REPLAY_COMPLETE')]:
        p=subprocess.run([sys.executable,name],cwd=root,text=True,capture_output=True,check=True);assert marker in p.stdout;print(p.stdout,flush=True)
print('ALL_R8_L3H2_SCOPED_REPLAYS_PASS')
```

```text
ROOT_SINGLETON_CROSS Counter({(3, 6): 6144, (4, 12): 6144, (2, 2): 1152, (1, 0): 64})
ROOT_SINGLETON_CROSS Counter({(3, 6): 6144, (4, 12): 6144, (2, 2): 1152, (1, 0): 64})
ROOT_SINGLETON_CROSS Counter({(3, 6): 6144, (4, 12): 6144, (2, 2): 1152, (1, 0): 64})
ROOT_SINGLETON_CROSS Counter({(3, 6): 6144, (4, 12): 6144, (2, 2): 1152, (1, 0): 64})
ROOT_REPLAY_COMPLETE Counter({64: 4})

ROOT_RESULTANTS Counter({(3, 2): 48, (3, 3): 16})
ROOT_RESULTANTS Counter({(3, 2): 48, (3, 3): 16})
ROOT_RESULTANTS Counter({(3, 2): 48, (3, 3): 16})
ROOT_RESULTANTS Counter({(3, 2): 48, (3, 3): 16})
ROOT_RESULTANT_REPLAY_COMPLETE Counter({64: 4}) CacheInfo(hits=1440, misses=96, maxsize=None, currsize=96)

ALL_R8_L3H2_SCOPED_REPLAYS_PASS
```


---

## Source signed-Hall-row-box-certificate.md

# A general exact row-box certificate for strict Hall matching

**Group 13 mathematical research grid.** Let A invertible nonnegative integer relation matrix, x=A f primitive integral balanced residual, f_i=(D−h_i)/D strictly between0 and1 and least denominator D. No column-support restriction is needed for this matching certificate. Every relation atom column has some strict witness row A_ri>x_r. We give a finite sufficient test excluding any minimal deficient strict Hall subset, and exact checked certificates for small slack-four profiles. This is a certificate, not a universal matching theorem or full matrix obstruction.

## Minimal Hall deficiency and row polytope

Let bipartite graph columns→strict witness rows. If no perfect matching, choose inclusion-minimal deficient column set S. Then |S|≥2, its neighbor union cardinal exactly |S|−1 (remove any single column to force lower bound). Every row in that union has ≥2 strict neighbors in S: otherwise removing its unique S neighbor removes the row, leaving a smaller deficient subset. Thus for every matrix row, its full strict role set T satisfies `|T∩S|≠1`. Moreover each S role has another potential overlap role in S with h_i+h_j>D, since they share at least one strict row. These necessary conditions can overapproximate feasible Hall sets safely.

All x_r>0 by invertibility and f>0. Normalize the row `v_i=A_ri/x_r`, q_i=D−h_i. Then v≥0, Σq_i v_i=D. For strict roles i∈T, v_i>1; nonstrict v_i≤1. Thus `Σ_{i∈T}q_i<D` if T nonempty; use closed polytope v_i≥1 for strict roles (relaxation), 0≤v_i≤1 otherwise. Empty T allowed. For j∈{2,…,D−1}, pick signed integer numerators λ_i≡−j h_i modD. The class image y=Aλ/D is integral balanced and distinct from 0,x by invertibility and least denominator D. If for every allowed T, the minimum and maximum of Σλ_i v_i on that row polytope lie in [0,D], then 0≤y≤x, contradicting primitivity. Therefore S cannot be deficient. Verify every possible minimal S to conclude strict matching, without any support assumption. It is enough to present one valid λ for each S; search failure is inconclusive.

## Exact row extrema and independent replay

One equality and bound constraints give exact extrema by weighted fractional knapsack: start at lower bounds, distribute remaining budget q_i v_i in order of λ_i/q_i, at most q_i additional for nonstrict, unlimited for strict. For minimum reverse sort. All arithmetic Fraction. Independently group coordinates by (q,λ,strict flag), sum their variables; this preserves exact interval feasibility and linear objective. Enumerate vertices of grouped polytope (all but one group at a bound, remaining determined by equality), check every vertex objective. This is independent of greedy ratio algorithm and exact.

For 38 small-complement candidate profiles D7…10 plus nine finite inverse-inadmissible larger profiles, 47 total, enumerate all potential minimal Hall sets. Search j2..D−1 and subtract D on any subset of coordinates (for larger profiles only nonordinary coordinates searched, which is safe for sufficiency). Found 75 signed certificates, all replayed on 542 row patterns and3,681 exact grouped vertices. Eleven potential minimal Hall sets unresolved by this particular certificate family; no claim of infeasibility there. Every one of the nine larger inverse-failure profiles has its sole Hall set certified. For tiny profiles see exact per-profile receipt; earlier individual ad hoc proofs can close some unresolved cases but are not attributed to this new certificate. This provides reusable exact sufficient matching criterion, not evidence for arbitrary Hall obstructions.

## Appendix: complete exact search and independent replay source

### `hall.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-2-len(sp));n=len(h);q=tuple(D-k for k in h);T=[t for t in range(1<<n) if sum(q[i] for i in range(n) if t>>i&1)<D]
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<n) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
 # Also there must be enough compatible strict rows to cover S using |S|-1; superset of feasible Hall sets is fine.
 @functools.lru_cache(None)
 def bounds(lam,t):
  base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
  def opt(sign):
   z=F(base);r=rem
   for i in sorted(range(n),key=lambda i:sign*F(lam[i],q[i]),reverse=True):
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   raise AssertionError
  return opt(-1),opt(1)
 certificates=[];miss=[]
 for s in S:
  allowed=[t for t in T if (s&t).bit_count()!=1]
  ok=False
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<n):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}
if __name__=='__main__':
 out=[]
 for D in (7,8,9,10):
  P=set()
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   for ext in ((5,),(2,4),(3,3),(2,2,3)):
    if a>max(ext):continue
    h=tuple(sorted(k for k in (a,D-a,*ext) if k>1))
    if len(h)<=D-2 and max(h)<D:P.add(h)
  for h in sorted(P):
   r=certify(D,h);out.append(r);print(D,h,r['hall_sets'],r['certified'],r['miss'],flush=True)
 open('math-radio-four-slack-small-tiny/hall_results.json','w').write(json.dumps(out,indent=2))

```

### `hall_large.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-2-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
 def collect(i,w,t):
  T.append(t)
  for k in range(i,n):
   if w+q[k]<D:collect(k+1,w+q[k],t|(1<<k))
 collect(0,0,0)
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<len(sp)) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
 # Also there must be enough compatible strict rows to cover S using |S|-1; superset of feasible Hall sets is fine.
 @functools.lru_cache(None)
 def bounds(lam,t):
  base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
  def opt(sign):
   z=F(base);r=rem
   for i in sorted(range(n),key=lambda i:sign*F(lam[i],q[i]),reverse=True):
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   raise AssertionError
  return opt(-1),opt(1)
 certificates=[];miss=[]
 for s in S:
  allowed=[t for t in T if (s&t).bit_count()!=1]
  ok=False
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<len(sp)):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}

out=[]
for D,sp in ((11,[2,5,9]),(13,[2,5,11]),(11,[3,5,8]),(14,[3,5,11]),(17,[3,5,14]),(13,[4,5,9]),(17,[4,5,13]),(21,[4,5,17]),(13,[2,3,4,10])):
 r=certify(D,sp);out.append(r);print(D,sp,r['certified'],r['miss'],flush=True)
open('math-radio-four-slack-small-tiny/hall_large_results.json','w').write(json.dumps(out,indent=2))

```

### `hall_replay.py`

```python
import json,itertools,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-four-slack-small-tiny');data=[]
for name in ('hall_results.json','hall_large_results.json'):
 data.extend(json.loads((p/name).read_text()))
S=collections.Counter()
for z in data:
 D=z['D'];h=tuple(z['sp'])+(1,)*(D-2-len(z['sp']));n=len(h);q=tuple(D-k for k in h)
 # Independent enumerate by strict subset cardinality; weights sorted and positive allow early termination.
 T=[]
 for k in range(n+1):
  if sum(sorted(q)[:k])>=D:break
  for I in itertools.combinations(range(n),k):
   if sum(q[i] for i in I)<D:T.append(frozenset(I))
 for s,j,lam,n_allowed in z['certificates']:
  assert all((lam[i]+j*h[i])%D==0 for i in range(n));assert 2<=j<D
  H={i for i in range(n) if s>>i&1};allowed=[I for I in T if len(H&I)!=1];assert len(allowed)==n_allowed
  for I in allowed:
   # Aggregate equal q, lambda and strict-bound groups; vertices all but one group at a bound.
   G=collections.Counter((q[i],lam[i],i in I) for i in range(n));V=list(G);lo=[G[g] if g[2] else 0 for g in V];hi=[None if g[2] else G[g] for g in V]
   witness=0
   for free in range(len(V)):
    other=[i for i in range(len(V)) if i!=free]
    for x in itertools.product(*[(lo[i],) if hi[i] is None else (lo[i],hi[i]) for i in other]):
     rem=D-sum(V[i][0]*v for i,v in zip(other,x));w=F(rem,V[free][0])
     if w<lo[free] or (hi[free] is not None and w>hi[free]):continue
     y=sum(V[i][1]*v for i,v in zip(other,x))+V[free][1]*w
     assert 0<=y<=D,(D,h,H,I,y);witness+=1;S['vertices']+=1
   assert witness;S['row_patterns']+=1
  S['certificates']+=1
 S['profiles']+=1;S['unresolved_Hall_sets']+=len(z['miss'])
print(json.dumps(dict(S),indent=2))

```

### `hall_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        2,
        [
          3,
          3,
          3,
          1,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      3,
      4
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      6
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        10,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        11,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        12,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        13,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        14,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ],
      [
        15,
        2,
        [
          3,
          3,
          1,
          2,
          5
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      4,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        3,
        [
          1,
          1,
          2,
          -1,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      5
    ],
    "hall_sets": 3,
    "certified": 0,
    "miss": [
      [
        10,
        [
          3,
          5
        ]
      ],
      [
        12,
        [
          3,
          5
        ]
      ],
      [
        14,
        [
          3,
          3,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4,
      4
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        12,
        [
          4,
          4
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      2,
      4,
      6
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        3,
        [
          1,
          2,
          3,
          4,
          4
        ],
        5
      ],
      [
        6,
        2,
        [
          3,
          -1,
          2,
          5,
          5
        ],
        5
      ],
      [
        7,
        2,
        [
          3,
          -1,
          2,
          5,
          5
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      2,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      3,
      4
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      6
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          1,
          1,
          2,
          5,
          5
        ],
        5
      ],
      [
        6,
        2,
        [
          1,
          1,
          2,
          5,
          5
        ],
        5
      ],
      [
        7,
        2,
        [
          1,
          1,
          2,
          5,
          5
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      3,
      4,
      5
    ],
    "hall_sets": 3,
    "certified": 2,
    "miss": [
      [
        6,
        [
          4,
          5
        ]
      ]
    ],
    "certificates": [
      [
        5,
        3,
        [
          5,
          2,
          -1,
          4,
          4
        ],
        5
      ],
      [
        7,
        3,
        [
          5,
          2,
          -1,
          4,
          4
        ],
        5
      ]
    ]
  },
  {
    "D": 7,
    "sp": [
      5,
      6
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        3,
        [
          5,
          6
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      3,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      2,
      2,
      3,
      7
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        10,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        11,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        12,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        13,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        14,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ],
      [
        15,
        2,
        [
          4,
          4,
          2,
          2,
          6,
          6
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      3,
      4,
      5
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          0,
          4,
          0,
          4,
          4,
          4
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      2,
      4,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          4,
          0,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        6,
        2,
        [
          4,
          0,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        7,
        2,
        [
          4,
          0,
          2,
          6,
          6,
          6
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      3,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      3,
      3,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          2,
          2,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        6,
        2,
        [
          2,
          2,
          2,
          6,
          6,
          6
        ],
        6
      ],
      [
        7,
        2,
        [
          2,
          2,
          2,
          6,
          6,
          6
        ],
        6
      ]
    ]
  },
  {
    "D": 8,
    "sp": [
      3,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 8,
    "sp": [
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        3,
        [
          5,
          7
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      2,
      3,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        24,
        4,
        [
          1,
          1,
          1,
          6,
          -1,
          5,
          5
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      3,
      8
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        10,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        11,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        12,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        13,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        14,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ],
      [
        15,
        2,
        [
          5,
          5,
          3,
          2,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      2,
      4,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        3,
        [
          3,
          3,
          6,
          -3,
          6,
          6,
          6
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      3,
      3,
      7
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        10,
        4,
        [
          1,
          6,
          6,
          -1,
          5,
          5,
          5
        ],
        7
      ],
      [
        12,
        4,
        [
          1,
          6,
          6,
          -1,
          5,
          5,
          5
        ],
        7
      ],
      [
        14,
        4,
        [
          1,
          6,
          6,
          -1,
          5,
          5,
          5
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      4,
      5
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      2,
      4,
      8
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          5,
          1,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        6,
        2,
        [
          5,
          1,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        7,
        2,
        [
          5,
          1,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      2,
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          7
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      3,
      3,
      8
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          3,
          3,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        6,
        2,
        [
          3,
          3,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ],
      [
        7,
        2,
        [
          3,
          3,
          2,
          7,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 9,
    "sp": [
      4,
      5,
      5
    ],
    "hall_sets": 1,
    "certified": 0,
    "miss": [
      [
        6,
        [
          5,
          5
        ]
      ]
    ],
    "certificates": []
  },
  {
    "D": 9,
    "sp": [
      5,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        3,
        2,
        [
          -1,
          2,
          7,
          7,
          7,
          7,
          7
        ],
        7
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      3,
      7
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 10,
    "sp": [
      2,
      2,
      3,
      9
    ],
    "hall_sets": 7,
    "certified": 7,
    "miss": [],
    "certificates": [
      [
        9,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        10,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        11,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        12,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        13,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        14,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        15,
        2,
        [
          6,
          6,
          4,
          2,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      3,
      4,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        5,
        [
          0,
          5,
          0,
          5,
          5,
          5,
          5,
          5
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      2,
      4,
      9
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          6,
          2,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        6,
        2,
        [
          6,
          2,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        7,
        2,
        [
          6,
          2,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      3,
      7
    ],
    "hall_sets": 0,
    "certified": 0,
    "miss": [],
    "certificates": []
  },
  {
    "D": 10,
    "sp": [
      3,
      3,
      9
    ],
    "hall_sets": 3,
    "certified": 3,
    "miss": [],
    "certificates": [
      [
        5,
        2,
        [
          4,
          4,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        6,
        2,
        [
          4,
          4,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ],
      [
        7,
        2,
        [
          4,
          4,
          2,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      3,
      5,
      7
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          1,
          5,
          -1,
          7,
          7,
          7,
          7,
          7
        ],
        8
      ]
    ]
  },
  {
    "D": 10,
    "sp": [
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        3,
        2,
        [
          0,
          2,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        8
      ]
    ]
  }
]
```

### `hall_large_results.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          1,
          8,
          -1,
          6,
          6,
          6,
          6,
          6,
          6
        ],
        9
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          1,
          9,
          -1,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ],
        11
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      3,
      5,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          2,
          7,
          -2,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        9
      ]
    ]
  },
  {
    "D": 14,
    "sp": [
      3,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        4,
        [
          2,
          8,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        12
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      3,
      5,
      14
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          2,
          9,
          -2,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ],
        15
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      4,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          6,
          1,
          7,
          8,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        11
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      13
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          10,
          4,
          7,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ],
        15
      ]
    ]
  },
  {
    "D": 21,
    "sp": [
      4,
      5,
      17
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          1,
          17,
          -1,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16
        ],
        19
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      10
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          5,
          1,
          10,
          -1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        11
      ]
    ]
  }
]
```

### `hall_replay_log.json`

```json
{
  "vertices": 3681,
  "row_patterns": 542,
  "certificates": 75,
  "profiles": 47,
  "unresolved_Hall_sets": 11
}

```


---

## Source nine-inverse-residual-obstruction.md

# Nine small-complement inverse failures: exact weighted functional obstruction

**Group 13 mathematical research grid.** Scope nine finite small-complement cases left by broad slack-four theorem: extra5 a2 D11,13; a3 D11,14,17; a4 D13,17,21; extra2+4 a3 D13. D=d+4,s=D−2, primitive integral balanced residual x=A f, augmented cyclic quotient, positive dual and nonnegative integral relation atom columns supported on at most two rows. All nine excluded from strict improvement over prior sparse reference. Tiny D≤10 still separate. No private target data.

## 1. Matching and actual positive-class bounds

The companion signed Hall row-box theorem gives exact matching for all nine (one potential minimal deficient set each, every signed class uniform row polytope bound independently verified). Name B=D−a, A=a, extras weak. A inverse-class upper/parent safety checked exactly; A and O strong D+Σg_kW_k. Set m=max extra, r=m B^(-1) modD, l=ceil(m/r), j=1−l B^(-1) modD. Exact upper difference vector δ_k=−j k modD−(D−k) in verifier: δ_B=l, δ_A=−l, all extras and O negative. O row cannot reject since `−δ_O·(D−B)≥l`, A strong α_A(B)=1 pays it, weak extra k strict slope on B a/k pays because `−δ_k·a≥l k`, all exact finite checks. Hence B alone must reject positive class, giving `l B_B≥D+Σ(-δ_k)W_k`. E weak strict `[D+Σ(D−k)W]/k`, leaves D/gcd(D,h). These are necessary affine costs; B→O sometimes subunit slope, so cannot assume all individual ratios >1.

## 2. Exact compressed cycle slope compensation

All h unit in these profiles, so mod-prime defect budget sum max(1,leaf count)≤2. Enumerate every cyclic order of a nonempty subset of special roles, inserting optional O into each cyclic gap; collapse any longer O run to this representation, removing only O→O slope D−1≥1. Pure O cycle trivial. Exact compressed slope-product enumeration verifies min1 and no miss in every case (75 cycles per three-special profile,628 for last four-special case). Thus every actual cycle has product slopes≥1; positive affine intercepts yield any deletion slope times other diagonal/weight ratios>1, paying negative cycle term. Cut attached cycle retaining another child at unit weight, pure strong cycle at A/O leafD. Branch cuts reduce products, even if discarded slope<1; if cycle recipient the deletion compensation just proved pays its actual slope. Pure all-weak cycle factor monotone in weights because product slopes≥1 makes each derivative positive even in negative sign. Thus lower unit factor product unary costs + sign. Remainder has strong A/O and ≤1 leaf, cuts to one path. Again comparisons are arithmetic, not feasible modified graph assertions.

## 3. Exact finite results

Count-state DP over role multiset, last role, path count, exact unary affine costs; evaluate all one/two paths and all ordered pure weak cycle subsets and single-path remainder. All nine path lower/reference ratios>1, closest D11 a3 extra5 exact15499876392/5>1583421840, ratio1.9577696859; all pure ratios≥4.16842. No numerical tolerance. This closes nine finite inverse-inadmissible small complements.

## Appendix: exact source and receipts (matching companion certificate separate)

### `residual9.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for D,a,ext in ((11,2,(5,)),(13,2,(5,)),(11,3,(5,)),(14,3,(5,)),(17,3,(5,)),(13,4,(5,)),(17,4,(5,)),(21,4,(5,)),(13,3,(2,4))):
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

### `residual9_log.txt`

```text
{'D': 11, 'a': 2, 'ext': (5,), 'delta': {1: -1, 2: -2, 5: -5, 9: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '4528427904', 'pure': '13554547776', 'ref': 1583421840, 'ratios': [2.8598998634501593, 8.560288505304436]}
{'D': 13, 'a': 2, 'ext': (5,), 'delta': {1: -1, 2: -2, 5: -5, 11: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '13275478125000', 'pure': '37628906250000', 'ref': 4038456669390, 'ratios': [3.2872652133730167, 9.317645162621929]}
{'D': 11, 'a': 3, 'ext': (5,), 'delta': {1: -1, 3: -3, 5: -5, 8: 3}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '15499876392/5', 'pure': '50970747366/5', 'ref': 1583421840, 'ratios': [1.9577696859353664, 6.438050313364378]}
{'D': 14, 'a': 3, 'ext': (5,), 'delta': {1: -10, 3: -2, 5: -8, 11: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '4740129974645856/5', 'pure': '3065092695543060', 'ref': 232639058792140, 'ratios': [4.075093837859017, 13.175314203285533]}
{'D': 17, 'a': 3, 'ext': (5,), 'delta': {1: -12, 3: -2, 5: -9, 14: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '353215808739657757278', 'pure': '1152598954834672681644', 'ref': 80258178710937500000, 'ratios': [4.400994570432756, 14.361140177201625]}
{'D': 13, 'a': 4, 'ext': (5,), 'delta': {1: -4, 4: -3, 5: -7, 9: 3}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '9401892500000', 'pure': '72617187500000/3', 'ref': 4038456669390, 'ratios': [2.328090473586816, 5.993806829756797]}
{'D': 17, 'a': 4, 'ext': (5,), 'delta': {1: -9, 4: -2, 5: -11, 13: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '3259218598825023851247/10', 'pure': '948105591880133980062', 'ref': 80258178710937500000, 'ratios': [4.060917717262952, 11.81319595221424]}
{'D': 21, 'a': 4, 'ext': (5,), 'delta': {1: -11, 4: -2, 5: -13, 17: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 75, 'path': '22566886444108745697497981715', 'pure': '66104270890569073178287859952', 'ref': 5147240597729931934963767114, 'ratios': [4.384268816589093, 12.842661934187182]}
{'D': 13, 'a': 3, 'ext': (2, 4), 'delta': {1: -5, 2: -10, 3: -2, 4: -7, 10: 2}, 'min_slope': '1', 'cycle_miss': [], 'compressed_cycles': 628, 'path': '8888343750000', 'pure': '16833984375000', 'ref': 4038456669390, 'ratios': [2.2009258678866956, 4.168420204330863]}
[
  {
    "D": 11,
    "a": 2,
    "ext": [
      5
    ],
    "delta": {
      "1": -1,
      "2": -2,
      "5": -5,
      "9": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "4528427904",
    "pure": "13554547776",
    "ref": 1583421840,
    "ratios": [
      2.8598998634501593,
      8.560288505304436
    ]
  },
  {
    "D": 13,
    "a": 2,
    "ext": [
      5
    ],
    "delta": {
      "1": -1,
      "2": -2,
      "5": -5,
      "11": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "13275478125000",
    "pure": "37628906250000",
    "ref": 4038456669390,
    "ratios": [
      3.2872652133730167,
      9.317645162621929
    ]
  },
  {
    "D": 11,
    "a": 3,
    "ext": [
      5
    ],
    "delta": {
      "1": -1,
      "3": -3,
      "5": -5,
      "8": 3
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "15499876392/5",
    "pure": "50970747366/5",
    "ref": 1583421840,
    "ratios": [
      1.9577696859353664,
      6.438050313364378
    ]
  },
  {
    "D": 14,
    "a": 3,
    "ext": [
      5
    ],
    "delta": {
      "1": -10,
      "3": -2,
      "5": -8,
      "11": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "4740129974645856/5",
    "pure": "3065092695543060",
    "ref": 232639058792140,
    "ratios": [
      4.075093837859017,
      13.175314203285533
    ]
  },
  {
    "D": 17,
    "a": 3,
    "ext": [
      5
    ],
    "delta": {
      "1": -12,
      "3": -2,
      "5": -9,
      "14": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "353215808739657757278",
    "pure": "1152598954834672681644",
    "ref": 80258178710937500000,
    "ratios": [
      4.400994570432756,
      14.361140177201625
    ]
  },
  {
    "D": 13,
    "a": 4,
    "ext": [
      5
    ],
    "delta": {
      "1": -4,
      "4": -3,
      "5": -7,
      "9": 3
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "9401892500000",
    "pure": "72617187500000/3",
    "ref": 4038456669390,
    "ratios": [
      2.328090473586816,
      5.993806829756797
    ]
  },
  {
    "D": 17,
    "a": 4,
    "ext": [
      5
    ],
    "delta": {
      "1": -9,
      "4": -2,
      "5": -11,
      "13": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "3259218598825023851247/10",
    "pure": "948105591880133980062",
    "ref": 80258178710937500000,
    "ratios": [
      4.060917717262952,
      11.81319595221424
    ]
  },
  {
    "D": 21,
    "a": 4,
    "ext": [
      5
    ],
    "delta": {
      "1": -11,
      "4": -2,
      "5": -13,
      "17": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 75,
    "path": "22566886444108745697497981715",
    "pure": "66104270890569073178287859952",
    "ref": 5147240597729931934963767114,
    "ratios": [
      4.384268816589093,
      12.842661934187182
    ]
  },
  {
    "D": 13,
    "a": 3,
    "ext": [
      2,
      4
    ],
    "delta": {
      "1": -5,
      "2": -10,
      "3": -2,
      "4": -7,
      "10": 2
    },
    "min_slope": "1",
    "cycle_miss": [],
    "compressed_cycles": 628,
    "path": "8888343750000",
    "pure": "16833984375000",
    "ref": 4038456669390,
    "ratios": [
      2.2009258678866956,
      4.168420204330863
    ]
  }
]

```

### `hall_large.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F

def certify(D,sp):
 h=tuple(sp)+(1,)*(D-2-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
 def collect(i,w,t):
  T.append(t)
  for k in range(i,n):
   if w+q[k]<D:collect(k+1,w+q[k],t|(1<<k))
 collect(0,0,0)
 # Minimal deficient Hall subset S must contain at least two high roles, each has partner within S.
 S=[s for s in range(1,1<<len(sp)) if s.bit_count()>=2 and all(any(i!=j and s>>j&1 and h[i]+h[j]>D for j in range(n)) for i in range(n) if s>>i&1)]
 # Also there must be enough compatible strict rows to cover S using |S|-1; superset of feasible Hall sets is fine.
 @functools.lru_cache(None)
 def bounds(lam,t):
  base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
  def opt(sign):
   z=F(base);r=rem
   for i in sorted(range(n),key=lambda i:sign*F(lam[i],q[i]),reverse=True):
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   raise AssertionError
  return opt(-1),opt(1)
 certificates=[];miss=[]
 for s in S:
  allowed=[t for t in T if (s&t).bit_count()!=1]
  ok=False
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<len(sp)):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    # signed class depends on no row, LP box uniform over T.
    if all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in allowed):
     certificates.append((s,j,lam,len(allowed)));ok=True;break
   if ok:break
  if not ok:miss.append(s)
 return {'D':D,'sp':sp,'hall_sets':len(S),'certified':len(certificates),'miss':[(m,[h[i] for i in range(n) if m>>i&1]) for m in miss],'certificates':certificates}

out=[]
for D,sp in ((11,[2,5,9]),(13,[2,5,11]),(11,[3,5,8]),(14,[3,5,11]),(17,[3,5,14]),(13,[4,5,9]),(17,[4,5,13]),(21,[4,5,17]),(13,[2,3,4,10])):
 r=certify(D,sp);out.append(r);print(D,sp,r['certified'],r['miss'],flush=True)
open('math-radio-four-slack-small-tiny/hall_large_results.json','w').write(json.dumps(out,indent=2))

```

### `hall_large_results.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          1,
          8,
          -1,
          6,
          6,
          6,
          6,
          6,
          6
        ],
        9
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          1,
          9,
          -1,
          7,
          7,
          7,
          7,
          7,
          7,
          7,
          7
        ],
        11
      ]
    ]
  },
  {
    "D": 11,
    "sp": [
      3,
      5,
      8
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        3,
        [
          2,
          7,
          -2,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        9
      ]
    ]
  },
  {
    "D": 14,
    "sp": [
      3,
      5,
      11
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        4,
        [
          2,
          8,
          -2,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10
        ],
        12
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      3,
      5,
      14
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          2,
          9,
          -2,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12,
          12
        ],
        15
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      4,
      5,
      9
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          6,
          1,
          7,
          8,
          8,
          8,
          8,
          8,
          8,
          8,
          8
        ],
        11
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      4,
      5,
      13
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        6,
        [
          10,
          4,
          7,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11,
          11
        ],
        15
      ]
    ]
  },
  {
    "D": 21,
    "sp": [
      4,
      5,
      17
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        6,
        5,
        [
          1,
          17,
          -1,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16
        ],
        19
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      4,
      10
    ],
    "hall_sets": 1,
    "certified": 1,
    "miss": [],
    "certificates": [
      [
        12,
        4,
        [
          5,
          1,
          10,
          -1,
          9,
          9,
          9,
          9,
          9,
          9,
          9
        ],
        11
      ]
    ]
  }
]
```

### `hall_large_log.txt`

```text
11 [2, 5, 9] 1 []
13 [2, 5, 11] 1 []
11 [3, 5, 8] 1 []
14 [3, 5, 11] 1 []
17 [3, 5, 14] 1 []
13 [4, 5, 9] 1 []
17 [4, 5, 13] 1 []
21 [4, 5, 17] 1 []
13 [2, 3, 4, 10] 1 []

```

