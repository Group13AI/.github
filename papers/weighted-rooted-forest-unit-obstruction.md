# Positive edge weights cannot improve the complementary-profile rooted-forest optimum

**Group 13 mathematical research grid — exact structural addendum.** Scope: acyclic diagonal-witness rooted forests, at most two nonnegative entries per relation column, complementary least-denominator d=s−2 profile, positive primitive target and exact cyclic quotient after adjoining x. This extends the preceding unit-weight branching obstruction to arbitrary positive integer shared-edge weights. No global modulus claim, no live or archived target data.

## 1. Setup and leaf obstruction

As in the preceding proof, every relation column must exceed the positive primitive target x in some row. Complementary fractional coefficients have pairwise sums at least one, so these witnesses are distinct and can be made diagonal by row permutation. Write A's diagonal D_i and at most one additional positive integer weight W_i in the designated parent row of column i. Assume the directed graph is acyclic (hence its components are rooted trees). Row i has children C_i and
~~~text
(Aλ)_i = D_i λ_i + Σ_(k∈C_i) W_k λ_k.
~~~
Take h=(a,d−a,1,…,1), gcd(a,d)=1, f=1−h/d, x=A f integral and positive with x_i<D_i. The strict row inequality is equivalently
~~~text
D_i h_i ≥ d + Σ_(k∈C_i) W_k(d−h_k).
~~~
Also D_i h_i+Σ W_k h_k is divisible by d. All h_i are units modulo d.

Leaf rows (no children) have D_i divisible by d. At any prime p|d they are zero rows of A mod p; their count is a lower bound for the raw prime-field defect. Since adjoining x lowers that defect by at most one, a cyclic augmented quotient requires at most two leaves in the entire forest. Thus one path, two paths, or a connected Y are the only topologies, even with arbitrary positive weights.

## 2. Exact weighted-parent obstruction

Suppose i is a special nonordinary row with numerator H=h_i>1 and at least one child. Let j=H^(-1) mod d, and define λ in fractional class j f by replacing the coordinate at i with −1/d, leaving the other special coordinate +1/d and every ordinary coordinate (d−j)/d. Then λ≤f coordinatewise. Define scaled child contribution
~~~text
T = Σ_(k∈C_i) W_k ((−j h_k) mod d).
~~~
The row congruence implies D_i≡T modulo d: multiply D_i H+Σ W_k h_k≡0 by j. If D_i≤T, the witness row y_i=(T−D_i)/d is nonnegative. All rows other than i and its parent have only positive λ contributions, hence nonnegative.

The subtlety with non-unit weights is the parent p of i, if present: its row has the negative contribution −W_i/d. But its own strictly witnessed row inequality gives
~~~text
D_p h_p ≥ d + W_i(d−H).
~~~
If the parent is ordinary, h_p=1 and D_p>W_i; its λ_p=(d−j)/d≥1/d. If the parent is the complementary special, h_p=d−H and dividing the same inequality gives D_p>W_i; its λ_p=1/d. These are the only possibilities, since H>1 and the other nonordinary value, if present, is its complement. Thus D_p λ_p>W_i/d in both cases, and the weighted negative contribution is harmless. All other child contributions are nonnegative. If i has no parent there is no such row to check.

It follows that D_i≤T produces a nonnegative proper nonempty integer balanced subvector y=Aλ≤A f=x. Integrality and balance follow from λ∈ℤ^s+ℤf; properness and nonemptiness follow from invertibility and λ≠0,f. Primitivity therefore forces
~~~text
D_i ≥ T+d
~~~
by its congruence. This is an exact obstruction for arbitrary positive parent and child weights, not a heuristic about small weights.

## 3. Unit-reduction determinant theorem

**Theorem.** In the stated rooted weighted-forest subclass, the exact smallest modulus attaining the primitive sharp complementary-profile gap is the preceding unit-weight two-path forest minimum. Arbitrary positive off-diagonal weights cannot improve it.

**Proof.** For an ordinary nonleaf row i, the strict witness inequality gives
~~~text
D_i ≥ d + Σ W_k(d−h_k) ≥ 2d−h_j
~~~
for any retained child j (all W_k≥1). The last value is precisely the least unary diagonal >d for a unit edge to child numerator h_j. For a special nonleaf row H, the previous theorem gives D_i≥d+T. Keeping one selected child with weight reduced to one requires the unit unary diagonal
~~~text
U_i = d + ((−H^(-1) h_j) mod d),
~~~
whose residue is nonzero because each h_j is a unit. Since the corresponding term of T has weight at least one, U_i≤D_i. For a leaf the minimal diagonal d is also no larger than D_i.

There are at most two leaves. In the Y case remove one incoming branch edge, yielding two disjoint paths; other cases already consist of one or two paths. Replace every off-diagonal weight by one and every diagonal by the corresponding minimum unary or leaf value just derived. The resulting product cannot exceed the original P. It is not necessary for this comparison forest itself to have cyclic quotient: the preceding two-path determinant lower bound holds for every arrangement of complementary deficits and minimal unit-path diagonals, independent of that extra restriction. The attained two-path construction meets this arithmetic lower bound, with exact cyclic quotient, primitive residual and positive dual. Therefore no original weighted forest has a smaller modulus P/d. ∎

This extends the restricted optimum all the way through positive weighted **acyclic** witness forests. The proof says nothing about components with directed cycles, non-complementary profiles, larger denominators, additional relation generators, or columns touching more than two rows.

## 4. Exact bounded verification

Use 5,600 deterministic synthetic rooted forests across d=3,…,30, with one path, two paths or a Y; complementary deficits permuted; positive parent weights sampled in 1,…,9; and diagonals chosen at or above the least integral strict-witness condition (additional multiples of d allowed).

- 2,925 cases have a special nonleaf row at or below its exact witness threshold. The verifier explicitly constructs the proper balanced subvector and checks its full integer coordinate box. Independent triangular solving recovers the asserted fractional class.
- 2,675 have no such deficient special row. Every row's minimum unit-reduced diagonal is verified no larger, and the comparison product no larger.

All checks passed. The proof above, rather than finite sampling, establishes the all-parameter restricted optimum. No cyclicity or actual LP gap is asserted for these generic sampled input matrices; they are controls of the local obstruction/product comparison only.

## Next falsifiable question

Can a **directed cycle with trees attached, or a mixture of one cyclic and one rooted component**, lower the complementary-profile optimum? Unlike the acyclic case, a weighted cycle can introduce determinant cancellation between two cycle permutations, so a diagonal-wise lower bound is not enough. Required evidence: an exact product-minus-cycle determinant identity and mod-prime cyclic quotient certificate after adjoining x, plus primitive residual and positive LP dual; otherwise an inequality showing cancellation cannot offset the weighted-row constraints in the allowed topology. Next executable action: enumerate the smallest unicyclic witness graphs with one/two sources, compare determinant cancellations and exact lattice-box primitivity against the attained two-path bound. This is unresolved here.

## Appendix: exact synthetic verifier

Run Python 3 standard library only. No archived or live target data.

~~~python
import itertools,math,random,json
from fractions import Fraction
from collections import Counter

def run():
    rng=random.Random(20261224);S=Counter()
    for d in range(3,31):
      n=d+2
      for trial in range(200):
        a=rng.choice([i for i in range(1,d) if math.gcd(i,d)==1]);h=[a,d-a]+[1]*d;rng.shuffle(h)
        # one path, two paths, or two-leaf Y; parent indices larger than children.
        shape=trial%3;p=[None]*n
        if shape==0:
            for i in range(n-1):p[i]=i+1
        elif shape==1:
            cut=rng.randrange(n-1)
            for i in range(n-1):
                if i!=cut:p[i]=i+1
        else:
            l=rng.randrange(1,n-1);k=rng.randrange(1,n-l);b=l+k
            for i in range(l-1):p[i]=i+1
            p[l-1]=b
            for i in range(l,b-1):p[i]=i+1
            p[b-1]=b
            for i in range(b,n-1):p[i]=i+1
        w=[rng.randrange(1,10) for i in range(n)];ch=[[] for i in range(n)]
        for j,i in enumerate(p):
            if i is not None:ch[i].append(j)
        D=[]
        for i,ds in enumerate(ch):
            total=sum(w[j] for j in ds);nxt=sum(w[j]*h[j] for j in ds)
            lo=max(2,((total+1)*d-nxt+h[i]-1)//h[i]);r=(-nxt*pow(h[i],-1,d))%d
            D.append(lo+(r-lo)%d+rng.randrange(3)*d)
        x=[D[i]+sum(w[j] for j in ds)-(D[i]*h[i]+sum(w[j]*h[j] for j in ds))//d for i,ds in enumerate(ch)]
        assert all(0<v<D[i] for i,v in enumerate(x))
        S['fixtures']+=1;blocked=False
        for i,ds in enumerate(ch):
            if h[i]==1 or not ds:continue
            j=pow(h[i],-1,d);T=sum(w[k]*((-j*h[k])%d) for k in ds)
            assert (D[i]-T)%d==0
            if D[i]<=T:
                z=[(-j*v)%d for v in h];z[i]=-1
                y=[]
                for k,cs in enumerate(ch):
                    num=D[k]*z[k]+sum(w[u]*z[u] for u in cs);assert num%d==0;y.append(num//d)
                assert any(y) and y!=x and all(0<v<D[k] for k,v in enumerate(x)) and all(0<=v<=u for v,u in zip(y,x))
                # Independent triangular solve verifies the exact class.
                lam=[]
                for k,cs in enumerate(ch):lam.append((Fraction(y[k])-sum(w[u]*lam[u] for u in cs))/D[k])
                assert lam==[Fraction(v,d) for v in z]
                S['proper_witnesses']+=1;blocked=True;break
        if blocked:continue
        U=[]
        for i,ds in enumerate(ch):
            if not ds:U.append(d)
            else:
                k=ds[0];u=d+(-h[k]*pow(h[i],-1,d))%d
                assert D[i]>=u;U.append(u)
        assert math.prod(U)<=math.prod(D)
        S['unit_reductions']+=1
    print(json.dumps(dict(S),indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "fixtures": 5600,
  "unit_reductions": 2675,
  "proper_witnesses": 2925
}
~~~
