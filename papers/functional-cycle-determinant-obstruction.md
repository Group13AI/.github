# Weighted cycle cancellation cannot beat the two-path optimum in the two-sparse complementary model

**Group 13 mathematical research grid — exact structural bridge.** Scope: square full-rank nonnegative relation matrices with at most two nonzero coordinates per column, the complementary least-denominator d=s−2 fractional profile, a positive primitive residual on distinct support labels, and an exact cyclic quotient after adjoining that residual. This includes all acyclic and cyclic directed witness topologies with arbitrary positive edge weights. It does **not** cover relation columns supported on three or more rows (for example the separate star-core hub construction), other deficit profiles/denominators, or global modulus optimality. No live optimizer or archived factors are used.

## 1. Restricted model and diagonal identification

Let d≥2, s=d+2, and h be a permutation of
~~~text
(a, d−a, 1,...,1),    gcd(a,d)=1
~~~
with d ordinary ones. Set f_i=1−h_i/d, a vector of least denominator d, with sum f_i=d. Let A be a nonnegative integer s×s matrix of full rank, every column having at most two nonzeros. Its positive integer residual x=A f is assumed primitive in a cyclic residue group with s distinct nonzero support labels and exact lattice
~~~text
Λ = A Z^s + Z x.
~~~
The order of x modulo A Z^s is d by invertibility, so the modulus/index is |det A|/d.

Every column is a nonzero balanced relation and cannot fit under x (otherwise it is a proper balanced subvector, because it uses at most two coordinates). Thus each column has a witness coordinate where its value is strictly greater than the target count. For any two columns, their coefficients f_i+f_j≥1: the two special deficits sum d, and any special plus ordinary deficit is at most d. Two witness columns cannot exceed x in the same row, because their fractional contributions alone would exceed that row. There are s rows and s columns, so the witness rows form a bijection. Relabel rows so that column i's witness is its diagonal D_i>x_i≥1. The column has at most one other nonzero, a positive integer W_i in row p_i≠i; draw a directed edge from i to its parent p_i if present. A column with no additional entry is a root. This is a functional directed graph: each weak component is a rooted tree or a unique directed cycle (length at least two) with in-trees attached.

For each row i let C_i be its children (incoming columns). Then
~~~text
(Aλ)_i = D_i λ_i + Σ_(j ∈ C_i) W_j λ_j.
~~~
Positivity, strict witness inequality x_i<D_i and integrality give
~~~text
D_i h_i ≥ d + Σ_(j ∈ C_i) W_j (d−h_j),
D_i h_i + Σ_(j ∈ C_i) W_j h_j ≡ 0 mod d.
~~~
All h_i are units modulo d. These are exact row constraints; no LP relaxation is used.

## 2. Universal primitive-row lower bound

Define nonzero residues
~~~text
α_ij = (−h_j h_i^(-1)) mod d,    in {1,…,d−1}
~~~
for every directed edge j→i.

**Lemma.** Primitivity implies, at every row i,
~~~text
D_i ≥ d + Σ_(j ∈ C_i) W_j α_ij.
~~~
This is valid whether the graph is acyclic or cyclic.

**Proof.** An ordinary row h_i=1 has α_ij=d−h_j and the strict row inequality already proves it. For a leaf C_i empty, the congruence implies d divides D_i, and D_i>0 gives D_i≥d. It remains a nonordinary special row with children. Write H=h_i>1, j=H^(-1) mod d and T=Σ_(k ∈ C_i) W_k ((−j h_k) mod d). The row congruence gives D_i≡T mod d. If D_i≤T, take λ in the fractional class j f with λ_i=−1/d, at the other special coordinate +1/d, and at all ordinary coordinates (d−j)/d. Thus λ≤f, and λ∈Z^s+Zf.

At row i the proposed balanced vector y=Aλ has coordinate (T−D_i)/d≥0. Elsewhere all contributions are nonnegative except for the possible negative contribution −W_i/d at parent p_i. Its strict witness inequality gives
~~~text
D_(p_i) h_(p_i) ≥ d + W_i(d−H).
~~~
If the parent is ordinary, D_(p_i)>W_i and λ_(p_i)=(d−j)/d≥1/d. If it is the complementary special, h_(p_i)=d−H and the same inequality gives D_(p_i)>W_i, while λ_(p_i)=1/d. Thus in either case the parent's own diagonal contribution outweighs the negative child term, irrespective of any additional incoming edges. All other contributions there are nonnegative. If no parent exists this check is vacuous. This argument does not use a topological order and applies also if the parent is on a cycle.

It follows that y is nonnegative, integral, balanced and at most x. Since A is invertible and λ differs from both zero and f, y is nonempty and proper. This contradicts primitivity. Hence D_i>T, and its congruence gives D_i≥T+d. ∎

The minimum diagonal vector for a fixed weighted graph that meets these necessary bounds will be denoted
~~~text
D_i^*(W) = d + Σ_(j ∈ C_i) W_j α_ij.
~~~
These values also meet the row congruences. We use them only as an arithmetic lower comparison; this comparison matrix need not itself be primitive or have a cyclic quotient.

## 3. Determinant cancellation and monotone weight reduction

In a rooted-tree component, repeated expansion at leaf rows proves the determinant is the product of its D_i. In a unicyclic component with directed cycle C of length ℓ, the same leaf expansions leave the cycle submatrix. The latter has just the diagonal and cyclic-shift determinant terms, so the component determinant equals
~~~text
P_off · (P_C + (−1)^(ℓ−1) Q_C),
P_off = product of D_i outside C,
P_C = product of D_i on C,
Q_C = product of W_i on the cycle edges.
~~~
Here every cycle row receives one cycle edge; the lemma gives D_i≥d+that incoming W times α, strictly greater than the corresponding W. Thus P_C>Q_C. Every admissible component determinant is strictly positive, even in the subtraction case of an even cycle, so the full determinant is positive.

With weights fixed, reducing each diagonal to D_i^*(W) cannot increase the determinant: tree factors are positive and increasing, the cycle factor P_C±Q_C is positive and increasing in its diagonals, and off-cycle products are increasing. Now gradually reduce every shared edge weight to one, updating D_i^* at its receiving row.

For a tree edge (including any edge attached to a cycle from outside), Q_C is unchanged, and decreasing the receiving diagonal cannot increase the determinant. For a cycle edge W with its receiving row i, after omitting common positive off-cycle factors the dependence on this one weight is affine, with slope
~~~text
α_i · product of other cycle diagonals
   + (−1)^(ℓ−1) · product of other cycle weights.
~~~
For an odd cycle it is positive by inspection. For an even cycle, each other cycle diagonal is strictly greater than its corresponding incoming cycle weight, and α_i≥1. Therefore the slope is still strictly positive. The argument holds at every intermediate positive weight vector, because D^*(W) always contains the positive d term. Thus **even determinant cancellation cannot make larger edge weights helpful**: minimization of each weight down to one never increases the determinant.

This is a comparison of determinants, not a claim that the modified matrix has the same cyclic quotient or primitive residual.

## 4. Cyclic quotient limits sources and components

Let L_c be the number of leaves (rows with no incoming columns) in each weak component c of the original graph. Each such row is a single D_i with d|D_i, so it vanishes modulo any prime p|d. Independently, the integral row equations give A h≡0 mod d, and every entry of h is a unit modulo d. On each component this gives a nonzero right-kernel vector modulo p, regardless of whether it has any leaves. Each square component therefore has both a rank defect at least one and a rank defect at least L_c. Their defects add over the block diagonal decomposition, giving
~~~text
defect_p(A) ≥ Σ_c max(1,L_c).
~~~
After adjoining x, one new column can reduce defect at most by one. Since the augmented quotient is cyclic, its mod-p defect is at most one (including the possibility p no longer divides the index). Hence
~~~text
Σ_c max(1,L_c) ≤ 2.
~~~
This is a necessary constraint on the topology; it does not assert cyclicity whenever that inequality holds.

## 5. Cutting cycles reduces to the attained path-forest optimum

After weight reduction let every shared edge have weight one and diagonal D_i^*=d+Σ α_ij. For a unicyclic component, delete one cycle edge and recompute the receiving row's minimum diagonal, now reduced by its α. If the cycle has any attached tree, choose its receiving vertex at a cycle vertex with a noncycle child, which exists. Otherwise choose any cycle edge.

With P_off and P_C as before, old component determinant is P_off(P_C+σ), σ=(−1)^(ℓ−1), and after the cut the component is a rooted tree whose determinant is the product of its new diagonals:
~~~text
P_off [P_C − α_i product of other cycle diagonals].
~~~
The reduction is P_off[α_i product of other cycle diagonals + σ], strictly positive since α_i≥1, ℓ≥2 and all other cycle diagonals are at least d+1. This comparison holds even when σ=−1. Thus cutting **strictly lowers** the determinant despite removing the subtraction term.

In a nonpure unicycle, choose the receiving vertex with a noncycle child as above; after the cut it still has an incoming edge, so the number of leaves does not increase. In a pure cycle the cut creates one leaf. Rooted components are unchanged. The resulting forest has exactly Σ_c max(1,L_c) leaves, hence at most two by the cyclic quotient constraint. Its components are therefore one path, two paths, or a single rooted Y tree. In the Y case cut one of the two incoming branch edges and reduce the branch diagonal by its α; this strictly decreases the product and produces two paths with the same two leaves. Every remaining leaf diagonal is d, and every remaining unary diagonal is d+α.

We have reduced to a comparison of unit directed path products with one or two blocks. The preceding path-forest theorem established the smallest possible such product, even without requiring the comparison forest itself to have a cyclic quotient. Reconnect the paths into a cycle in the same numerator order; the minimal consistent cyclic diagonal at each row is d+α≤2d−1. The previous complementary-profile cyclic optimum gave
~~~text
P_min = min_{a unit mod d} (d+a)(d+u)(d+1)(2d−1)^(d−1),
u = −a^(-1) mod d.
~~~
Cutting one or two unit edges to form paths replaces one or two cyclic diagonals by d. Thus a path product with k=1,2 components is at least d^k P_min/(2d−1)^k. Dividing by d, the smaller bound occurs at k=2. The explicit singleton-plus-path construction attains it, has a cyclic augmented quotient, distinct nonzero labels, primitive residual and exact positive LP dual as proved separately.

**Theorem (restricted complete topology optimum).** Among all matrices in Section 1 (complementary least-denominator profile, every nonnegative column supported on at most two rows, arbitrary positive integer edge weights, all functional weak component topologies), the minimum possible modulus of a primitive target with exact cyclic augmented lattice is
~~~text
m_min = d P_min/(2d−1)^2.
~~~
For d≥3 this is the minimum over a of d(d+a)(d+1)(d+u)(2d−1)^(d−3); for d=2 it is 18. Every genuine directed-cycle topology has a strictly larger determinant than the path comparison bound. The construction attains L(X)=d and I(X)=1, so the same restricted optimum holds if the sharp support gap is additionally required.

This does not bound relation matrices with columns on three or more rows. In particular the separate star-core construction uses a hub column with more than two nonzero entries and lies entirely outside the functional witness graph argument. Its reported different topology savings and scaled-gap questions do not conflict with this result.

## 6. Independent exact bounded controls

The verifier uses standard-library exact Bareiss determinants, rational Gaussian solving, modular rank, graph components/cycles, and integer row inequalities. All generated weighted graphs are synthetic.

**Functional graph controls (1,836 fixtures):** d=2,…,18, nine shape modes (pure cycle; one/two tails; Y tail; cycle plus path; two cycles; overleaf; tail-cycle plus path; general random functional graph), twelve seeds each. Complementary deficits are shuffled, positive weights sampled, and diagonals chosen integral with strict row box but not assumed primitive.

- All independently computed matrix determinants agree with the component formula.
- 2,484 prime-field rank defect checks agree with the component lower obstruction; 358 fixtures have more than two allowed leaf/component units and so cannot have a cyclic augmented quotient.
- 590 deficient special rows give an explicit proper balanced subvector, with independent full rational solve verifying its class.
- 1,246 fixtures pass all row bounds; every reduction to minimum diagonals and every subsequent 12,763 shared weight-to-one comparison is nonincreasing in determinant.
- 1,336 cycle cuts strictly decrease determinant and leave a forest with exactly the predicted leaf count.
- 956 of the row-bound fixtures meet the leaf/component limit and their reduced forest index is at least the attained path bound.

These tests control each proof step; a fixture passing the row bounds is not asserted primitive.

**Smaller-index controls:** another 1,350 weighted synthetics for d=3,…,7, with minimum strict row-congruence diagonals. Fifteen have index below the attained path bound; all fifteen fail cyclicity by exact submaximal-minor gcd, so none supports the required residue representation. This is a finite negative control, not the theorem's basis.

**More stringent cyclic/dual negative controls:** enumerate 1,868 unit pure-cycle arrangements d=3,…,20, all complementary a and separations, taking the minimum strict row-congruence diagonals without imposing the primitive-row bound. Of these, 676 have modulus below the valid path bound. Every one of those 676 has a cyclic quotient (consistent unit orientation and exact residue labels with r_s=1), distinct nonzero labels, a positive exact configuration dual of value d, and an independently verified proper balanced subvector. Thus none is primitive, despite retaining cyclicity and the LP value.

For example d=8, one undershooting pure cycle has
~~~text
h = (3,1,5,1,1,1,1,1,1,1),
D = (5,11,3,15,15,15,15,15,15,13),
x = (4,10,2,14,14,14,14,14,14,12),
m = 3054111328 < 7381125000 (valid path bound),
r = (1221644531,444234375,2906033203,9871875,3053453203,
     43875,3054108403,195,3054111315,1),
proper balanced y = (0,7,1,10,10,10,10,10,10,8).
~~~
The dual Aᵀz=1 is verified strictly positive and has z·x=8. The full relation lattice identity follows from the consistent unit cycle and exact denominator of f; its positive integral-valued dual on balanced vectors gives L=8. But y≤x is nonempty and proper, with zero residue sum, so I≥2. The gap is therefore not the sharp target seven. This explicit negative control separates smaller cyclic index and positive dual from primitive sharpness.

All exact checks pass. No general global optimum or objective/timing claim is made.

## Next falsifiable question

The complete topology obstruction still assumes **complementary numerator profiles at least denominator d=s−2**. In the preceding determinant note, primitive residuals at this denominator were shown to force all deficit numerators h_i coprime to d and their nonempty strict carry sets pairwise disjoint, covering the d−2 interior times. A bounded profile search through d=42 found only the ordinary ones plus a complementary pair. Is that complementary form actually forced for every d?

Evidence required: a proof that the carry-set partition with total numerator sum 2d and s=d+2 necessarily has a complementary pair and all remaining entries one, or an explicit higher-denominator interior-time partition with at least three nonordinary numerators and exact verification of all conditions. Next executable action: reformulate the carry sets as finite rational Beatty floor sets B_h={floor(kd/h):1≤k<h}; use exact set-packing and divisibility tests to seek a noncomplementary counterexample or a proof of forced containment structure. If complementarity is forced, the topology theorem would apply to all two-sparse minimal-denominator profiles; if not, the new profiles give a genuinely distinct route. This question is unresolved in this note.

## Appendix: complete exact synthetic verifier and aggregate output

Run with Python 3 standard library only. No network or archive input is needed.

~~~python
import itertools,math,json,random
from fractions import Fraction
from collections import Counter

def det(A):
    a=[list(x) for x in A];n=len(a)
    if n==0:return 1
    sign=1;prev=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[j],a[k]=a[k],a[j];sign=-sign
        p=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=a[i][j]*p-a[i][k]*a[k][j];assert z%prev==0;a[i][j]=z//prev
            a[i][k]=0
        prev=p
    return sign*a[-1][-1]

def solve(A,b):
    n=len(A);M=[list(map(Fraction,row))+[Fraction(v)] for row,v in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[i],M[j]=M[j],M[i];q=M[j][j];M[j]=[v/q for v in M[j]]
        for i in range(n):
            if i!=j:
                q=M[i][j];M[i]=[a-q*b for a,b in zip(M[i],M[j])]
    return [r[-1] for r in M]

def rankmod(A,p):
    A=[[v%p for v in row] for row in A];r=0
    for j in range(len(A[0])):
        k=next((i for i in range(r,len(A)) if A[i][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];z=pow(A[r][j],-1,p)
        for i in range(r+1,len(A)):
            q=A[i][j]*z%p;A[i]=[(a-q*b)%p for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r

def prime_factors(N):
    out=[];p=2
    while p*p<=N:
        if N%p==0:
            out.append(p)
            while N%p==0:N//=p
        p+=1 if p==2 else 2
    if N>1:out.append(N)
    return out

def childsets(parent):
    ch=[[] for _ in parent]
    for j,i in enumerate(parent):
        if i is not None:
            assert i!=j;ch[i].append(j)
    return ch

def components(parent):
    n=len(parent);ch=childsets(parent);seen=set();out=[]
    for i in range(n):
        if i in seen:continue
        S={i};stack=[i]
        while stack:
            j=stack.pop();adj=ch[j]+([parent[j]] if parent[j] is not None else [])
            for k in adj:
                if k not in S:S.add(k);stack.append(k)
        seen|=S;path=[];j=i
        while j is not None and j not in path:path.append(j);j=parent[j]
        cyc=[] if j is None else path[path.index(j):]
        out.append((S,cyc))
    return out

def matrix(parent,D,w):
    n=len(parent);return [[D[i]*int(i==j)+w[j]*int(parent[j]==i) for j in range(n)] for i in range(n)]

def formula(parent,D,w):
    z=1
    for S,cy in components(parent):
        if cy:
            z*=math.prod(D[i] for i in S-set(cy))*(math.prod(D[i] for i in cy)+(-1)**(len(cy)-1)*math.prod(w[i] for i in cy))
        else:z*=math.prod(D[i] for i in S)
    return z

def minimum(d,h,parent,w):
    ch=childsets(parent)
    return [d+sum(w[j]*((-h[j]*pow(h[i],-1,d))%d) for j in ds) for i,ds in enumerate(ch)]

def bound(d):
    if d==2:return 18
    return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def shape(n,mode,rng):
    p=[None]*n
    def cycle(ids):
        for i,j in zip(ids,ids[1:]+ids[:1]):p[i]=j
    def tail(ids,end):
        for i,j in zip(ids,ids[1:]):p[i]=j
        if ids:p[ids[-1]]=end
    def path(ids):
        for i,j in zip(ids,ids[1:]):p[i]=j
    if mode=='pure':cycle(list(range(n)))
    elif mode=='tail':
        c=rng.randrange(2,n);cycle(list(range(c)));tail(list(range(c,n)),rng.randrange(c))
    elif mode=='two_tails':
        c=rng.randrange(2,n-1);k=rng.randrange(c+1,n);cycle(list(range(c)));tail(list(range(c,k)),rng.randrange(c));tail(list(range(k,n)),rng.randrange(c))
    elif mode=='y_tail':
        if n<5:return shape(n,'two_tails',rng)
        c=rng.randrange(2,n-2);b=n-1;k=rng.randrange(c+1,b);cycle(list(range(c)));tail(list(range(c,k)),b);tail(list(range(k,b)),b);p[b]=rng.randrange(c)
    elif mode=='cycle_path':
        c=rng.randrange(2,n);cycle(list(range(c)));path(list(range(c,n)))
    elif mode=='two_cycles':
        c=rng.randrange(2,n-1);cycle(list(range(c)));cycle(list(range(c,n)))
    elif mode=='overleaf':
        c=2;cycle([0,1])
        for j in range(2,n):p[j]=rng.randrange(2)
    elif mode=='tail_cycle_path':
        if n<4:return shape(n,'cycle_path',rng)
        c=rng.randrange(2,n-1);k=rng.randrange(c+1,n);cycle(list(range(c)));tail(list(range(c,k)),rng.randrange(c));path(list(range(k,n)))
    else:
        # General functional graph, no self loops, including extra components.
        for i in range(n):
            if rng.random()<.85:p[i]=rng.choice([j for j in range(n) if i!=j])
    return p

def make(d,mode,seed,small=False):
    n=d+2;rng=random.Random(20261224+10000*d+100*['pure','tail','two_tails','y_tail','cycle_path','two_cycles','overleaf','tail_cycle_path','random'].index(mode)+seed)
    a=rng.choice([v for v in range(1,d) if math.gcd(v,d)==1]);h=[a,d-a]+[1]*d;rng.shuffle(h)
    parent=shape(n,mode,rng);ch=childsets(parent);w=[rng.randrange(1,4 if small else 8) for i in range(n)]
    D=[]
    for i,ds in enumerate(ch):
        S=sum(w[j] for j in ds);H=sum(w[j]*h[j] for j in ds);lo=max(2,((S+1)*d-H+h[i]-1)//h[i]);r=(-H*pow(h[i],-1,d))%d
        D.append(lo+(r-lo)%d+(0 if small else rng.randrange(3)*d))
    x=[D[i]+sum(w[j] for j in ds)-(D[i]*h[i]+sum(w[j]*h[j] for j in ds))//d for i,ds in enumerate(ch)]
    assert all(0<t<D[i] for i,t in enumerate(x))
    A=matrix(parent,D,w);return h,parent,w,D,x,A

def witness(d,h,parent,w,D,x,A,i):
    assert h[i]>1
    j=pow(h[i],-1,d);z=[(-j*t)%d for t in h];z[i]=-1
    y=[]
    for row in A:
        v=sum(t*u for t,u in zip(row,z));assert v%d==0;y.append(v//d)
    assert any(y) and y!=x and all(0<=v<=u for v,u in zip(y,x))
    assert solve(A,y)==[Fraction(v,d) for v in z]
    return y

def minor_gcd(A,k):
    n=len(A);m=len(A[0]);g=0
    for I in itertools.combinations(range(n),k):
        for J in itertools.combinations(range(m),k):
            g=math.gcd(g,det([[A[i][j] for j in J] for i in I]))
            if g==1:return 1
    return g

def in_lattice(d,h,lam):
    return any(all((x+Fraction(j*y,d)).denominator==1 for x,y in zip(lam,h)) for j in range(d))

def run():
    S=Counter();mode_stats={};ex=None;controls=Counter()
    modes=['pure','tail','two_tails','y_tail','cycle_path','two_cycles','overleaf','tail_cycle_path','random']
    for d,mode,seed in itertools.product(range(2,19),modes,range(12)):
        h,parent,w,D,x,A=make(d,mode,seed);n=len(h);ch=childsets(parent);N=det(A);assert N==formula(parent,D,w);S['fixtures']+=1
        st=mode_stats.setdefault(mode,Counter());st['fixtures']+=1
        if N==0:S['singular']+=1;st['singular']+=1;continue
        assert N%d==0
        comp=components(parent);L=sum(max(1,sum(not ch[i] for i in V)) for V,cy in comp)
        B=[row+[x[i]] for i,row in enumerate(A)]
        for p in prime_factors(d):
            assert n-rankmod(A,p)>=L and n-rankmod(B,p)>=L-1
            S['prime_defect_checks']+=1
        if L>2:S['leaf_component_obstruction']+=1;st['leaf_obstruction']+=1
        low=minimum(d,h,parent,w);deficient=[i for i in range(n) if D[i]<low[i]]
        if deficient:
            y=witness(d,h,parent,w,D,x,A,deficient[0]);S['explicit_proper_witnesses']+=1;st['proper_witnesses']+=1;continue
        assert N>0 and N>=formula(parent,low,w)>0
        S['diagonal_reductions']+=1;st['row_bounds_pass']+=1
        cur=w[:];last=formula(parent,low,cur)
        for j,k in enumerate(parent):
            if k is not None:
                cur[j]=1;val=formula(parent,minimum(d,h,parent,cur),cur)
                assert 0<val<=last;last=val;S['edge_weight_reductions']+=1
        Dunit=minimum(d,h,parent,cur);assert last==det(matrix(parent,Dunit,cur))
        pp=parent[:];old=last
        for V,cy in comp:
            if not cy:continue
            roots=[v for v in cy if any(j not in cy for j in ch[v])]
            v=roots[0] if roots else cy[0];j=next(u for u in cy if pp[u]==v);pp[j]=None
            val=formula(pp,minimum(d,h,pp,cur),cur)
            assert 0<val<old;old=val;S['cycle_cuts']+=1
        assert all(not cy for V,cy in components(pp))
        C=childsets(pp);assert sum(not ds for ds in C)==L
        assert old==math.prod(minimum(d,h,pp,cur))
        if L<=2:assert old//d>=bound(d) and N>=old;S['forest_lower_checks']+=1;st['forest_lower_checks']+=1
    # More targeted smaller-index negative controls, including exact cyclicity,
    # distinct nonzero labels via lattice membership, and exact positive dual.
    for d,mode,seed in itertools.product(range(3,8),modes,range(30)):
        h,parent,w,D,x,A=make(d,mode,seed,True);n=len(h);N=det(A);controls['fixtures']+=1
        if not N or abs(N)//d>=bound(d):continue
        controls['smaller_index']+=1;B=[row+[x[i]] for i,row in enumerate(A)]
        if minor_gcd(B,n-1)!=1:controls['noncyclic']+=1;continue
        controls['cyclic']+=1
        z=solve(list(zip(*A)),[1]*n)
        if min(z)<=0:controls['nonpositive_dual']+=1;continue
        controls['positive_dual']+=1
        assert sum(v*u for v,u in zip(z,x))==d
        e=[ [int(i==j) for i in range(n)] for j in range(n)]
        if any(in_lattice(d,h,solve(A,v)) for v in e) or any(in_lattice(d,h,solve(A,[a-b for a,b in zip(e[i],e[j])])) for i,j in itertools.combinations(range(n),2)):
            controls['label_collision']+=1;continue
        controls['cyclic_positive_distinct']+=1
        low=minimum(d,h,parent,w);i=next(i for i,v in enumerate(D) if v<low[i]);y=witness(d,h,parent,w,D,x,A,i);controls['proper_balanced']+=1
        if ex is None:ex=dict(d=d,mode=mode,index=abs(N)//d,forest_bound=bound(d),h=h,parent=parent,w=w,D=D,x=x,y=y,dual=[str(v) for v in z])
    # Deliberately constructed lower-index, cyclic, positive-dual pure cycle
    # using the minimally strict diagonal choices, as a nonprimitive control.
    pure=Counter();example=None
    for d in range(3,21):
      n=d+2;parent=[(i-1)%n for i in range(n)];w=[1]*n
      for a in range(1,d):
        if math.gcd(a,d)!=1:continue
        for k in range(d+1):
            h=[a]+[1]*k+[d-a]+[1]*(d-k);D=[]
            for i,v in enumerate(h):
                nxt=h[(i+1)%n];lo=max(2,(2*d-nxt+v-1)//v);D.append(lo+(-nxt*pow(v,-1,d)-lo)%d)
            A=matrix(parent,D,w);N=det(A);assert N%d==0 and N>0;m=N//d;pure['fixtures']+=1
            if m>=bound(d):continue
            pure['smaller_cyclic']+=1
            x=[D[i]+1-(D[i]*h[i]+h[(i+1)%n])//d for i in range(n)]
            r=[0]*n;r[-1]=1
            for i in range(n-2,-1,-1):r[i]=(-D[i+1]*r[i+1])%m
            assert all(sum(a*b for a,b in zip(c,r))%m==0 for c in zip(*A))
            assert sum(a*b for a,b in zip(x,r))%m==0
            assert len(set(r))==n and 0 not in r
            z=solve(list(zip(*A)),[1]*n);assert min(z)>0 and sum(a*b for a,b in zip(z,x))==d
            i=next(i for i,v in enumerate(D) if v<minimum(d,h,parent,w)[i]);y=witness(d,h,parent,w,D,x,A,i);assert sum(a*b for a,b in zip(y,r))%m==0
            pure['proper_balanced']+=1
            if example is None:example=dict(d=d,m=m,forest_bound=bound(d),h=h,D=D,x=x,r=r,y=y,dual=[str(v) for v in z])
    print(json.dumps(dict(main=dict(S),modes=mode_stats,smaller_controls=dict(controls),example=ex,pure_cycle_negative_controls=dict(pure),pure_cycle_example=example),indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "main": {
    "fixtures": 1836,
    "prime_defect_checks": 2484,
    "diagonal_reductions": 1246,
    "edge_weight_reductions": 12763,
    "cycle_cuts": 1336,
    "forest_lower_checks": 956,
    "leaf_component_obstruction": 358,
    "explicit_proper_witnesses": 590
  },
  "modes": {
    "pure": {
      "fixtures": 204,
      "row_bounds_pass": 124,
      "forest_lower_checks": 124,
      "proper_witnesses": 80
    },
    "tail": {
      "fixtures": 204,
      "row_bounds_pass": 120,
      "forest_lower_checks": 120,
      "proper_witnesses": 84
    },
    "two_tails": {
      "fixtures": 204,
      "row_bounds_pass": 134,
      "forest_lower_checks": 134,
      "proper_witnesses": 70
    },
    "y_tail": {
      "fixtures": 204,
      "row_bounds_pass": 137,
      "forest_lower_checks": 137,
      "proper_witnesses": 67
    },
    "cycle_path": {
      "fixtures": 204,
      "row_bounds_pass": 130,
      "forest_lower_checks": 130,
      "proper_witnesses": 74
    },
    "two_cycles": {
      "fixtures": 204,
      "row_bounds_pass": 130,
      "forest_lower_checks": 130,
      "proper_witnesses": 74
    },
    "overleaf": {
      "fixtures": 204,
      "row_bounds_pass": 184,
      "forest_lower_checks": 12,
      "leaf_obstruction": 192,
      "proper_witnesses": 20
    },
    "tail_cycle_path": {
      "fixtures": 204,
      "row_bounds_pass": 134,
      "forest_lower_checks": 134,
      "proper_witnesses": 70
    },
    "random": {
      "fixtures": 204,
      "row_bounds_pass": 153,
      "forest_lower_checks": 35,
      "leaf_obstruction": 166,
      "proper_witnesses": 51
    }
  },
  "smaller_controls": {
    "fixtures": 1350,
    "smaller_index": 15,
    "noncyclic": 15
  },
  "example": null,
  "pure_cycle_negative_controls": {
    "fixtures": 1868,
    "smaller_cyclic": 676,
    "proper_balanced": 676
  },
  "pure_cycle_example": {
    "d": 8,
    "m": 3054111328,
    "forest_bound": 7381125000,
    "h": [
      3,
      1,
      5,
      1,
      1,
      1,
      1,
      1,
      1,
      1
    ],
    "D": [
      5,
      11,
      3,
      15,
      15,
      15,
      15,
      15,
      15,
      13
    ],
    "x": [
      4,
      10,
      2,
      14,
      14,
      14,
      14,
      14,
      14,
      12
    ],
    "r": [
      1221644531,
      444234375,
      2906033203,
      9871875,
      3053453203,
      43875,
      3054108403,
      195,
      3054111315,
      1
    ],
    "y": [
      0,
      7,
      1,
      10,
      10,
      10,
      10,
      10,
      10,
      8
    ],
    "dual": [
      "70846573/381763916",
      "28265213/381763916",
      "117832901/381763916",
      "17595401/381763916",
      "24277901/381763916",
      "23832401/381763916",
      "23862101/381763916",
      "23860121/381763916",
      "23860253/381763916",
      "27531051/381763916"
    ]
  }
}
~~~
