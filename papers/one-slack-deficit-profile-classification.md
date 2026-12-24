# Exact one-slack carry profiles at denominator one above the sharp minimum

**Group 13 mathematical research grid — theorem-level profile note.** Scope: primitive sharp-support residuals, least denominator D=d+1 where the sharp gap corresponds to d=s−2. This extends the exact minimum-denominator complementary-profile theorem. No new modulus construction, no claim that these necessary profiles all realize a primitive LP residual, and no live data.

## 1. Statement and exact carry slack

Let s=D+1, D≥3, and suppose a primitive residual has s strictly fractional positive optimal atom coefficients
~~~text
f_i = 1−h_i/D,   h_i ∈ {1,…,D−1},
~~~
of least denominator D. Suppose its LP value is at least d=D−1, as required for primitive sharp-support gap s−3. Then the deficit numerators necessarily have one of exactly two unordered forms:
~~~text
LOW:  {a, D−a, 1 repeated D−1 times},
      Σh_i=2D−1,   Σf_i=D−1+1/D.
HIGH: {2, a, D−a, 1 repeated D−2 times},
      Σh_i=2D,     Σf_i=D−1,
~~~
where a is a unit modulo D. Repeated ones or twos are counted with multiplicity. Conversely both forms satisfy the strict carry-cover condition below; no sufficiency for actual residue atoms, LP dual or primitivity of an arbitrary relation matrix is asserted.

**Proof of the initial reduction.** As in the preceding minimum-denominator theorem, primitivity forces every interior t∈{1,…,D−2} to be bad in at least one coordinate:
~~~text
B_h = {t : t h mod D > D−h}.
~~~
Indeed if all fractional parts {t h_i/D}≤f_i, the corresponding nonnegative atom combination equals an integer balanced vector from the complementary residual, and is nonempty proper because the least denominator is D; this contradicts primitivity. The exact cardinality is |B_h|=h−gcd(h,D). Write H=Σ h_i. The LP hypothesis gives H≤2D. Consequently
~~~text
D−2 ≤ |union B_(h_i)| ≤ H−Σ gcd(h_i,D) ≤ H−(D+1) ≤ D−1.
~~~
Therefore H≥2D−1. If H=2D−1, all inequalities are exact: all numerators are units and the nonempty carry sets are a disjoint partition. The earlier complementary-profile theorem's set-partition proof applies verbatim (it depends on this partition, not the number of ordinary ones), giving exactly the LOW form. For H=2D there is one unit of slack: either every numerator is a unit and total overlap multiplicity is exactly one, or exactly one numerator has gcd 2 with D, all others are units, and the nonempty carry sets partition disjointly.

We now classify the HIGH case completely.

## 2. Two elementary carry facts

For a unit h, the strict carry set is the rational floor set {floor(kD/h):1≤k<h}, symmetric under the reflection t↦D−1−t. If D is odd it contains its unique fixed midpoint t0=(D−1)/2 iff h is even.

For units 2≤h≤a<D/2, the preceding exact containment lemma states B_h⊆B_a iff h divides a. In shifted coordinates q=t+1, membership is 0<q h mod D<h. Multiplying a shifted B_h by a modulo D yields residues c,2c,…,(h−1)c for c=a h^(-1) mod D when containment holds; in fact c=a/h. Thus no proper divisor h<a covers the residue-one point of shifted B_a. For odd a, no proper divisor also covers its residue-two point, since a/h is then an odd integer at least three. These are exact integer range facts, not distribution estimates.

## 3. HIGH case with even D

If all numerators were units, all B_h would be reflection symmetric and the reflection has no fixed interior time when D is even. Total overlap multiplicity would therefore be even, contradicting the required value one. Thus exactly one numerator has gcd 2 and all others are units; the nonempty carry sets are disjoint.

Time t=1 forces a unique numerator b>D/2. This b must be a unit: at t=D/2, an even numerator has residue zero, and an odd numerator has residue D/2, so covering this time requires an odd numerator >D/2, necessarily b. Hence a=D−b is a unit below D/2. The sets B_a and B_b partition the interior, by the same complementary-residue proof as before. All remaining carry sets must be contained in B_a and partition it.

The exceptional gcd-two numerator h has a carry set periodic with period D/2, because h is even. If it is nonempty, it contains a pair of times separated by D/2; the shifted a-residues of that pair differ by D/2 modulo D because a is odd. Both cannot lie in the interval (0,a), which has width <D/2. Therefore its carry set is empty, and |B_h|=h−2 forces h=2.

The remaining nonempty unit carry sets partition B_a. The containment lemma and residue-one point force one numerator equal a, with all further values one (if a=1 this set is empty and the same statement is interpreted as an ordinary one). Thus the HIGH profile is the complementary pair plus one extra 2, as claimed.

## 4. HIGH case with odd D

Here gcd 2 is impossible, so all numerators are units and total overlap multiplicity equals one. By reflection symmetry the sole doubly covered time must be the fixed midpoint t0. For D≥5 there is exactly one numerator b>D/2: at least one covers time 1, and if two did then time D−2 would also overlap, distinct from time 1, contradiction. For D=3 the HIGH numerator multiset is directly forced to (2,2,1,1), which has the stated form.

For D≥5 let a=D−b<D/2. Again B_b and B_a partition the interior.

### a even

Then b is odd, so t0 is in B_a and not B_b. Every other carry set is contained in B_a, since an overlap with B_b would be away from the one allowed midpoint. The containment lemma and residue-one point force one h=a. Its carry set already covers B_a. The one remaining overlap permits exactly one additional bad-time occurrence, so the only additional nonempty carry set has cardinality one, hence h=2. All others are ones.

### a odd

Then b is even, so t0 lies in B_b, not B_a. Exactly one other carry set overlaps B_b at t0, coming from an even numerator h. Its only point outside B_a is t0. All other nonempty sets are contained in B_a and disjoint there. If h=2 its carry set consists solely of t0, and the usual containment argument forces a plus ones. We prove h>2 impossible.

Let c=a h^(-1) mod D, positive. In shifted carry coordinates, the h-1 test residues k c mod D for k=1,…,h−1 must all lie in (0,a) except k=h/2, the point corresponding to t0. If h≥4, k=1 is included, so c<a. For k up to h/2−1, the small residues and c<a ensure no wrap (2a<D). The next actual value (h/2)c is still <2a<D, and its residue is exactly (D+a)/2 because twice this residue is a modulo D and a is odd. Thus
~~~text
h c = D+a.
~~~
At k=h/2+1, the residue must return to (0,a). Adding c to (D+a)/2 cannot be in that interval without wrapping, so c>(D−a)/2. Combining,
~~~text
h < 2(D+a)/(D−a) < 6.
~~~
Since h is even and greater than two, h=4. The two allowed a-residues contributed by this near-contained set are then c and a−c: k=1 gives c, k=3 gives 3c mod D=a−c because 4c=D+a.

If a=1, B_a is empty and there cannot be two such included values, so already impossible. Otherwise the residue-one point of shifted B_a must be covered. Every other set contained in B_a comes from a divisor of a; a full B_a from h'=a would overlap these two included points (the only allowed overlap has already occurred at t0), so no other set can be the full B_a. Proper divisors cannot cover residue one. Hence one of c,a−c equals one. Here c>(D−a)/2>D/4≥1, so c=a−1. This implies D=3a−4, and a<D/2 forces a>4. Since a is odd, a≥5. The residue-two point in shifted B_a now cannot be covered: it is neither 1 nor a−1, while proper divisors h' of odd a have multiplier a/h' odd and at least three. Contradiction. Therefore h=2 only. All remaining carry sets partition B_a, so the containment argument forces a and ones.

This completes the HIGH classification for odd and even D. The stated LOW and HIGH forms do satisfy the carry-cover condition because the complementary pair alone covers all interior times; adding 2 produces the permitted one slack occurrence (or gcd-two loss in even D). ∎

## 5. Exact bounded controls

- Enumerate every numerator multiset with D+1 entries and total sum ≤2D for D=3,…,38 using integer partitions of the excess above all ones. Check least denominator and every interior time directly, without assuming the classification. Of 638,526 tested profiles, 224 LOW and 224 HIGH meet the condition. The exact sets equal the two claimed families in every D.
- For all even D up to 512, unit a<D/2 and gcd-two numerator h, independently compare B_h⊆B_a to h=2 on 1,438,103 pairs. All match.
- For odd D up to 512, unit odd a<D/2 and even unit h, identify all cases with B_h outside B_a exactly the midpoint. All 15,513 such near-containments have h=2 or 4, as proved. In h=4 cases the proof's residue-one/two obstruction independently replays: 2,130 miss residue one directly, and 84 cover it but then miss residue two even with all proper contained sets. Thus none can supply the needed full partition without additional overlap.

These exact finite tests supplement the all-parameter proof. They do not claim an LP optimum or a modulus for any candidate profile.

## Next falsifiable question

Can either of these two forced near-minimum-denominator profiles achieve a genuinely smaller valid sparse sharp-support modulus than the proved least-denominator d two-path optimum? The LOW profile retains complementary form but its optimal cover value is noninteger (d+1/D), so positive dual alone no longer automatically makes every balanced atom cost at least one. The HIGH profile retains integer value d but has an extra numerator 2, potentially admitting new sparse row/parent witness behavior and cyclic quotient constraints. Required evidence is an exact relation lattice, distinct nonzero residue labels, full LP dual feasibility and independently verified primitive residual at a lower modulus, or a structural determinant/dual obstruction. Next executable action: enumerate exact sparse cycle/path/forest templates for these two profiles, checking fractional classes and lattice-box primitivity; reject any smaller index lacking the full dual certificate. No modulus improvement is asserted here.

## Appendix: standalone exact verifier

Run Python 3 standard library only. The source and recorded output follow.

~~~python
import itertools,math,json
from collections import Counter

def partitions(n,lo=1):
    if n==0:yield ();return
    for j in range(lo,n+1):
        for p in partitions(n-j,j):yield (j,)+p

def mask(D,h):return sum(1<<t for t in range(1,D-1) if t*h%D>D-h)

def main():
    P=Counter();table=[]
    for D in range(3,39):
        s=D+1;st=Counter()
        good={2*D-1:set(),2*D:set()}
        for H in range(s,2*D+1):
            for p in partitions(H-s):
                h=tuple(sorted([v+1 for v in p]+[1]*(s-len(p))))
                if max(h)>=D:continue
                st['profiles']+=1
                if math.gcd(D,*h)!=1:continue
                if not all(any(t*v%D>D-v for v in h) for t in range(1,D-1)):continue
                assert H in good
                good[H].add(h)
        low={tuple(sorted([a,D-a]+[1]*(D-1))) for a in range(1,D) if math.gcd(a,D)==1}
        high={tuple(sorted([2,a,D-a]+[1]*(D-2))) for a in range(1,D) if math.gcd(a,D)==1}
        assert good[2*D-1]==low and good[2*D]==high
        st['low']=len(low);st['high']=len(high);P.update(st);table.append(dict(D=D,**dict(st)))
    S=Counter()
    for D in range(3,513):
        M={h:mask(D,h) for h in range(1,D) if math.gcd(h,D) in (1,2)}
        if D%2==0:
            for a in range(1,D//2):
                if math.gcd(a,D)!=1:continue
                for h,T in M.items():
                    if math.gcd(h,D)!=2:continue
                    assert (not (T&~M[a]))==(h==2)
                    S['even_gcd2_containment']+=1
        else:
            midpoint=1<<((D-1)//2)
            for a in range(1,(D+1)//2,2):
                if math.gcd(a,D)!=1:continue
                for h in range(2,D,2):
                    if math.gcd(h,D)!=1:continue
                    if M[h]&~M[a]!=midpoint:continue
                    S['odd_near_containment']+=1
                    assert h in (2,4)
                    if h==4:
                        c=a*pow(h,-1,D)%D
                        assert D+a==4*c and c>(D-a)/2
                        other=(M[h]&M[a])
                        t=pow(a,-1,D)-1
                        if (other>>t)&1:
                            assert c==a-1 and a>=5
                            t2=(2*pow(a,-1,D))%D-1
                            assert (M[a]>>t2)&1 and not((other>>t2)&1)
                            assert all(not((M[k]>>t2)&1) for k in range(2,a) if math.gcd(k,D)==1 and not(M[k]&~M[a]))
                            S['h4_missing_two']+=1
                        else:S['h4_missing_one']+=1
    print(json.dumps(dict(profile_exhaustive=dict(P),profile_by_D=table,independent_containment=dict(S)),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "profile_exhaustive": {
    "profiles": 638526,
    "low": 224,
    "high": 224
  },
  "profile_by_D": [
    {
      "D": 3,
      "profiles": 3,
      "low": 1,
      "high": 1
    },
    {
      "D": 4,
      "profiles": 6,
      "low": 1,
      "high": 1
    },
    {
      "D": 5,
      "profiles": 11,
      "low": 2,
      "high": 2
    },
    {
      "D": 6,
      "profiles": 18,
      "low": 1,
      "high": 1
    },
    {
      "D": 7,
      "profiles": 29,
      "low": 3,
      "high": 3
    },
    {
      "D": 8,
      "profiles": 44,
      "low": 2,
      "high": 2
    },
    {
      "D": 9,
      "profiles": 66,
      "low": 3,
      "high": 3
    },
    {
      "D": 10,
      "profiles": 96,
      "low": 2,
      "high": 2
    },
    {
      "D": 11,
      "profiles": 138,
      "low": 5,
      "high": 5
    },
    {
      "D": 12,
      "profiles": 194,
      "low": 2,
      "high": 2
    },
    {
      "D": 13,
      "profiles": 271,
      "low": 6,
      "high": 6
    },
    {
      "D": 14,
      "profiles": 372,
      "low": 3,
      "high": 3
    },
    {
      "D": 15,
      "profiles": 507,
      "low": 4,
      "high": 4
    },
    {
      "D": 16,
      "profiles": 683,
      "low": 4,
      "high": 4
    },
    {
      "D": 17,
      "profiles": 914,
      "low": 8,
      "high": 8
    },
    {
      "D": 18,
      "profiles": 1211,
      "low": 3,
      "high": 3
    },
    {
      "D": 19,
      "profiles": 1596,
      "low": 9,
      "high": 9
    },
    {
      "D": 20,
      "profiles": 2086,
      "low": 4,
      "high": 4
    },
    {
      "D": 21,
      "profiles": 2713,
      "low": 6,
      "high": 6
    },
    {
      "D": 22,
      "profiles": 3505,
      "low": 5,
      "high": 5
    },
    {
      "D": 23,
      "profiles": 4507,
      "low": 11,
      "high": 11
    },
    {
      "D": 24,
      "profiles": 5762,
      "low": 4,
      "high": 4
    },
    {
      "D": 25,
      "profiles": 7337,
      "low": 10,
      "high": 10
    },
    {
      "D": 26,
      "profiles": 9295,
      "low": 6,
      "high": 6
    },
    {
      "D": 27,
      "profiles": 11731,
      "low": 9,
      "high": 9
    },
    {
      "D": 28,
      "profiles": 14741,
      "low": 6,
      "high": 6
    },
    {
      "D": 29,
      "profiles": 18459,
      "low": 14,
      "high": 14
    },
    {
      "D": 30,
      "profiles": 23024,
      "low": 4,
      "high": 4
    },
    {
      "D": 31,
      "profiles": 28628,
      "low": 15,
      "high": 15
    },
    {
      "D": 32,
      "profiles": 35470,
      "low": 8,
      "high": 8
    },
    {
      "D": 33,
      "profiles": 43819,
      "low": 10,
      "high": 10
    },
    {
      "D": 34,
      "profiles": 53962,
      "low": 8,
      "high": 8
    },
    {
      "D": 35,
      "profiles": 66272,
      "low": 12,
      "high": 12
    },
    {
      "D": 36,
      "profiles": 81155,
      "low": 6,
      "high": 6
    },
    {
      "D": 37,
      "profiles": 99132,
      "low": 18,
      "high": 18
    },
    {
      "D": 38,
      "profiles": 120769,
      "low": 9,
      "high": 9
    }
  ],
  "independent_containment": {
    "odd_near_containment": 15513,
    "even_gcd2_containment": 1438103,
    "h4_missing_two": 84,
    "h4_missing_one": 2130
  }
}
~~~
