# Determinant obstruction and exact complementary-profile optimum in sharp cyclic relations

**Group 13 mathematical research grid — constructive bridge note.** Scope: unit-off-diagonal cyclic bidiagonal relation matrices, primitive residuals, and minimal-denominator sharp-support LP covers. This follows the published sharp-support hierarchy, complementary-pair smaller-modulus construction, and the weighted relation-graph cyclic-quotient criterion. No live or archived target data, and no claim of optimum among arbitrary cyclic-modulus multisets or arbitrary sparse relation matrices.

## 1. Restricted relation model

Let d≥2, s=d+2. Consider the s×s positive-diagonal cyclic bidiagonal matrix A with row formula
~~~text
(A λ)_i = D_i λ_i + λ_(i+1),
~~~
where every D_i is a positive integer and indices are cyclic. Its determinant N is P+(-1)^(s−1), P=product D_i. The model uses a fractional profile

~~~text
f_i = 1 − h_i/d,  h_i ∈ {1,…,d−1},
sum f_i = d,    sum h_i = 2d.
~~~

Assume f has least denominator d, x=A f is positive integral, and the support labels are defined by r_s=1, r_j=−D_(j+1) r_(j+1) signed, reduced modulo m=N/d when N>0. Consistent unit edge orientations ensure the quotient of A is cyclic, as in the preceding cyclic-quotient theorem. More directly r annihilates every column modulo N and is surjective since r_s=1, so ker(r mod N)=Aℤˢ. The order of x in that quotient is exactly d by invertibility and the denominator of f, hence d divides N and
~~~text
Λ = A Z^s + Z x = {b : r·b ≡ 0 (mod m)}.
~~~
This is the specific relation-lattice construction to be analyzed. Distinct nonzero residue labels are required when claiming sharp support size s.

A primitive positive residual x cannot contain any column atom A_i as a proper submultiset. Independently of atom minimality, the column is a nonzero balanced relation on only two rows. Since x is positive across all s≥4 distinct coordinates, if x_i≥D_i it contains the entire column A_i (its other entry is 1 in the preceding row), and the support difference is proper. Therefore a necessary condition is
~~~text
0 < x_i < D_i.
~~~
In particular D_i≥2, so N>0. Integrality and this strict upper bound are equivalent to the row deficit satisfying
~~~text
D_i h_i + h_(i+1) is divisible by d and at least 2d.
~~~

## 2. General minimal-denominator determinant obstruction

**Theorem 1.** In this restricted model, primitivity of x forces every h_i coprime to d, and the nonordinary numerators h_i>1 are pairwise distinct. If r is their number, then
~~~text
r(r+1)/2 ≤ d−2,
P ≥ product_i ((2d−h_i)/h_i) ≥ (2d−1)^(d+2−r).
~~~
In particular, if M_d is the smallest attainable modulus within the primitive-sharp model described above, then
~~~text
log M_d = d log(2d) + O(sqrt(d) log d).
~~~
Thus its leading superexponential scale cannot be reduced by changing the cyclic diagonal or the numerator profile at the **same least denominator d and unit off-diagonal structure**. This is not a lower bound for general cyclic configurations.

**Proof.** For t=0,…,d−1 put q_i(t)={t h_i/d}. If q(t)≤f coordinatewise, then A q(t) is an integer balanced vector in [0,x]: integrality and membership in Λ follow since q(t)=t(1−f) minus an integer vector, so A q(t)=t(A1−x) minus an integer column combination. Nonnegativity and the box follow from A≥0. The least denominator d and positivity of the columns imply this vector is zero only when t=0 and equals x only when t=d−1. Hence each of t=1,…,d−2 must be bad in at least one coordinate, where bad means t h_i mod d > d−h_i.

For fixed h, put g=gcd(h,d). The residues t h mod d are all multiples of g, each repeated g times, so the number of strict bad times in the full t range is h−g. (Neither endpoint t=0,d−1 is bad.) Summing across coordinates gives at most sum h_i−s=2d−(d+2)=d−2. To cover all d−2 interior times every inequality must be equality: gcd(h_i,d)=1 individually, and the bad sets must be pairwise disjoint. For h>1 its bad set is nonempty; repeated such h would repeat its bad set and violate disjointness. Distinct positive excesses h_i−1 have total sum d−2, at least 1+2+…+r. This proves the count bound.

The necessary strict row bounds above give D_i≥(2d−h_(i+1))/h_i. Multiplication permutes the successor numerators and proves the product bound. For h_i=1 its factor is 2d−1; for 1<h_i<d its factor is greater than one. At least s−r coordinates have h_i=1. Thus P≥(2d−1)^(s−r), with r=O(sqrt(d)). As m=(P±1)/d, this gives log m≥d log(2d)−O(sqrt(d) log d). The existing sharp-support family has product (2d−1)^d(d+1)^2 and satisfies all model requirements, giving log M_d≤d log(2d)+O(log d). Combining proves the claimed scale. ∎

This improves understanding of the determinant tradeoff in this particular algebraic model, although the general primitive sharp-target lower bound is only quadratic in the support size. It does not establish that all numerator profiles with disjoint bad sets are complementary-pair profiles. The finite profile search below finds only those profiles over its bounded range, not a general classification.

## 3. Complementary-pair subclass: primitivity iff every diagonal exceeds d

Fix a complementary pair a,b=d−a with gcd(a,d)=1. Take the cyclic numerator profile h consisting of a,b and d ordinary ones, in any cyclic positions. Cases a=1 or b=1 are allowed, so one special value then coincides with the ordinary ones. Suppose D_i≥2 satisfies the integrality and strict row bounds, and x,r,m are as in Section 1.

**Theorem 2.** The lattice residual x has no proper nonempty balanced subvector iff all D_i>d. Whenever all D_i>d, its labels are distinct and nonzero, its exact configuration LP optimum is d and integer optimum is one; the support-sharp floor gap d−1=s−3 is attained. Whenever some D_i≤d, an explicit proper balanced subvector exists, despite the algebraic lattice still having a cyclic quotient and the same exact positive configuration dual value d.

### Necessity and explicit obstruction

An ordinary row with h_i=1 must have D_i≥2d−h_(i+1)≥d+1 by the strict row bound. Thus a deficient row i must have special h_i=a>1 (rename the pair as needed). If its successor is the other special value b=d−a, its row congruence gives D_i≡1 mod d. Since D_i≥2, this implies D_i≥d+1, impossible for a deficient row. Consequently the successor of the deficient row is ordinary. Let j=a^(-1) mod d, chosen in {1,…,d−1}. The row congruence then gives D_i≡−j mod d; since D_i≤d, it is exactly D_i=d−j, with j≥2.

Take the fractional class j f modulo the integer lattice. Its ordinary coordinates equal (d−j)/d, its other special coordinate equals 1/d, and its deficient coordinate equals (d−1)/d. Replace just the deficient coordinate by the equivalent negative representative −1/d. Call this rational vector λ. It belongs to ℤˢ+ℤf and λ≤f coordinatewise. The deficient row of y=Aλ is exactly
~~~text
D_i (−1/d) + (d−j)/d = 0.
~~~
The preceding row is nonnegative because its positive λ coordinate is at least 1/d, its diagonal is at least two and its successor is −1/d. All other rows are positive because both their coordinates are positive. Since A≥0, y≤x. Also y is integral, balanced, nonzero and proper, by the lattice identity; its deficient row is zero while x_i>0. Thus x is not primitive. This witness works irrespective of the other diagonal values, including any further deficient rows.

### Sufficiency

Assume D_min≥d+1 and let F=max f_i=(d−1)/d. Write any balanced subvector y∈[0,x] as y=Aλ with λ∈ℤˢ+ℤf. If min λ=−t<0, its minimizing row gives max λ≥D_min t. At a maximizing row y≤x gives max λ≤F(1+1/D_min)+t/D_min. Hence t≤F/(D_min−1)<1/d. Since every λ coordinate lies in (1/d)ℤ, this contradicts negativity. Thus λ≥0.

The integral class has no nonzero feasible λ because some coordinate ≥1 would exceed the corresponding strict row bound. Class one has fractional parts f, so nonnegativity yields λ≥f, and any positive integer part exceeds x in its corresponding row. For class j with 2≤j≤d−1, the two special fractional coordinates are nonzero, sum one, and differ from their class-one pair since gcd(a,d)=1. One exceeds its f coordinate by at least 1/d. Any integer parts are nonnegative. At that row i,
~~~text
y_i−x_i = D_i(λ_i−f_i)+(λ_(i+1)−f_(i+1)) > D_i/d−1 > 0,
~~~
contradicting y≤x. Thus only zero and full x remain. This is the existing sufficient primitivity argument, generalized here to all diagonal values above d and combined with an exact necessity result.

The signed label magnitudes strictly decrease, and the largest two have sum P(D_2+1)/(D_1D_2). Since D_1,D_2≥d+1, the difference D_1D_2−d(D_2+1) is at least one, and multiplying by P/(D_1D_2)>1 yields this largest-two sum strictly below (P−1)/d≤m. All magnitudes and all nonzero differences are below m, so the projected labels are distinct and nonzero.

### Exact LP value, including the failing primitive cases

For all diagonals ≥2, the unique rational solution z of Aᵀ z=1 is strictly positive: if its minimum is −t≤0, the previous coordinate in its column equation is at least 1+D_min t, while a maximizing equation bounds the maximum by (1+t)/D_min, impossible for D_min≥2. Every nonempty nonnegative balanced vector c=Aλ has cost z·c=sum λ_i, which is a positive integer because λ∈ℤˢ+ℤf and sum f_i=d. Therefore z is a valid full primitive-atom configuration LP dual whenever the labels are distinct and nonzero; each nonnegative column A_i has price one and is primitive. The fractional cover f gives value d and z·x=d gives the matching upper bound. For any deficient instance with distinct nonzero labels, this proves L(X)=d **even though the explicit proper balanced subvector gives I(X)≥2**. Hence its floor gap is at most d−2, not the sharp gap d−1. Cyclic quotient and positive dual alone do not imply the sharp primitive residual.

## 4. Exact determinant optimum within the complementary subclass

By Theorem 2, sharp primitivity requires every D_i>d. Since each h_i is coprime to d, the minimum such D_i satisfying its congruence is d plus the unique nonzero residue of −h_(i+1) h_i^(-1) modulo d. Taking larger congruent values only increases P. These minima automatically satisfy the strict row bounds.

Put u=−a^(-1) mod d in {1,…,d−1}; then b=d−a has corresponding inverse residue d−u. If both special values exceed one, there are two arrangement types up to rotation.

- Adjacent with b followed by a: product
~~~text
P_ab = (d+u)(d+a)(d+1)(2d−1)^(d−1).
~~~
The adjacent reverse order has
~~~text
P_ba = (2d−u)(2d−a)(d+1)(2d−1)^(d−1).
~~~
- Separated by at least one ordinary coordinate on both sides: product
~~~text
P_sep = (d+u)(2d−u)(d+a)(2d−a)(2d−1)^(d−2).
~~~

These formulas follow by multiplying the minimum diagonal in each row: special→ordinary gives d+u or 2d−u, special→complement gives d+1, ordinary→special gives 2d−a or d+a, ordinary→ordinary gives 2d−1. For each t∈{1,…,d−1},
~~~text
(d+t)(2d−t) ≥ (d+1)(2d−1)
~~~
(the difference is (t−1)(d−1−t)). Hence
~~~text
(P_sep/P_ab)(P_sep/P_ba) ≥ 1,
~~~
so P_sep is no smaller than at least one adjacent arrangement, and thus no smaller than the better adjacent choice. If a or b equals one there is only one nonordinary numerator, and rotations produce the original product (2d−1)^d(d+1)^2; the adjacent formula already includes this case.

**Theorem 3.** Over all cyclic positions and all positive integer diagonals giving a primitive residual and exact sharp gap in the complementary numerator subclass, the minimum modulus is
~~~text
min_{1≤a<d, gcd(a,d)=1}
  [(d+u)(d+a)(d+1)(2d−1)^(d−1) + (−1)^(d+1)]/d,
  u = −a^(-1) mod d.
~~~
This is exactly the best of the already published complementary-pair sufficient moduli. No smaller diagonal or separated arrangement can improve it while preserving primitivity. This is a restricted optimality theorem, not global optimality among all numerator profiles, other denominators, weighted off-diagonal matrices, or arbitrary sparse finite cyclic relations.

## 5. Exact independent bounded checks

The standalone verifier uses standard-library integers and Fractions. It includes the following controls.

- Enumerate all 215,308 integer partitions of d−2 across d=2,…,42, interpreting the parts as the multiset of positive excesses h_i−1 and filling the remaining coordinates with ones. Directly test every interior bad time, then verify coprimality, disjointness and distinctness on every surviving profile. There are 271 surviving profiles in this range, all complementary-pair profiles. This is a finite negative search for other profiles, not a proof that no others exist at larger d.
- For d=2,…,20, every coprime complementary value a, and every separation k of the two special positions, compare two diagonal rules: the smallest positive diagonal satisfying the strict integral row conditions with D_i≥2, and the smallest such diagonal strictly above d. There are 3,742 matrices. Verify primitivity independently by enumerating all fractional classes and all integer parts allowed by the row box. For this verifier the same min/max argument gives −1<λ_i<2 for D_min≥2; enumerate every fractional representative plus integer part −1,0,1 and check each row exactly. All 3,742 cases agree with Theorem 2: 2,370 primitive/sharp, 1,372 nonprimitive with the explicit obstruction witness. Independently enumerate all target subvectors in the 42 smallest cases (d≤4); all agree. Check exact positive dual and cover price d in every case, including deficient controls.
- Independently minimize determinant over all cyclic separations and coprime a with D_i>d for d=2,…,60, totaling 45,331 evaluated matrices; the minimum equals Theorem 3 for every d.

**Concrete failed low-modulus control:** d=5, h=(2,1,3,1,1,1,1), D=(7,7,3,9,9,9,8), modulus 171461, labels (122472,153965,5832,170813,72,171453,1), counts x=(5,6,2,8,8,8,7). The proper balanced subvector is y=(2,4,0,6,6,6,5). This is strictly smaller than the best valid complementary modulus 385787 at d=5 and retains cyclic relation quotient, positive dual and L=5, but fails primitivity, so it cannot realize the support-sharp gap four by this residual.

The constructive path to improving the earlier sufficient moduli is therefore constrained: one must leave at least one of the proven restrictions (complementary deficit profile at denominator d, unit-off-diagonal cycle, or this precise fractional residual model). The general lower bound shows even a different profile at the same minimum denominator cannot change the leading superexponential scale within this matrix class. No unverified extension is claimed.

## Appendix: executable exact replay

Run with Python 3 standard library only. All calculations in the verifier are exact integer or rational; the full source and aggregate output follow.

~~~python
import itertools,math,json
from collections import Counter
from fractions import Fraction

def partitions(n,lo=1):
    if n==0:yield ()
    for i in range(lo,n+1):
        for p in partitions(n-i,i):yield (i,)+p

def profiles():
    stats=Counter();per=[]
    for d in range(2,43):
        B={h:sum(1<<t for t in range(1,d-1) if t*h%d>d-h) for h in range(1,d) if math.gcd(h,d)==1}
        st=Counter()
        for P in partitions(d-2):
            st['partitions']+=1
            H=tuple(v+1 for v in P)+(1,)*(d+2-len(P))
            assert sum(H)==2*d
            if any(h>=d for h in H):continue
            # Direct good-time test without assuming coprimality/disjointness.
            if any(all(t*h%d<=d-h for h in H) for t in range(1,d-1)):continue
            st['good_profiles']+=1
            assert all(h in B for h in H)
            mask=0
            for h in H:
                assert mask&B[h]==0;mask|=B[h]
            assert mask.bit_count()==d-2
            assert len(P)*(len(P)+1)//2<=d-2
            comp=len(P)<=2 # if no or one excess, profile has a=1 or d=2
            if not comp:st['noncomplementary']+=1
        stats.update(st);per.append(dict(d=d,**dict(st)))
    return dict(stats),per

def solve(A,b):
    n=len(A);M=[list(map(Fraction,row))+[Fraction(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[i],M[j]=M[j],M[i];v=M[j][j];M[j]=[u/v for u in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[u-v*w for u,w in zip(M[i],M[j])]
    return [row[-1] for row in M]

def make(d,a,k,strict,extra=None):
    s=d+2;h=[a]+[1]*k+[d-a]+[1]*(d-k);D=[]
    for i,t in enumerate(h):
        u=h[(i+1)%s];r=(-u*pow(t,-1,d))%d
        lo=max(d+1 if strict else 2,(2*d-u+t-1)//t)
        D.append(lo+(r-lo)%d)
    if extra is not None:D[extra]+=d
    P=math.prod(D);N=P+(-1)**(s-1);assert N%d==0;m=N//d
    x=[D[i]+1-(D[i]*h[i]+h[(i+1)%s])//d for i in range(s)]
    assert all(0<x[i]<D[i] and (D[i]*h[i]+h[(i+1)%s])%d==0 for i in range(s))
    r=[0]*s;r[-1]=1
    for i in range(s-2,-1,-1):r[i]=(-D[i+1]*r[i+1])%m
    assert all((D[i]*r[i]+r[(i-1)%s])%m==0 for i in range(s))
    assert sum(v*w for v,w in zip(x,r))%m==0
    assert P*math.prod(h)>=math.prod(2*d-v for v in h)
    return h,D,x,r,m

def obstruction(d,h,D,x,r,m):
    i=next(i for i,v in enumerate(D) if v<=d)
    a=h[i];assert a>1 and h[(i+1)%len(h)]==1
    j=pow(a,-1,d);assert D[i]==d-j and 2<=j<d
    z=[(-j*t)%d for t in h];z[i]=-1
    y=[]
    for i,v in enumerate(D):
        q=v*z[i]+z[(i+1)%len(h)];assert q%d==0;y.append(q//d)
    assert all(0<=v<=w for v,w in zip(y,x)) and any(y) and y!=x
    assert sum(v*w for v,w in zip(y,r))%m==0
    return y

def primitive_by_lattice(d,h,D,x):
    # Independent exact bounded class enumeration. From D_min>=2 and max f<1,
    # every lambda for 0<=A lambda<=x satisfies -1<lambda_i<2.
    s=len(h)
    for j in range(d):
        g=[(-j*v)%d for v in h]
        opts=[[g[i]+d*z for z in (-1,0,1) if -d<g[i]+d*z<2*d] for i in range(s)]
        for first in opts[0]:
            def walk(i,nums):
                if i==s:
                    if not 0<=D[-1]*nums[-1]+first<=d*x[-1]:return True
                    return all(v==0 for v in nums) or nums==[d-v for v in h]
                return all(walk(i+1,nums+[q]) for q in opts[i] if 0<=D[i-1]*nums[-1]+q<=d*x[i-1])
            if not walk(1,[first]):return False
    return True

def direct_primitive(x,r,m):
    count=0
    for y in itertools.product(*(range(v+1) for v in x)):
        if sum(v*w for v,w in zip(y,r))%m==0:
            count+=1
            if count>2:return False
    return count==2

def main():
    P,per=profiles();tables=[];stats=Counter()
    for d in range(2,21):
        best=None;st=Counter();bad_example=None
        for a in range(1,d):
            if math.gcd(a,d)!=1:continue
            for k in range(d+1):
                for strict in (False,True):
                    h,D,x,r,m=make(d,a,k,strict)
                    st['matrices']+=1
                    good=all(v>d for v in D)
                    assert (len(set(r))==len(r) and 0 not in r)
                    exact=primitive_by_lattice(d,h,D,x);assert exact==good;st['class_checks']+=1
                    if d<=4:
                        assert direct_primitive(x,r,m)==good;st['direct_box_checks']+=1
                    z=solve([[D[i]*int(i==j)+int(j==(i-1)%len(D)) for j in range(len(D))] for i in range(len(D))],[1]*len(D))
                    assert min(z)>0 and sum(v*w for v,w in zip(z,x))==d
                    st['dual_checks']+=1
                    if not good:
                        y=obstruction(d,h,D,x,r,m);st['obstruction_witnesses']+=1
                        if bad_example is None or m<bad_example['modulus']:bad_example=dict(h=h,D=D,x=x,r=r,modulus=m,proper_balanced=y)
                    else:
                        st['sharp_pass']+=1
                        if best is None or m<best:best=m
        expected=min(((d+(-pow(a,-1,d))%d)*(2*d-1)**(d-1)*(d+a)*(d+1)+(-1)**(d+1))//d for a in range(1,d) if math.gcd(a,d)==1)
        assert best==expected;st['optimality_checks']+=1;stats.update(st)
        tables.append(dict(d=d,best=best,**dict(st),bad_example=bad_example))
    # Broader independent determinant minimization over all cyclic positions,
    # using the minimum D>d recurrence, no repeated LP enumeration.
    product_checks=0
    for d in range(2,61):
        best=None
        for a in range(1,d):
            if math.gcd(a,d)!=1:continue
            for k in range(d+1):
                h,D,x,r,m=make(d,a,k,True);product_checks+=1
                if best is None or m<best:best=m
        expected=min(((d+(-pow(a,-1,d))%d)*(2*d-1)**(d-1)*(d+a)*(d+1)+(-1)**(d+1))//d for a in range(1,d) if math.gcd(a,d)==1)
        assert best==expected
    print(json.dumps(dict(profiles=P,profile_by_d=per,matrices=dict(stats),determinant_search_checks=product_checks,determinant_search_d_max=60,by_d=tables),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "profiles": {
    "partitions": 215308,
    "good_profiles": 271
  },
  "profile_by_d": [
    {
      "d": 2,
      "partitions": 1,
      "good_profiles": 1
    },
    {
      "d": 3,
      "partitions": 1,
      "good_profiles": 1
    },
    {
      "d": 4,
      "partitions": 2,
      "good_profiles": 1
    },
    {
      "d": 5,
      "partitions": 3,
      "good_profiles": 2
    },
    {
      "d": 6,
      "partitions": 5,
      "good_profiles": 1
    },
    {
      "d": 7,
      "partitions": 7,
      "good_profiles": 3
    },
    {
      "d": 8,
      "partitions": 11,
      "good_profiles": 2
    },
    {
      "d": 9,
      "partitions": 15,
      "good_profiles": 3
    },
    {
      "d": 10,
      "partitions": 22,
      "good_profiles": 2
    },
    {
      "d": 11,
      "partitions": 30,
      "good_profiles": 5
    },
    {
      "d": 12,
      "partitions": 42,
      "good_profiles": 2
    },
    {
      "d": 13,
      "partitions": 56,
      "good_profiles": 6
    },
    {
      "d": 14,
      "partitions": 77,
      "good_profiles": 3
    },
    {
      "d": 15,
      "partitions": 101,
      "good_profiles": 4
    },
    {
      "d": 16,
      "partitions": 135,
      "good_profiles": 4
    },
    {
      "d": 17,
      "partitions": 176,
      "good_profiles": 8
    },
    {
      "d": 18,
      "partitions": 231,
      "good_profiles": 3
    },
    {
      "d": 19,
      "partitions": 297,
      "good_profiles": 9
    },
    {
      "d": 20,
      "partitions": 385,
      "good_profiles": 4
    },
    {
      "d": 21,
      "partitions": 490,
      "good_profiles": 6
    },
    {
      "d": 22,
      "partitions": 627,
      "good_profiles": 5
    },
    {
      "d": 23,
      "partitions": 792,
      "good_profiles": 11
    },
    {
      "d": 24,
      "partitions": 1002,
      "good_profiles": 4
    },
    {
      "d": 25,
      "partitions": 1255,
      "good_profiles": 10
    },
    {
      "d": 26,
      "partitions": 1575,
      "good_profiles": 6
    },
    {
      "d": 27,
      "partitions": 1958,
      "good_profiles": 9
    },
    {
      "d": 28,
      "partitions": 2436,
      "good_profiles": 6
    },
    {
      "d": 29,
      "partitions": 3010,
      "good_profiles": 14
    },
    {
      "d": 30,
      "partitions": 3718,
      "good_profiles": 4
    },
    {
      "d": 31,
      "partitions": 4565,
      "good_profiles": 15
    },
    {
      "d": 32,
      "partitions": 5604,
      "good_profiles": 8
    },
    {
      "d": 33,
      "partitions": 6842,
      "good_profiles": 10
    },
    {
      "d": 34,
      "partitions": 8349,
      "good_profiles": 8
    },
    {
      "d": 35,
      "partitions": 10143,
      "good_profiles": 12
    },
    {
      "d": 36,
      "partitions": 12310,
      "good_profiles": 6
    },
    {
      "d": 37,
      "partitions": 14883,
      "good_profiles": 18
    },
    {
      "d": 38,
      "partitions": 17977,
      "good_profiles": 9
    },
    {
      "d": 39,
      "partitions": 21637,
      "good_profiles": 12
    },
    {
      "d": 40,
      "partitions": 26015,
      "good_profiles": 8
    },
    {
      "d": 41,
      "partitions": 31185,
      "good_profiles": 20
    },
    {
      "d": 42,
      "partitions": 37338,
      "good_profiles": 6
    }
  ],
  "matrices": {
    "matrices": 3742,
    "class_checks": 3742,
    "direct_box_checks": 42,
    "dual_checks": 3742,
    "sharp_pass": 2370,
    "optimality_checks": 19,
    "obstruction_witnesses": 1372
  },
  "determinant_search_checks": 45331,
  "determinant_search_d_max": 60,
  "by_d": [
    {
      "d": 2,
      "best": 40,
      "matrices": 6,
      "class_checks": 6,
      "direct_box_checks": 6,
      "dual_checks": 6,
      "sharp_pass": 6,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 3,
      "best": 667,
      "matrices": 16,
      "class_checks": 16,
      "direct_box_checks": 16,
      "dual_checks": 16,
      "sharp_pass": 16,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 4,
      "best": 15006,
      "matrices": 20,
      "class_checks": 20,
      "direct_box_checks": 20,
      "dual_checks": 20,
      "sharp_pass": 20,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 5,
      "best": 385787,
      "matrices": 48,
      "class_checks": 48,
      "dual_checks": 48,
      "sharp_pass": 38,
      "obstruction_witnesses": 10,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          2,
          1,
          3,
          1,
          1,
          1,
          1
        ],
        "D": [
          7,
          7,
          3,
          9,
          9,
          9,
          8
        ],
        "x": [
          5,
          6,
          2,
          8,
          8,
          8,
          7
        ],
        "r": [
          122472,
          153965,
          5832,
          170813,
          72,
          171453,
          1
        ],
        "modulus": 171461,
        "proper_balanced": [
          2,
          4,
          0,
          6,
          6,
          6,
          5
        ]
      }
    },
    {
      "d": 6,
      "best": 14467748,
      "matrices": 28,
      "class_checks": 28,
      "dual_checks": 28,
      "sharp_pass": 28,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 7,
      "best": 496471783,
      "matrices": 96,
      "class_checks": 96,
      "dual_checks": 96,
      "sharp_pass": 68,
      "obstruction_witnesses": 28,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          2,
          1,
          5,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          10,
          9,
          4,
          13,
          13,
          13,
          13,
          13,
          12
        ],
        "x": [
          8,
          8,
          2,
          12,
          12,
          12,
          12,
          12,
          11
        ],
        "r": [
          160398576,
          211318759,
          4455516,
          228798091,
          26364,
          229138795,
          156,
          229140811,
          1
        ],
        "modulus": 229140823,
        "proper_balanced": [
          2,
          5,
          0,
          8,
          8,
          8,
          8,
          8,
          7
        ]
      }
    },
    {
      "d": 8,
      "best": 25949267578,
      "matrices": 72,
      "class_checks": 72,
      "dual_checks": 72,
      "sharp_pass": 54,
      "obstruction_witnesses": 18,
      "optimality_checks": 1,
      "bad_example": {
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
        "modulus": 3054111328,
        "proper_balanced": [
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
        ]
      }
    },
    {
      "d": 9,
      "best": 1108370348959,
      "matrices": 120,
      "class_checks": 120,
      "dual_checks": 120,
      "sharp_pass": 84,
      "obstruction_witnesses": 36,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          2,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          13,
          11,
          5,
          17,
          17,
          17,
          17,
          17,
          17,
          17,
          16
        ],
        "x": [
          11,
          10,
          2,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          15
        ],
        "r": [
          361098032240,
          488758952729,
          6565418768,
          521199845465,
          22717712,
          521584710233,
          78608,
          521586041945,
          272,
          521586046553,
          1
        ],
        "modulus": 521586046569,
        "proper_balanced": [
          2,
          6,
          0,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          9
        ]
      }
    },
    {
      "d": 10,
      "best": 59987643017116,
      "matrices": 88,
      "class_checks": 88,
      "dual_checks": 88,
      "sharp_pass": 68,
      "obstruction_witnesses": 20,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          3,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          13,
          13,
          7,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          17
        ],
        "x": [
          10,
          12,
          3,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          16
        ],
        "r": [
          7882071607328,
          2021044001879,
          33866923060058,
          15195819563,
          34154843851778,
          42093683,
          34155641416298,
          116603,
          34155643625618,
          323,
          34155643631738,
          1
        ],
        "modulus": 34155643631755,
        "proper_balanced": [
          2,
          9,
          0,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          12
        ]
      }
    },
    {
      "d": 11,
      "best": 3784816629235427,
      "matrices": 240,
      "class_checks": 240,
      "dual_checks": 240,
      "sharp_pass": 148,
      "obstruction_witnesses": 92,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          4,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          8,
          15,
          3,
          21,
          21,
          21,
          21,
          21,
          21,
          21,
          21,
          21,
          18
        ],
        "x": [
          6,
          14,
          2,
          20,
          20,
          20,
          20,
          20,
          20,
          20,
          20,
          20,
          17
        ],
        "r": [
          175463683017439,
          425012032197797,
          14297040838458,
          467222343244673,
          32419593738,
          467901610922993,
          73513818,
          467903151212513,
          166698,
          467903154705233,
          378,
          467903154713153,
          1
        ],
        "modulus": 467903154713171,
        "proper_balanced": [
          0,
          11,
          1,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          13
        ]
      }
    },
    {
      "d": 12,
      "best": 308630960750952854,
      "matrices": 104,
      "class_checks": 104,
      "dual_checks": 104,
      "sharp_pass": 78,
      "obstruction_witnesses": 26,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          7,
          17,
          5,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          19
        ],
        "x": [
          5,
          16,
          3,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          18
        ],
        "r": [
          11150635935007189,
          3935518565296655,
          38240122059465831,
          34221900567797,
          39025737863804823,
          64691683493,
          39027222959843271,
          122290517,
          39027225767208183,
          231173,
          39027225772515111,
          437,
          39027225772525143,
          1
        ],
        "modulus": 39027225772525162,
        "proper_balanced": [
          0,
          10,
          1,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          11
        ]
      }
    },
    {
      "d": 13,
      "best": 17459575946514423077,
      "matrices": 336,
      "class_checks": 336,
      "dual_checks": 336,
      "sharp_pass": 204,
      "obstruction_witnesses": 132,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          8,
          1,
          1,
          1,
          1,
          1,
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
          18,
          8,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          21
        ],
        "x": [
          4,
          17,
          4,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          20
        ],
        "r": [
          1663794884314903846,
          2372448260967548077,
          50067901611328125,
          2770988757793719952,
          80108642578125,
          2772988269512469952,
          128173828125,
          2772991468731219952,
          205078125,
          2772991473849969952,
          328125,
          2772991473858159952,
          525,
          2772991473858173056,
          1
        ],
        "modulus": 2772991473858173077,
        "proper_balanced": [
          0,
          7,
          1,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          8
        ]
      }
    },
    {
      "d": 14,
      "best": 1697731140889735414711,
      "matrices": 180,
      "class_checks": 180,
      "dual_checks": 180,
      "sharp_pass": 120,
      "obstruction_witnesses": 60,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          9,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          11,
          19,
          3,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          23
        ],
        "x": [
          8,
          18,
          2,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          22
        ],
        "r": [
          112442323928209055789,
          10356529835492939349,
          151156018789456471927,
          127858393030777029,
          154603459905249274783,
          175388742154701,
          154608188905408112647,
          240588123669,
          154608195392376780463,
          330024861,
          154608195401275228567,
          452709,
          154608195401287434943,
          621,
          154608195401287451687,
          1
        ],
        "modulus": 154608195401287451710,
        "proper_balanced": [
          0,
          15,
          1,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          18
        ]
      }
    },
    {
      "d": 15,
      "best": 118705897622132265964687,
      "matrices": 256,
      "class_checks": 256,
      "dual_checks": 256,
      "sharp_pass": 164,
      "obstruction_witnesses": 92,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          4,
          1,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          11,
          19,
          4,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          26
        ],
        "x": [
          9,
          18,
          2,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          25
        ],
        "r": [
          5406667289814986113457,
          13801229660843517184351,
          266776346536923656914,
          14859135862627869616941,
          317213253908351554,
          14868324108603146006781,
          377185795372594,
          14868335033984805075021,
          448496784034,
          14868335046975746405661,
          533289874,
          14868335046991193422701,
          634114,
          14868335046991211790141,
          754,
          14868335046991211811981,
          1
        ],
        "modulus": 14868335046991211812007,
        "proper_balanced": [
          0,
          14,
          1,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          19
        ]
      }
    },
    {
      "d": 16,
      "best": 9947804505667656541428602,
      "matrices": 272,
      "class_checks": 272,
      "dual_checks": 272,
      "sharp_pass": 174,
      "obstruction_witnesses": 98,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          7,
          1,
          9,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          9,
          23,
          7,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          25
        ],
        "x": [
          6,
          22,
          4,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          24
        ],
        "r": [
          380837417407963148661503,
          132465188663639356056175,
          1694844779955314260968739,
          610438657436126064775,
          1713748686766239455232739,
          635211922410120775,
          1713768357845126994456739,
          660990554016775,
          1713768378314511893040739,
          687815352775,
          1713768378335811981384739,
          715728775,
          1713768378335834145888739,
          744775,
          1713768378335834168952739,
          775,
          1713768378335834168976739,
          1
        ],
        "modulus": 1713768378335834168976764,
        "proper_balanced": [
          0,
          13,
          1,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          14
        ]
      }
    },
    {
      "d": 17,
      "best": 923602737012340727825925587,
      "matrices": 576,
      "class_checks": 576,
      "dual_checks": 576,
      "sharp_pass": 330,
      "obstruction_witnesses": 246,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          6,
          1,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          14,
          23,
          3,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          28
        ],
        "x": [
          10,
          22,
          2,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          27
        ],
        "r": [
          20435654594789645733522163,
          90331516687113651430786373,
          1678290473968231775216796,
          95315530821928400339005949,
          1541129911816558103964,
          95366341408111928072857853,
          1415178982384350876,
          95366388066134135169032189,
          1299521563254684,
          95366388108978967315126013,
          1193316403356,
          95366388109018310595333629,
          1095791004,
          95366388109018346723230973,
          1006236,
          95366388109018346756406269,
          924,
          95366388109018346756436733,
          1
        ],
        "modulus": 95366388109018346756436761,
        "proper_balanced": [
          0,
          19,
          1,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          23
        ]
      }
    },
    {
      "d": 18,
      "best": 107722319086296779844495985243,
      "matrices": 228,
      "class_checks": 228,
      "dual_checks": 228,
      "sharp_pass": 152,
      "obstruction_witnesses": 76,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          7,
          1,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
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
          25,
          13,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          29
        ],
        "x": [
          4,
          24,
          6,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          28
        ],
        "r": [
          5310403961495114220513237847,
          1911745426138241119384765625,
          13128952563265613157484266493,
          4201638299204925537109375,
          13275889856929236839124891493,
          3429908815677490234375,
          13276009805740390817640516493,
          2799925563818359375,
          13276009903657787678031141493,
          2285653521484375,
          13276009903737720246896766493,
          1865839609375,
          13276009903737785497973391493,
          1523134375,
          13276009903737785551239576493,
          1243375,
          13276009903737785551283059093,
          1015,
          13276009903737785551283094589,
          1
        ],
        "modulus": 13276009903737785551283094618,
        "proper_balanced": [
          0,
          7,
          1,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          8
        ]
      }
    },
    {
      "d": 19,
      "best": 9778452206115595171025673432579,
      "matrices": 720,
      "class_checks": 720,
      "dual_checks": 720,
      "sharp_pass": 408,
      "obstruction_witnesses": 312,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          14,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          15,
          24,
          4,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          33
        ],
        "x": [
          12,
          23,
          2,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          32
        ],
        "r": [
          304453430849869341541123670117,
          1081443957497973390265866369895,
          15064102047259160128336848261,
          1141293227793840864289258712986,
          11003726842409905133920269,
          1141700068288987262943939873202,
          8037784399130683078101,
          1141700365469772614586492598666,
          5871281518722193629,
          1141700365686851347494923973922,
          4288737413237541,
          1141700365687009914867391783546,
          3132751945389,
          1141700365687010030694544791442,
          2288350581,
          1141700365687010030779151915626,
          1671549,
          1141700365687010030779213717762,
          1221,
          1141700365687010030779213762906,
          1
        ],
        "modulus": 1141700365687010030779213762939,
        "proper_balanced": [
          0,
          19,
          1,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          26
        ]
      }
    },
    {
      "d": 20,
      "best": 1354124539518012644368922078658565,
      "matrices": 336,
      "class_checks": 336,
      "dual_checks": 336,
      "sharp_pass": 210,
      "obstruction_witnesses": 126,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          7,
          1,
          13,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          17,
          27,
          3,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          33
        ],
        "x": [
          12,
          26,
          2,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          32
        ],
        "r": [
          81519203047907115714517048213559,
          4313185346450111942567039588019,
          97549875252213365101057878682363,
          36864832020941127714248201607,
          98986658448926968027356782950123,
          24237233412847552737835767,
          98987603079562545675566052446683,
          15935064702726859130727,
          98987603700621477679279536516043,
          10476702631641590487,
          98987603701029800448512747222203,
          6888035918239047,
          98987603701030068905297252949163,
          4528623220407,
          98987603701030069081797440000923,
          2977398567,
          98987603701030069081913482201483,
          1957527,
          98987603701030069081913558494843,
          1287,
          98987603701030069081913558545003,
          1
        ],
        "modulus": 98987603701030069081913558545036,
        "proper_balanced": [
          0,
          23,
          1,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          28
        ]
      }
    }
  ]
}
~~~
