# Minimal-denominator primitive sharp residuals have a forced complementary fractional profile

**Group 13 mathematical research grid — exact structural theorem.** Scope: primitive balanced residuals on sharp support size s with a least-denominator rational optimum d=s−2. This resolves the complementary-profile question left open by the earlier determinant note. The profile theorem is independent of relation-matrix column sparsity. The final application to the sparse cyclic-quotient model is explicitly restricted. No global optimal modulus, external priority claim, archived factors or live optimizer action.

## 1. Statement

Let X be a primitive balanced multiset on s=d+2 distinct nonzero support residues, d≥2. Suppose its real primitive-atom configuration LP has optimum at least d, and an optimal vertex is represented by s strictly fractional positive atom coefficients f_i∈(0,1) of least common denominator **exactly d**:
~~~text
X = Σ_i f_i A_i,    f_i = 1 − h_i/d,
h_i ∈ {1,…,d−1}.
~~~
Here A_i is a nonempty primitive balanced residue multiset. Then necessarily
~~~text
Σ f_i = d,
{h_i} = {a, d−a, 1, …, 1}
~~~
as an unordered multiset, for some 1≤a<d with gcd(a,d)=1, and d ordinary ones. The case a=1 includes only one nonordinary numerator for d>2; at d=2 all four values are one.

In the sharp-support setting the hypotheses on s fractional positive coefficients follow from the earlier complementary rounding upper bound and optimal-vertex support argument: primitive I=1, sharp gap s−3 imply floor L=s−2=d, and all s positive columns must be fractional. The new theorem assumes the least denominator is the lower-bound case d; it does not assert every sharp primitive residual has that denominator.

## 2. Exact strict-carry partition

Since Σf_i≥d, Σh_i≤d(s−d)=2d. For t=0,…,d−1 let q_i(t)={t h_i/d}. Call t good if every q_i(t)≤f_i. For a good t, the combination
~~~text
Y_t = Σ_i q_i(t) A_i
    = t(Σ_i A_i − X) − Σ_i floor(t h_i/d) A_i
~~~
is an integer balanced nonnegative submultiset of X. The first expression gives its nonnegativity and box condition, the second integrality and balance. Since all A_i are nonempty and coefficients are nonnegative, Y_t=0 requires all q_i=0, and Y_t=X requires all q_i=f_i. The least denominator d implies these occur only at t=0 and t=d−1 respectively: in the latter case (t+1)h_i≡0 mod d for all i. Thus primitivity says that only t=0,d−1 are good.

Define the strict carry set for a numerator h by
~~~text
B_h = { t ∈ {1,…,d−2}: t h mod d > d−h }.
~~~
Every interior t must be covered by at least one B_(h_i). For g=gcd(h,d), over the full t range {0,…,d−1}, the residues t h mod d run through all multiples of g each g times. The strict ones greater than d−h number h−g; neither endpoint is bad. Hence
~~~text
d−2 ≤ |union_i B_(h_i)|
    ≤ Σ_i (h_i−gcd(h_i,d))
    ≤ Σ_i h_i−s
    ≤ 2d−(d+2)=d−2.
~~~
All inequalities are equalities. It follows that Σh_i=2d, hence Σf_i=d, every h_i is coprime to d, and the nonempty strict carry sets are pairwise disjoint and partition the entire interior. Repeated h>1 is impossible, since B_h then has h−1>0 elements.

These equalities, already identified in the earlier minimum-denominator argument, impose stronger structure than just the count of distinct numerators. The following containment lemma resolves it.

## 3. Strict carry-set containment is divisibility in the lower half

**Lemma.** Let h,a be coprime to d, with 2≤h≤a<d/2. Then
~~~text
B_h ⊆ B_a   if and only if   h divides a.
~~~

**Proof.** Shift each carry time by one: q=t+1. Since h is a unit, the condition t h mod d>d−h is equivalent to
~~~text
0 < q h mod d < h.
~~~
This holds over q=1,…,d−1 (q=1 is never selected). Multiplication by h modulo d is a bijection. Thus B_h⊆B_a is equivalent to the following exact range condition: for every k=1,…,h−1,
~~~text
0 < k c mod d < a,
c = a h^(-1) mod d, taken in {1,…,d−1}.
~~~
In particular 0<c<a from k=1. Every consecutive residue k c mod d lies below a; adding c<a cannot wrap around d, because 2a<d. By induction these residues are the actual integers k c, with (h−1)c<a. Then h c<2a<d. Since h c≡a mod d, it follows that h c=a as ordinary integers. Therefore h divides a.

Conversely if h divides a, c=a/h is an integer, and for every k=1,…,h−1 we have 0<k c<a<d. This implies the stated containment. ∎

A useful strengthening is obtained when h is a **proper** divisor of a: then c=a/h≥2, and the a-mapped residues of the shifted carry set B_h are exactly c,2c,…,(h−1)c. In particular they never contain residue one. This exact missing point will rule out every proper subdivision of a carry set.

The lower-half hypothesis is essential to the proof's no-wrap step; no general containment claim outside that range is made. For coprime h, an equivalent direct description is B_h={floor(k d/h):k=1,…,h−1}, because the strict carry occurs precisely when the step from t h/d to (t+1)h/d crosses a noninteger interior threshold. The proof above avoids any assumption about general Beatty-set partitions.

## 4. Forced complementary form

For d=2 the allowed numerator range has only 1, so the conclusion is immediate. Suppose d≥3.

The interior time t=1 is bad at h exactly when h>d/2. Because the bad sets partition the interior, there is **exactly one** numerator b>d/2. Let a=d−b, so a is a unit and 1≤a<d/2.

For each interior t, the residue r=t a mod d is neither zero nor d−a. The first exclusion follows from coprimality; the second would require t=d−1. Since b=d−a, the residue t b mod d is d−r. Thus
~~~text
t ∈ B_a iff r>d−a,
t ∈ B_b iff d−r>a iff r<d−a.
~~~
Therefore B_a and B_b partition the interior. All other nonempty carry sets must be contained in B_a and themselves partition B_a.

If a=1, B_a is empty, so all the remaining numerators equal one; this is the claimed complementary profile. If a>1, any other numerator h>1 has |B_h|=h−1≤|B_a|=a−1, hence h≤a, so the containment lemma applies. Every such h divides a. Now take the shifted carry point q=a^(-1) mod d, whose a-residue is one, and corresponding t=q−1. Since a>1, q≠1 and this point is in B_a. Every proper divisor h<a fails to cover it by the strengthened containment observation. Therefore some h=a must occur. Its carry set is all of B_a, so disjointness excludes every other h>1 except the designated b. The remaining d entries equal one. This proves the theorem. ∎

Conversely the complementary numerator profile always has this exact strict-carry partition: h=a and b=d−a give the two complementary interior sets, and all ordinary numerator-one sets are empty. This converse is a statement about the necessary profile/coverage criterion, not a general construction of residue atoms.

## 5. Consequence for the sparse cyclic-quotient optimum

The previous functional-cycle obstruction theorem established the exact minimum modulus within the following model: square nonnegative full-rank relation A, each column having at most two nonzeros, primitive residual x=A f on s=d+2 distinct nonzero residue labels, complementary least-denominator profile, and exact cyclic lattice Λ=A Z^s+Zx. Its attained minimum is the two-path forest construction
~~~text
m_min = min_{a unit mod d} d(d+a)(d+1)(d+u)(2d−1)^(d−3), d≥3,
u = −a^(-1) mod d;
m_min=18 at d=2.
~~~
The present theorem removes the complementary-profile **assumption** from that restricted optimality result: for every primitive sharp residual with a least-denominator d optimal vertex in this sparse relation model, the profile is forced, so the same exact optimum applies. In fact if the s columns are independent and the residual relation lattice is exactly the original cyclic kernel, the earlier model applies without modification.

The profile theorem itself allows atom columns with larger support, so it is compatible with the separate star-core construction whose hub touches more than two rows. That larger-support topology is outside the determinant optimum. Also, arbitrary sparse optimal vertices may generate a proper sublattice of the full relation lattice even after adjoining x; the present determinant optimum requires the exact augmented relation-lattice hypothesis, not merely existence of some congruence annihilating its columns. Larger least denominators are not characterized here.

## 6. Independent bounded verification

The standalone verifier uses integer bitsets to represent carry sets, direct modular remainders, independent floor-set construction and direct exhaustive profile checks.

- For d=2,…,512, compare the floor-set representation with the direct strict carry condition for the units below d/2, and verify complementarity against the upper-half unit d−a. All 39,925 complement checks pass.
- For every 2≤h≤a<d/2 with both units in that range, compare carry-set containment to ordinary divisibility. All 2,385,239 ordered containment checks match, including 129,927 contained pairs. For each contained pair directly verify its shifted residue multiplier c=a/h and its full interval of k values.
- For every a>1 in that range, form the union of all proper contained carry sets and independently verify that the shifted residue-one point of B_a is absent. All 39,415 such proper-union checks pass.
- Exhaust every numerator multiset with s=d+2 entries and total excess Σ(h_i−1)≤d−2 for d=2,…,34, using integer partitions to enumerate the multisets, without assuming equality of the total deficit or coprimality. Directly enumerate all good times modulo d, retaining only least-denominator d profiles with exactly good times 0,d−1. Of 217,270 profiles tested, 180 meet the criterion. Every one has total numerator sum 2d, unit numerators and the predicted complementary form.

These are finite independent controls supplementary to the all-parameter proof. In particular the theorem does not rest on the earlier finite noncomplementary-profile search. No live optimizer, archived factors or empirical objective ranking was involved.

## Next falsifiable question

Does the next possible least denominator D=d+1 already permit a smaller sparse sharp-support cyclic modulus, or is the optimum still forced by a near-complementary profile? The carry-count argument then has only one unit of slack: Σh_i≤2D, s=D+1, and D−2 interior times must be covered. It allows a precisely bounded combination of gcd losses, overlap and deficit slack. The required evidence is either a classification of these one-slack carry profiles plus an exact sparse determinant/primitive/dual obstruction, or a concrete profile and smaller modulus with independently checked exact lattice, primitive residual and full LP dual. Next executable action: exhaust and classify strict carry covers at D=d+1, separating deficit sum 2D−1 from 2D and tracking gcd loss/overlap; then test only the nontrivial surviving templates with exact box and dual certificates. This is open in the present note.

## Appendix: standalone exact verifier and output

Python 3 standard library only.

~~~python
import math,json
from collections import Counter

def partitions(n,lo=1):
    if not n:yield ();return
    for k in range(lo,n+1):
        for p in partitions(n-k,k):yield (k,)+p

def mask_direct(d,h):
    return sum(1<<t for t in range(1,d-1) if t*h%d>d-h)

def mask_floor(d,h):
    return sum(1<<(k*d//h) for k in range(1,h))

def main():
    C=Counter();examples=[]
    for d in range(2,513):
        half=[a for a in range(1,(d+1)//2) if math.gcd(a,d)==1]
        masks={a:mask_floor(d,a) for a in half}
        full=sum(1<<t for t in range(1,d-1))
        for a in half:
            assert masks[a]==mask_direct(d,a)
            b=d-a;B=mask_direct(d,b)
            assert not(B&masks[a]) and B|masks[a]==full
            C['complement_checks']+=1
            if a==1:continue
            union=0
            for h in half:
                if not 2<=h<=a:continue
                contained=not(masks[h]&~masks[a])
                assert contained==(a%h==0)
                C['containment_pairs']+=1
                if contained:
                    c=a*pow(h,-1,d)%d
                    assert c==a//h
                    # Direct shifted carry range check, independent of floor formula.
                    assert all(0<(k*c)%d<a for k in range(1,h))
                    C['contained_pairs']+=1
                    if h<a:union|=masks[h]
            # Test inability of every proper available subset to cover:
            # q=a^-1 has a-residue one, t=q-1.
            t=pow(a,-1,d)-1
            assert (masks[a]>>t)&1 and not((union>>t)&1)
            C['proper_union_checks']+=1
        if d==2:
            assert full==0
    P=Counter();summary=[]
    # Exhaust all nonnegative excess sums <=d-2, not assuming sum=2d
    # or coprimality. Test direct good-time condition first.
    for d in range(2,35):
        s=d+2;st=Counter()
        for excess in range(d-1):
            for p in partitions(excess):
                st['profiles']+=1
                h=[k+1 for k in p]+[1]*(s-len(p))
                if any(k>=d for k in h):continue
                good=[t for t in range(d) if all(t*k%d<=d-k for k in h)]
                # Restrict to least denominator d; actual numerator gcd.
                if math.gcd(d,*h)!=1 or good!=[0,d-1]:continue
                st['admissible']+=1
                assert sum(h)==2*d and all(math.gcd(k,d)==1 for k in h)
                assert len(p)<=2
                non=[k for k in h if k>1]
                if len(non)==2:assert sum(non)==d
                elif len(non)==1:assert non[0]==d-1
                else:assert d==2
                z=0
                for k in h:
                    B=mask_direct(d,k);assert not(z&B);z|=B
                assert z.bit_count()==d-2
        expected=1 if d==2 else sum(math.gcd(a,d)==1 for a in range(1,(d+1)//2))
        assert st['admissible']==expected
        P.update(st);summary.append(dict(d=d,**dict(st)))
    print(json.dumps(dict(containment=dict(C),profile_exhaustive=dict(P),profile_by_d=summary),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "containment": {
    "complement_checks": 39925,
    "containment_pairs": 2385239,
    "contained_pairs": 129927,
    "proper_union_checks": 39415
  },
  "profile_exhaustive": {
    "profiles": 217270,
    "admissible": 180
  },
  "profile_by_d": [
    {
      "d": 2,
      "profiles": 1,
      "admissible": 1
    },
    {
      "d": 3,
      "profiles": 2,
      "admissible": 1
    },
    {
      "d": 4,
      "profiles": 4,
      "admissible": 1
    },
    {
      "d": 5,
      "profiles": 7,
      "admissible": 2
    },
    {
      "d": 6,
      "profiles": 12,
      "admissible": 1
    },
    {
      "d": 7,
      "profiles": 19,
      "admissible": 3
    },
    {
      "d": 8,
      "profiles": 30,
      "admissible": 2
    },
    {
      "d": 9,
      "profiles": 45,
      "admissible": 3
    },
    {
      "d": 10,
      "profiles": 67,
      "admissible": 2
    },
    {
      "d": 11,
      "profiles": 97,
      "admissible": 5
    },
    {
      "d": 12,
      "profiles": 139,
      "admissible": 2
    },
    {
      "d": 13,
      "profiles": 195,
      "admissible": 6
    },
    {
      "d": 14,
      "profiles": 272,
      "admissible": 3
    },
    {
      "d": 15,
      "profiles": 373,
      "admissible": 4
    },
    {
      "d": 16,
      "profiles": 508,
      "admissible": 4
    },
    {
      "d": 17,
      "profiles": 684,
      "admissible": 8
    },
    {
      "d": 18,
      "profiles": 915,
      "admissible": 3
    },
    {
      "d": 19,
      "profiles": 1212,
      "admissible": 9
    },
    {
      "d": 20,
      "profiles": 1597,
      "admissible": 4
    },
    {
      "d": 21,
      "profiles": 2087,
      "admissible": 6
    },
    {
      "d": 22,
      "profiles": 2714,
      "admissible": 5
    },
    {
      "d": 23,
      "profiles": 3506,
      "admissible": 11
    },
    {
      "d": 24,
      "profiles": 4508,
      "admissible": 4
    },
    {
      "d": 25,
      "profiles": 5763,
      "admissible": 10
    },
    {
      "d": 26,
      "profiles": 7338,
      "admissible": 6
    },
    {
      "d": 27,
      "profiles": 9296,
      "admissible": 9
    },
    {
      "d": 28,
      "profiles": 11732,
      "admissible": 6
    },
    {
      "d": 29,
      "profiles": 14742,
      "admissible": 14
    },
    {
      "d": 30,
      "profiles": 18460,
      "admissible": 4
    },
    {
      "d": 31,
      "profiles": 23025,
      "admissible": 15
    },
    {
      "d": 32,
      "profiles": 28629,
      "admissible": 8
    },
    {
      "d": 33,
      "profiles": 35471,
      "admissible": 10
    },
    {
      "d": 34,
      "profiles": 43820,
      "admissible": 8
    }
  ]
}
~~~
