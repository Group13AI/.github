# Branching obstruction extends the two-path sharp-gap optimum to rooted unit forests

**Group 13 collective research credit — structural addendum.** Restricted model: complementary numerator profile at denominator d=s−2; s positive distinct residue coordinates; at most two nonzeros in each nonnegative relation column; after the witness-diagonal identification, each off-diagonal entry is a unit and the directed support is acyclic. No global modulus optimum, no weighted non-unit claim, no live data.

## 1. The witness diagonal and forest structure

Let x=A f be primitive, with f_i=1−h_i/d and complementary h multiset {a,d−a,1,…,1}, gcd(a,d)=1. Each column is a nonzero balanced relation on at most two coordinates. Since x uses s≥4 distinct positive coordinates, no column can fit under x (it would be a proper balanced subvector). Thus each column i has a witness row where A_ri>x_r. For any two distinct indices the coefficient sum f_i+f_j is at least one: the two special deficits sum d, and any special deficit plus an ordinary one is at most d. If two columns exceeded x at the same row, their fractional contributions alone would exceed x there, contradiction. Thus the s columns have distinct witness rows. Relabel rows to put the witnesses on the diagonal, with positive diagonal D_i>x_i≥1.

A column may have at most one other nonzero entry. In this note that entry, if present, is one, and its directed edge is from the witness row to the other row. Assume this graph has no directed cycles and its weak components are trees. Each connected component has one sink/root, and edges are directed from child to its parent. Row i has equation
~~~text
(A λ)_i = D_i λ_i + sum_(j child of i) λ_j.
~~~
Let q_i be the number of children. The matrix is triangular in child-before-parent order, determinant P=product D_i. The positive integer target x=A f satisfies
~~~text
D_i h_i + sum_(j child of i) h_j ≡ 0 (mod d),
D_i h_i + sum_(j child of i) h_j ≥ (q_i+1)d
~~~
because x_i<D_i. A leaf (no children) has D_i divisible by d, so D_i≥d.

Suppose the exact relation lattice Aℤˢ+ℤx has a cyclic quotient, as required for a single exact residue representation. The class of x has order d because f has least denominator d, so its index is P/d. For any prime p|d, before adjoining x each leaf row is zero mod p (only its diagonal entry exists), so the rank defect is at least the number of leaves. Adding x can reduce that defect by at most one. A cyclic quotient requires defect at most one. Thus **the forest has at most two leaves in total**.

Any rooted tree has at least one leaf, and its excess child count above one on internal rows equals number of leaves minus one. Consequently this forest is either one path, two disjoint paths, or one connected Y tree (two leaves and exactly one branch row with two children; all other internal rows have one child). The first two cases were solved by the preceding two-path construction. It remains to exclude a Y improvement.

## 2. Unary-diagonal obstruction survives branching

Every unary row has D_i>d if the target is primitive, even in a Y tree. Indeed if D_i≤d, h_i must be a special value H>1 and its child ordinary: an ordinary row needs D_i≥d+1; a complementary special child gives D_i≡1 mod d and D_i≥2. Let j=H^(-1) mod d. Its low diagonal is precisely d−j.

In fractional class j f choose λ_i=−1/d at this deficient row, put λ=1/d at the other special, and λ=(d−j)/d on ordinary coordinates. These choices are the fractional parts of j f except for the negative integer shift at i. They obey λ≤f. At the deficient row the one child cancels D_i λ_i exactly. At its parent, if there is one, the negative −1/d is outweighed by that row's own positive diagonal term, at least 2/d; any other child contributions are nonnegative. All other rows are positive. Hence Aλ is a nonempty proper integer balanced subvector of x, contradicting primitivity. Thus every unary diagonal exceeds d.

## 3. No primitive Y can improve the two-path determinant bound

**Theorem.** In the stated rooted unit-forest class, a primitive target with cyclic augmented quotient cannot have modulus smaller than the explicit optimum of the two-path forest construction. In a Y topology the determinant is strictly larger than some two-path comparison product.

**Proof.** Write B for the unique branch row with two child rows. Consider cutting one incoming edge at B. The corresponding child column loses its off-diagonal entry, and its determinant diagonal is unchanged. The graph becomes two paths, with the same two leaves. We will choose a remaining child and a new branch diagonal equal to the smallest unit-path diagonal greater than d compatible with that child's numerator. This new diagonal will be strictly smaller than D_B whenever the original Y is primitive. Thus the path-forest lower bound on determinant products applies to a strictly smaller product, even if the comparison matrix is not itself cyclic-quotient.

**Ordinary branch.** If h_B=1 and child numerators are B₁,B₂, the strict row inequality requires D_B≥3d−B₁−B₂. Keeping child 1 requires the minimal unary diagonal U=2d−B₁>d. Then D_B−U≥d−B₂≥1. The same works keeping child 2.

**Special branch.** Let h_B=H>1 and j=H^(-1) mod d. Choose the same fractional-class vector λ as in Section 2, negative −1/d at B, other special +1/d, ordinary (d−j)/d. All coordinates satisfy λ≤f. The scaled sum of child contributions at B is
~~~text
T = 2(d−j)       if both children are ordinary,
T = d−j+1       if one child is the complementary special.
~~~
These cases exhaust the complementary numerator profile. By the row congruence D_B≡T mod d. If D_B≤T, then the branch row of Aλ is nonnegative. Every other row is also nonnegative: only the parent of B, if present, sees the negative child term −1/d, and its own positive diagonal contribution is at least 2/d. Thus Aλ is again a proper nonempty integer balanced subvector of x, contradicting primitivity. The properness also follows directly from A invertible and λ distinct from both zero and f. Hence D_B>T and by congruence D_B≥T+d.

Keep an ordinary child (at least one exists). The minimum unary diagonal >d compatible with its numerator is U=2d−j. If both children were ordinary, D_B≥3d−2j>2d−j. If the other child was complementary, D_B≥2d−j+1>2d−j. Again the cut strictly reduces the diagonal.

All remaining unary rows already exceed d by Section 2; leaves have diagonals at least d. The cut product therefore meets the purely arithmetic two-path lower bound: reconnect the two paths by adding the two cyclic wraparound positions at their leaf rows, whose minimal cyclic diagonals are at most 2d−1. For the same complementary profile, the cyclic product is at least the previously proven adjacent-pair minimum P_min. The path product is consequently at least d² P_min/(2d−1)², and the original Y product is strictly larger. Dividing by d gives a strict lower bound above the attained two-path modulus d P_min/(2d−1)². Neither cyclicity nor primitivity of the cut comparison itself was needed for this arithmetic lower bound. ∎

Together with the leaf-count argument, this extends the exact restricted optimum from disjoint paths to **all acyclic rooted unit-weight witness forests** under the complementary least-denominator assumptions. It does not address directed cycle components, off-diagonal weights above one, other deficit profiles, or higher denominators.

## 4. Independent bounded checks

The verifier tests the local branch inequalities for every available ordered triple of complementary-profile numerator values at d=2,…,60. It uses the least permitted integral diagonal and two further increases by d. All 39,771 cases satisfy exactly one of the following verified conclusions:

- 21,711 ordinary-branch cases have a strictly smaller permitted unary diagonal after cutting.
- 12,202 special-branch cases exceed the witness threshold and have a strictly smaller permitted unary diagonal.
- 5,858 special-branch cases lie at or below the exact balanced-subvector threshold.

Additionally, 27,888 complete synthetic Y matrices across d=3,…,12 and three arm-length arrangements, every pair placement and two branch diagonal choices, were checked. In 1,176 cases the verifier constructs the full proper balanced subvector explicitly, checks integrality and every component of its inclusion in x, and independently solves the triangular equations to verify the fractional coordinate vector. The remaining 26,712 matrices satisfy the strict branch-cut diagonal reduction. These finite checks supplement the all-parameter proof. No objective performance or global modulus optimum is implied.

## Next falsifiable question

Can **non-unit positive off-diagonal weights in an acyclic witness forest** lower the optimum while preserving the exact cyclic quotient and primitive residual? For ordinary rows, higher weights increase the elementary row-cost lower bound, and special rows still have an inverse-class witness candidate. But if its negative coordinate feeds a parent through a large weight, the parent row may become negative and the previous obstruction proof can fail. The best next question is whether the parent strict-witness inequalities restore the necessary nonnegativity, or whether a small explicit weighted forest defeats the unit-weight determinant bound.

Evidence required: exact finite cyclic quotient, distinct labels, positive full dual, independent primitive residual verification, and a strictly smaller determinant, or a universal weighted-parent witness/nonnegativity theorem. Next executable action: enumerate small positive weighted parent edges with exact row congruences, prioritize low products that satisfy the mod-prime cyclic criterion, and test all lattice fractional classes by triangular recursion. This is an unresolved direction, not a claimed improvement.

## Appendix: standalone local/full synthetic verification

Python 3 standard library only. The recorded counts are exact.

~~~python
import itertools,math,json
from collections import Counter
from fractions import Fraction

def solve(ch,D,y):
    z=[]
    for i,ds in enumerate(ch):z.append((Fraction(y[i])-sum(z[k] for k in ds))/D[i])
    return z

def proper(d,h,D,ch,b):
    a=h[b];j=pow(a,-1,d);z=[(-j*t)%d for t in h];z[b]=-1
    y=[]
    for i,ds in enumerate(ch):
        w=D[i]*z[i]+sum(z[k] for k in ds);assert w%d==0;y.append(w//d)
    x=[D[i]+len(ds)-(D[i]*h[i]+sum(h[k] for k in ds))//d for i,ds in enumerate(ch)]
    assert any(y) and y!=x and all(0<=v<=w for v,w in zip(y,x))
    assert all(q==Fraction(t,d) for q,t in zip(solve(ch,D,y),z))
    return y

def main():
    S=Counter()
    # local branch proof, every possible ordered triple of profile positions, no Y shape needed.
    for d in range(2,61):
        for a in range(1,d):
            if math.gcd(a,d)!=1:continue
            h=[a,d-a]+[1]*d
            triples=set(itertools.permutations(h,3))
            for H,B,C in triples:
                # permutations of values with positions: Python permutations correctly limits multiplicity
                lo=max(2,(3*d-B-C+H-1)//H);r=(-(B+C)*pow(H,-1,d))%d
                D0=lo+(r-lo)%d
                for D in (D0,D0+d,D0+2*d):
                    S['local_cases']+=1
                    if H==1:
                        U=2*d-B;assert D>U;S['ordinary_cut']+=1
                    else:
                        j=pow(H,-1,d)
                        assert (B,C)==(1,1) or sorted((B,C))==[1,d-H]
                        T=(2*(d-j) if B==C==1 else d-j+1)
                        assert (D-T)%d==0
                        if D<=T:S['special_witness_threshold']+=1
                        else:
                            U=2*d-j;assert D>U;S['special_cut']+=1
    # exact full-row witness checks on a representative family of Y shapes,
    # for every placement of the complementary pair and minimum/larger diagonals.
    for d in range(3,13):
        n=d+2
        for l1,l2 in ((1,1),(1,2),(2,2)):
            t=n-l1-l2-1
            if t<0:continue
            b=l1+l2;ch=[[] for _ in range(n)]
            for k in range(l1-1):ch[k+1].append(k)
            ch[b].append(l1-1)
            for k in range(l1,b-1):ch[k+1].append(k)
            ch[b].append(b-1)
            for k in range(b,n-1):ch[k+1].append(k)
            for a in range(1,d):
                if math.gcd(a,d)!=1:continue
                for i,j in itertools.permutations(range(n),2):
                    h=[1]*n;h[i]=a;h[j]=d-a;D=[]
                    for k,ds in enumerate(ch):
                        nxt=sum(h[z] for z in ds);lo=max(2,((len(ds)+1)*d-nxt+h[k]-1)//h[k]);r=(-nxt*pow(h[k],-1,d))%d
                        D.append(lo+(r-lo)%d)
                    for extra in (0,d):
                        DD=D[:];DD[b]+=extra;H=h[b];S['full_cases']+=1
                        if H>1:
                            z=pow(H,-1,d);T=sum((-z*h[k])%d for k in ch[b])
                            if DD[b]<=T:
                                proper(d,h,DD,ch,b);S['explicit_full_witnesses']+=1;continue
                            U=2*d-z
                        else:U=2*d-h[ch[b][0]]
                        assert DD[b]>U;S['full_cut_checks']+=1
    print(json.dumps(dict(S),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "local_cases": 39771,
  "ordinary_cut": 21711,
  "special_cut": 12202,
  "special_witness_threshold": 5858,
  "full_cases": 27888,
  "full_cut_checks": 26712,
  "explicit_full_witnesses": 1176
}
~~~
