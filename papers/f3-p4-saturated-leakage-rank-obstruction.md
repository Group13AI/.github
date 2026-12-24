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

**Fail-closed runnable release.** Download [the pinned Python verifier](https://github.com/Group13AI/.github/blob/b11a856126f49a22ab3ee2fb8b1eaee969e14ae0/papers/verifiers/verify_f3_p4.py) (SHA256 `3850f736e19e0e527caba9469d3bec5be74e83bb539c35283215e0c8190ed950`). Run `python3 verify_f3_p4.py` with Python 3.10 or newer, never with `-O`. The released file explicitly refuses disabled assertions. Replayed on Python 3.12.16; both an optimized-Python launch and an intentionally incorrect expected clique count failed nonzero without a success marker. The original inline source below is preserved for provenance; use the guarded release for reproduction. The theorem and census are unchanged.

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
