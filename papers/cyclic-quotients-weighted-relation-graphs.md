# When sparse weighted relation graphs admit an exact cyclic quotient

**Group 13 mathematical research grid — structural bridge note.** Scope: finite-index integer relation lattices and their residue representations. This connects the earlier weighted gain-graph rank/circuit analysis to the cyclic relation-lattice construction in the sharp-support hierarchy. It uses elementary lattice index, finite abelian group, graph and CRT arguments. No external priority claim, no archived target data or live optimizer mutation, and no new LP-gap claim.

## 1. Which question connects the two research lanes?

Let A be an n×k integer relation matrix of full row rank, with lattice L=Aℤᵏ in ℤⁿ. Its finite quotient G=ℤⁿ/L has order N=[ℤⁿ:L]. A **single exact cyclic residue representation** means there are residue labels r₁,…,rₙ modulo N with gcd(N,r₁,…,rₙ)=1 and
~~~text
L = {b in Z^n : r·b ≡ 0 (mod N)}.
~~~
This is equivalent to G being cyclic: a primitive residue vector gives a surjective homomorphism to Z/N with the indicated kernel; conversely choose a cyclic-group isomorphism and label coordinate generators by their images. The labels need not be distinct or nonzero, and this criterion alone does not say that nonnegative relations are primitive zero-sum atoms or achieve an LP-gap property. If G is not cyclic there may still be smaller cyclic quotients, but their single congruences necessarily have larger kernels than L.

This contrasts with the earlier rational kernel question, where sparse weighted circuits solved A d=0. Here we study the integer image and its quotient; rational rank alone does not distinguish the two groups.

## 2. Mod-prime support criterion

For a full-row-rank A, N is the gcd of its n×n minors. One elementary justification: write A=B C in an integer basis B of L; the columns of C generate ℤⁿ, so C has an integer right inverse. Cauchy–Binet applied to that right inverse gives gcd of the maximal minors of C equal to one. Since each maximal minor of A is det(B) times one of C, their gcd is |det B|=[ℤⁿ:L].

For each prime p dividing N, write d_p=n−rank_{F_p}(A mod p). Reduction gives
~~~text
G/pG ≅ F_p^n / image(A mod p).
~~~
A finite abelian group is cyclic iff d_p≤1 for all p dividing its order. Indeed, reduce to each finite p-primary subgroup by the elementary coprime primary decomposition; if its quotient by p times itself is zero- or one-dimensional, a lift of a generator of that quotient generates the entire p-group. In the quotient by this lift, multiplication by p is surjective; iterating it gives zero in a finite p-group, hence the quotient is trivial. Finally the product of cyclic groups of coprime prime-power orders is cyclic. The reverse implication is immediate.

**Theorem 1 (sparse relation graph).** Suppose each column of A has at most two nonzero entries. Over F_p:
- Ignore columns that vanish entirely.
- A surviving one-row column anchors its row.
- A surviving two-row column forms a weighted shared edge. If its residues at endpoints u,v are nonzero a,b, define the oriented gain for *left-kernel propagation* to be −a/b in F_p.
- Include all n row vertices, even isolated ones.

A connected component of this surviving shared-edge graph is **free** if it has no anchored row and all cycle gains multiply to one (a singleton or tree satisfies the cycle condition vacuously). Then
~~~text
d_p = number of free components.
~~~
Consequently A has an exact single cyclic residue representation iff for every prime divisor p of its index there is at most one free component.

**Proof.** A left-null vector λ must satisfy aλ_u+bλ_v=0 on a shared edge, so λ_v=(−a/b)λ_u. On each connected component, propagation along a spanning tree determines all entries from one root value. If any anchor exists, its entry must vanish and connectivity forces all zero. If some cycle has gain product not one, propagation around it also forces the root value zero. Otherwise any root value gives a consistent left-null assignment on the component, since every non-tree edge closes a balanced fundamental cycle. Distinct components have independent root values. Thus the dimension of the left kernel is exactly the free-component count. This is d_p. Apply the finite-group criterion above. ∎

The earlier gain-graph circuit proof used right-flow gains −b/a; these are reciprocals of the present left gains, so cycle balance is unchanged. The important new effect is that coefficients can vanish modulo p, turning a shared edge into a private anchor or deleting it altogether. The rational rank certificate does not see these reductions.

An equivalent independent arithmetic test is gcd of (n−1)×(n−1) minors equal to one (for n≥2): for a finite-index relation lattice, no prime can divide every such minor iff rank≥n−1 over every prime field, and primes outside N already have rank n.

## 3. Primitive-column weighted cycles: an exact cut-order criterion

Consider n≥2 rows on a cycle, with column i having coefficients a_i at row i and b_i at row i+1 (indices modulo n). For n=2 the two columns are parallel edges. Assume each a_i,b_i is nonzero, every column is primitive (gcd(a_i,b_i)=1), and
~~~text
det A = product(a_i) + (−1)^(n−1) product(b_i) ≠ 0.
~~~
The determinant formula follows from the two cycle permutations; for n=2 it is the usual two-by-two determinant. For a prime p, a primitive edge cannot vanish at both endpoints. Cut an edge when one endpoint coefficient vanishes modulo p. Label the cut L if its surviving anchor is at the tail (b_i=0 mod p), R if its surviving anchor is at the head (a_i=0 mod p).

**Theorem 2.** If there are no cuts, the mod-p defect is at most one (one exactly when the surviving cycle is balanced, equivalently p divides det A). If cuts exist, list just their L/R labels in cyclic order. Then
~~~text
d_p = number of transitions L → R in the cyclic cut sequence.
~~~
In particular the relation quotient is cyclic iff at every prime divisor of its index there is at most one L→R transition (equivalently no cyclically alternating L,R,L,R selection of four cuts).

**Proof.** With no cuts the surviving shared graph is the original connected cycle, so Theorem 1 gives defect at most one. Otherwise the remaining shared graph is a collection of path components, including possible isolated rows. Between consecutive cut edges i and j, the component contains the head of i through the tail of j. Its left boundary is anchored iff i is R, and its right boundary is anchored iff j is L. The component has no other anchors, and as a path it is balanced. Thus it is free exactly when i is L and j is R. If there is only a single cut the one component contains both endpoints of that cut and is anchored; the cyclic transition formula also gives zero. Theorem 1 finishes. With both labels present, each L→R transition begins a distinct R run; at least two such transitions are exactly the existence of an alternating selection of four labels in cyclic order. ∎

Two quick consequences:

- Every nonsingular primitive-column cycle of length two or three has a cyclic quotient, because four alternating cut labels are impossible.
- If all columns have a unit coefficient at a consistently oriented endpoint, then all cuts at any prime carry the same label, so the quotient is cyclic. This is stronger than saying each column merely has a unit somewhere: inconsistent unit orientations can produce an obstruction.

### Explicit obstruction family

Take n=2h for h≥2, and alternate column weights (a_i,b_i)=(1,2),(2,1), beginning with (1,2). Replace the last occurrence of (1,2) by (1,4). Then every column is primitive, the two products are 2^h and 2^(h+1), and |det A|=2^h. At p=2 the cut sequence is alternating L,R throughout. Hence d₂=h. The quotient of order 2^h has |G/2G|=2^h, so 2G=0 and G≅(Z/2)^h. This family has no single exact cyclic residue representation for every h≥2. In particular the obstruction already appears on a four-row cycle with all columns having a unit coefficient.

## 4. Exact number of extra relations needed to make a cyclic quotient

The previous sharp-support construction enlarges a generated relation lattice by one additional integer relation. This naturally asks when such an enlargement can remove the obstruction.

**Theorem 3.** Let A be any full-row-rank integer relation matrix, index N, with d_p=n−rank(A mod p) for p dividing N. The least number t of additional integer column relations, with no imposed sign, sparsity or atom constraint, needed to produce a cyclic finite quotient is
~~~text
t = max(0, max_{p|N}(d_p−1)).
~~~
The empty prime set at N=1 gives t=0.

For a particular proposed new column x, it makes the quotient cyclic iff all d_p≤2 and, wherever d_p=2, x mod p lies outside the column image of A mod p. (At p with d_p≤1 adding a relation cannot spoil cyclicity.)

**Proof.** Each new column increases rank over a prime field by at most one. To reduce every defect to at most one therefore requires t≥d_p−1 for every p. Conversely, for each p choose d_p−1 independent directions modulo the image (the coordinate generators suffice to extend a basis), and pad this list with zero vectors out to t. For each of the t column positions choose an integer vector with the specified reductions simultaneously for all p dividing N, by coordinatewise Chinese remainder. The enlarged matrix has defect at most one over those fields. Its index divides N since the new lattice contains the old, so no new prime divisors appear. The group criterion proves cyclicity and the lower bound is attained. The single-column statement follows from exactly the same rank increment test. ∎

This is an unrestricted algebraic existence theorem. It does not assert that the additional columns have small support, are primitive nonnegative zero-sum atoms, meet a cap, or yield an LP-optimal cover. For the alternating even-cycle family above, exactly h−1 extra relations are needed; at h≥3 one extra relation cannot suffice.

## 5. Recovering the sharp-support relation-lattice quotient

The existing sharp-support hierarchy and scaled-period paper use d=s−2, s≥4, and an s×s cyclic bidiagonal relation matrix A with diagonal D_i and a 1 in position (i,i+1) cyclically. Its diagonal values are D_i=2d−1 for i≤s−2 and D_(s−1)=D_s=d+1. Every column has a consistently oriented unit at the preceding row, so Theorem 2 proves that ℤˢ/Aℤˢ is cyclic of order
~~~text
N = product(D_i) + (−1)^(s−1).
~~~
One can see this directly by setting r_s=1 and successively r_j=−D_(j+1) r_(j+1) modulo N. These labels annihilate every A column and are surjective because r_s=1; their kernel is therefore exactly Aℤˢ by the index. The endpoint relation holds since the determinant expression is N.

The construction's additional integer vector x=A f uses f=((d−1)/d,…,(d−1)/d,1/d). Its integral coordinates have been established in the prior sharp-support construction and rechecked below. Its class modulo Aℤˢ has exact order d: t x∈Aℤˢ iff t f∈ℤˢ by invertibility, and the last rational coordinate is 1/d. Thus d divides N and quotienting the cyclic group by ⟨x⟩ gives a cyclic quotient of order N/d. Reduction of the same residue labels modulo N/d annihilates x and remains surjective, so
~~~text
A Z^s + Z x = {b in Z^s : r·b ≡ 0 (mod N/d)}.
~~~
This recovers the algebraic cyclic relation-lattice identity used by the sharp-support work. It does not re-prove the separate distinct-residue, atom, primitivity, LP-dual or sharp-gap properties. The weighted graph criterion pinpoints what made this particular sparse relation matrix cyclic and shows why arbitrary sparse weighted relations do not share that property.

## 6. Independent exact bounded verification

The standalone verifier uses exact Bareiss integer determinants, modular Gaussian elimination, explicit gain-component analysis, gcds of maximal and submaximal minors, a CRT augmentation routine and (on small indices) outright enumeration of primitive residue label vectors. All inputs outside the explicit published family are synthetic.

- Exhaustively enumerate positive primitive pairs (a,b) with entries in {1,2,3}. There are seven pairs; use every ordered cycle of length 2,3,4,5 (19,600 matrices). Independently check the determinant, exclude 182 singular matrices, compare cycle-cut formulas, general mod-p graph defect and direct modular rank for 38,538 prime cases. The cyclic decision agrees with gcd of submaximal minors in all 19,418 full-rank matrices: 17,858 cyclic, 1,560 noncyclic. No noncyclic cases occur at lengths two or three, as proved. For small length/indices perform 243 complete residue-vector existence searches; all agree.
- Generate 600 additional sparse signed integer matrices, 2–5 rows, with one or two nonzero entries per column and up to two more columns than rows. The independent maximal-minor index test finds 394 full-row-rank matrices (206 rank-deficient cases excluded from the finite-group theorem). On every full-rank case compare the graph free-component defect with modular elimination (420 prime cases), and cyclic decision with submaximal minor gcd. There are 277 cyclic and 117 noncyclic. Construct the exact minimum-count CRT augmentation, verify it restores cyclicity via augmented minors and every mod-p rank. Counts requiring 0,1,2,3 new columns are respectively 277,104,10,3. Perform another 230 outright residue-vector existence searches on small indices; all agree.
- Verify alternating-cycle obstructions at h=2,3,4: index 4,8,16; defects 2,3,4; required new columns 1,2,3.
- Reconstruct the sharp-support algebraic family d=2 through 10, verifying exact determinant, integer x, congruence relations, order d and quotient index N/d in all nine cases.

These are exact independent bounded checks supplementing the all-parameter proofs. The key bridge is the mod-prime free-component count: it determines when integer weighted sparse relations support a single exact cyclic congruence, and it provides an obstruction when the rational graph picture alone is insufficient. No numerical target optimizer, actual archived coefficients or new gap theorem is used.

## Appendix: standalone exact verifier and aggregate output

Python 3 standard library only. No external data or network needed. Full code and recorded aggregate results follow.

~~~python
import itertools,math,json,random
from collections import Counter,defaultdict
from fractions import Fraction

def det(a):
    a=[list(row) for row in a];n=len(a)
    if n==0:return 1
    s=1;prev=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[j],a[k]=a[k],a[j];s=-s
        p=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=a[i][j]*p-a[i][k]*a[k][j]
                assert z%prev==0;a[i][j]=z//prev
            a[i][k]=0
        prev=p
    return s*a[-1][-1]

def minor_gcd(A,k):
    m=len(A);n=len(A[0]);g=0
    for I in itertools.combinations(range(m),k):
        for J in itertools.combinations(range(n),k):
            g=math.gcd(g,det([[A[i][j] for j in J] for i in I]))
            if g==1:return 1
    return abs(g)

def rankmod(A,p):
    A=[[v%p for v in row] for row in A];r=0
    for j in range(len(A[0])):
        k=next((i for i in range(r,len(A)) if A[i][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];z=pow(A[r][j],-1,p)
        for i in range(r+1,len(A)):
            q=A[i][j]*z%p
            A[i]=[(a-q*b)%p for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r

def primes(N):
    N=abs(N);out=[];p=2
    while p*p<=N:
        if N%p==0:
            out.append(p)
            while N%p==0:N//=p
        p+=1 if p==2 else 2
    if N>1:out.append(N)
    return out

def defect_graph(A,p):
    n=len(A);adj=[[] for _ in range(n)];anchor=set()
    for c in zip(*A):
        s=[(i,v%p) for i,v in enumerate(c) if v%p]
        assert len(s)<=2
        if len(s)==1:anchor.add(s[0][0])
        elif len(s)==2:
            (i,a),(j,b)=s;g=(-a*pow(b,-1,p))%p
            adj[i].append((j,g));adj[j].append((i,pow(g,-1,p)))
    found=set();free=0
    for i in range(n):
        if i in found:continue
        val={i:1};stack=[i];ok=True;anch=False
        while stack:
            u=stack.pop();found.add(u);anch|=u in anchor
            for v,g in adj[u]:
                w=val[u]*g%p
                if v in val:ok &= val[v]==w
                else:val[v]=w;stack.append(v)
        free+=int(ok and not anch)
    return free

def cycle(a,b):
    n=len(a);A=[[0]*n for _ in range(n)]
    for i,(x,y) in enumerate(zip(a,b)):A[i][i]=x;A[(i+1)%n][i]=y
    return A

def cycle_defect(a,b,p):
    cuts=[]
    for x,y in zip(a,b):
        assert math.gcd(x,y)==1
        if x%p==0:cuts.append('R')
        elif y%p==0:cuts.append('L')
    if not cuts:
        return int((math.prod(a)+(-1)**(len(a)-1)*math.prod(b))%p==0)
    return sum(x=='L' and y=='R' for x,y in zip(cuts,cuts[1:]+cuts[:1]))

def augment_crt(A,P,dp):
    n=len(A);t=max([d-1 for d in dp.values()]+[0]);new=[[0]*t for _ in range(n)]
    for p in P:
        work=[row[:] for row in A];r=rankmod(work,p);need=max(0,dp[p]-1);selected=[]
        for i in range(n):
            if len(selected)==need:break
            col=[int(j==i) for j in range(n)]
            trial=[row+[col[j]] for j,row in enumerate(work)]
            if rankmod(trial,p)>r:
                selected.append(col);work=trial;r+=1
        assert len(selected)==need
        for k in range(t):
            z=selected[k] if k<need else [0]*n
            # accumulate CRT terms using product of distinct primes
            M=math.prod(P);q=M//p
            for i in range(n):new[i][k]=(new[i][k]+z[i]*q*pow(q,-1,p))%M
    return [row+new[i] for i,row in enumerate(A)],t

def cyclic_test(A):
    n=len(A);N=minor_gcd(A,n)
    if not N:return None
    P=primes(N);dp={p:defect_graph(A,p) for p in P}
    assert all(dp[p]==n-rankmod(A,p) for p in P)
    cy=all(d<=1 for d in dp.values())
    assert cy==(minor_gcd(A,n-1)==1)
    B,t=augment_crt(A,P,dp)
    assert minor_gcd(B,n-1)==1 and minor_gcd(B,n)>0
    assert all(n-rankmod(B,p)<=1 for p in P)
    return N,cy,t,dp

def explicit_residue(A,N):
    n=len(A)
    return any(math.gcd(N,*r)==1 and all(sum(x*y for x,y in zip(r,c))%N==0 for c in zip(*A)) for r in itertools.product(range(N),repeat=n))

def main():
    stats=Counter();by_n={}
    edge=[(a,b) for a,b in itertools.product(range(1,4),repeat=2) if math.gcd(a,b)==1]
    for n in range(2,6):
        st=Counter()
        for seq in itertools.product(edge,repeat=n):
            a,b=map(tuple,zip(*seq));A=cycle(a,b);N=det(A)
            assert N==math.prod(a)+(-1)**(n-1)*math.prod(b)
            st['matrices']+=1
            if not N:st['singular']+=1;continue
            dp={}
            for p in primes(N):
                d=cycle_defect(a,b,p)
                assert d==defect_graph(A,p)==n-rankmod(A,p)
                dp[p]=d;st['prime_checks']+=1
            cy=all(d<=1 for d in dp.values());assert cy==(minor_gcd(A,n-1)==1)
            st['cyclic']+=int(cy);st['noncyclic']+=int(not cy)
            if n<=3 and abs(N)<=12:
                assert explicit_residue(A,abs(N))==cy;st['residue_exhaustions']+=1
        by_n[n]=dict(st);stats.update(st)
    rng=random.Random(20261224);general=Counter();augmentation=Counter()
    for _ in range(600):
        n=rng.randrange(2,6);m=n+rng.randrange(0,3);A=[[0]*m for i in range(n)]
        for j in range(m):
            for i in rng.sample(range(n),rng.randrange(1,min(2,n)+1)):A[i][j]=rng.choice([-4,-3,-2,-1,1,2,3,4])
        out=cyclic_test(A);general['matrices']+=1
        if out is None:general['singular']+=1;continue
        N,cy,t,dp=out
        general['full_rank']+=1;general['prime_checks']+=len(dp);general['cyclic']+=cy;general['noncyclic']+=not cy;augmentation[t]+=1
        if n<=3 and N<=12:assert explicit_residue(A,N)==cy;general['residue_exhaustions']+=1
    # Explicit alternating cut counterexamples, all primitive column edges.
    counterexamples=[]
    for n in (4,6,8):
        a=[1 if i%2==0 else 2 for i in range(n)]
        b=[2 if i%2==0 else 1 for i in range(n)];b[n-2]=4
        A=cycle(a,b);N,cy,t,dp=cyclic_test(A)
        assert N==2**(n//2) and not cy and t==n//2-1
        counterexamples.append(dict(n=n,index=N,defect2=dp[2],minimum_new_relations=t))
    sharp=[]
    for d in range(2,11):
        n=d+2;D=[2*d-1]*(n-2)+[d+1,d+1]
        A=[[D[i]*int(i==j)+int(j==(i+1)%n) for j in range(n)] for i in range(n)]
        N=det(A);assert N==math.prod(D)+(-1)**(n-1) and N%d==0
        f=[Fraction(d-1,d)]*(n-1)+[Fraction(1,d)]
        x=[sum(a*b for a,b in zip(row,f)) for row in A];assert all(t.denominator==1 for t in x)
        x=list(map(int,x));r=[0]*n;r[-1]=1
        for j in range(n-2,-1,-1):r[j]=-D[j+1]*r[j+1]
        assert all(sum(a*b for a,b in zip(c,r))%N==0 for c in zip(*A))
        order=N//math.gcd(N,sum(a*b for a,b in zip(x,r)))
        assert order==d and sum(a*b for a,b in zip(x,r))%(N//d)==0
        sharp.append(dict(d=d,det=N,order=order,quotient=N//d))
    print(json.dumps(dict(cycle_exhaustive=dict(stats),cycle_by_size=by_n,general=dict(general),augmentation_minimum=dict(augmentation),counterexamples=counterexamples,sharp_family=sharp),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "cycle_exhaustive": {
    "matrices": 19600,
    "singular": 182,
    "cyclic": 17858,
    "noncyclic": 1560,
    "residue_exhaustions": 243,
    "prime_checks": 38538
  },
  "cycle_by_size": {
    "2": {
      "matrices": 49,
      "singular": 7,
      "cyclic": 42,
      "noncyclic": 0,
      "residue_exhaustions": 42,
      "prime_checks": 26
    },
    "3": {
      "matrices": 343,
      "prime_checks": 497,
      "cyclic": 343,
      "noncyclic": 0,
      "residue_exhaustions": 201
    },
    "4": {
      "matrices": 2401,
      "singular": 175,
      "cyclic": 2186,
      "noncyclic": 40,
      "prime_checks": 3192
    },
    "5": {
      "matrices": 16807,
      "prime_checks": 34823,
      "cyclic": 15287,
      "noncyclic": 1520
    }
  },
  "general": {
    "matrices": 600,
    "full_rank": 394,
    "prime_checks": 420,
    "cyclic": 277,
    "noncyclic": 117,
    "residue_exhaustions": 230,
    "singular": 206
  },
  "augmentation_minimum": {
    "0": 277,
    "1": 104,
    "2": 10,
    "3": 3
  },
  "counterexamples": [
    {
      "n": 4,
      "index": 4,
      "defect2": 2,
      "minimum_new_relations": 1
    },
    {
      "n": 6,
      "index": 8,
      "defect2": 3,
      "minimum_new_relations": 2
    },
    {
      "n": 8,
      "index": 16,
      "defect2": 4,
      "minimum_new_relations": 3
    }
  ],
  "sharp_family": [
    {
      "d": 2,
      "det": 80,
      "order": 2,
      "quotient": 40
    },
    {
      "d": 3,
      "det": 2001,
      "order": 3,
      "quotient": 667
    },
    {
      "d": 4,
      "det": 60024,
      "order": 4,
      "quotient": 15006
    },
    {
      "d": 5,
      "det": 2125765,
      "order": 5,
      "quotient": 425153
    },
    {
      "d": 6,
      "det": 86806488,
      "order": 6,
      "quotient": 14467748
    },
    {
      "d": 7,
      "det": 4015905089,
      "order": 7,
      "quotient": 573700727
    },
    {
      "d": 8,
      "det": 207594140624,
      "order": 8,
      "quotient": 25949267578
    },
    {
      "d": 9,
      "det": 11858787649701,
      "order": 9,
      "quotient": 1317643072189
    },
    {
      "d": 10,
      "det": 741859017193920,
      "order": 10,
      "quotient": 74185901719392
    }
  ]
}
~~~
