# Next-denominator sharp profiles: an exact LOW obstruction and bounded HIGH sparse feasibility search

**Group 13 mathematical research grid — scoped result.** Let d=s−2 correspond to the primitive sharp gap d−1. The previous theorem classified the next least denominator D=d+1 into LOW/HIGH deficit profiles. Here we test whether moving to that denominator can beat the exact two-path modulus achieved at denominator d. No global modulus optimum, no archived target data, no live optimizer. The dense star-core construction with columns on more than two rows is outside scope.

## 1. The two profiles and comparison reference

Set s=D+1=d+2. For a unit a modulo D the forced deficit profiles h, with f=1−h/D, are
~~~text
LOW:  (a, D−a, D−1 ordinary ones),    sum f = d + 1/D.
HIGH: (2, a, D−a, D−2 ordinary ones), sum f = d.
~~~
These are the necessary carry profiles proved in the preceding one-slack note. They are not themselves certificates of a primitive LP residual. We compare against the constructive denominator-d modulus
~~~text
M_d^ref = min_{a unit mod d}
  d(d+a)(d+1)(d+u)(2d−1)^(d−3),   u=−a^(-1) mod d,
~~~
for d≥3, and M_2^ref=18. This is the restricted two-path exact-quotient optimum already proved at denominator d, not a global modulus optimum.

The relation model is a nonnegative full-rank square A of s columns, positive integral x=A f with exact cyclic relation lattice Λ=A Z^s+Zx and distinct nonzero support labels. Primitivity of x means only 0 and x are balanced integer vectors in [0,x]. The rational cover must use primitive atoms, and the configuration-LP dual must lower-bound the price of every nonempty primitive supported balanced multiset. These requirements cannot be inferred merely from a smaller index or positive A^(-T)1.

## 2. LOW: exact determinant obstruction for all two-sparse topologies

**Theorem 1.** In the LOW profile, no full-rank nonnegative relation matrix with at most two nonzeros per column, a primitive residual, and an exact cyclic augmented quotient can beat M_d^ref. This is independent of whether the nonintegral dual price is actually feasible. In fact
~~~text
m ≥ D · min_{a unit mod D}[(D+a)(D+1)(D+u)] · (2D−1)^(D−4),
u=−a^(-1) mod D,
~~~
and this bound is strictly greater than M_d^ref for every d≥2.

**Proof.** The LOW profile is complementary, now at denominator D with D−1 ordinary ones rather than D. Any two f coordinates sum to at least one. The witness argument from the preceding complete functional-topology theorem identifies a diagonal entry D_i>x_i in each distinct row, with at most one weighted off-diagonal column entry W_j into a parent row. Strict row inequalities, integrality, and the explicit inverse-class negative witness prove the same necessary row lower bounds
~~~text
D_i ≥ D + Σ_(j child of i) W_j α_ij,
α_ij=(−h_j h_i^(-1)) mod D ∈{1,…,D−1}.
~~~
That proof used complementarity, least denominator, and primitivity, not integrality of the total cover price. Its weighted-parent nonnegativity check uses the strict witness row inequality, so works without a dual hypothesis. For every prime p|D, each component has nonzero h kernel modulo p and every leaf row is zero; exact cyclic quotient after adjoining x forces the sum of max(1, leaf count) over components to be at most two. Weighted determinant monotonicity and cutting each cycle at an attachment (or any row of a pure cycle) reduce to a weakly smaller unit forest product with at most two leaves. A branching row can be cut further without increasing this product. Thus the same arithmetic lower bound from reconnecting one/two optimal unit paths into a cyclic arrangement applies with parameter D. The optimal complementary cyclic product now has D−1 ordinary numerators, so its adjacent-pair expression has exponent D−2 rather than D−1:
~~~text
P_c,min = min_a (D+a)(D+u)(D+1)(2D−1)^(D−2).
~~~
This follows by the same comparison of separated vs adjacent products; all factors differ only by the number of ordinary-to-ordinary transitions. Cutting two terminal positions costs at most two factors 2D−1 and inserts two D factors, then dividing determinant by D gives the stated lower. For a single path the bound is larger by factor (2D−1)/D.

For d=2 the displayed lower is at least 3·4³/5>18. For d≥3, since a,u≥1, the LOW lower is at least
~~~text
(d+1)(d+2)^3 (2d+1)^(d−3).
~~~
The prior reference is at most its a=1 construction
~~~text
d(d+1)^2 (2d−1)^(d−2).
~~~
Their ratio is greater than one if
~~~text
(d+2)^3 (1+2/(2d−1))^(d−3) > d(d+1)(2d−1).
~~~
Use the first three nonnegative binomial terms (the last zero if d<5) and multiply by (2d−1)^2. The resulting difference is
~~~text
2d^5 + 32d^4 − 35d^3 − 123d^2 + 117d + 248
 = 2t^5 + 62t^4 + 529t^3 + 1830t² + 2700t + 1625,
 t=d−3≥0,
~~~
strictly positive. This proves the claimed strict lower comparison. ∎

Thus LOW cannot improve in the entire two-sparse model. The nonintegral dual value is real and would need separate LP verification for a construction, but it cannot rescue a modulus beaten by this necessary inequality.

## 3. HIGH: exact unit-path/cycle finite model and primitive row obstruction

The HIGH profile has an extra h=2, possibly nonunit when D is even or repeated when a or D−a is 2. The preceding complementary topology theorem does not directly apply: the inverse-class witness can be blocked at the extra 2, and in some profiles distinct witness rows are not forced.

We therefore explicitly restrict the finite search to diagonal-witness nonnegative matrices arranged in disjoint **unit directed path or cycle blocks**, with positive integer diagonal entries v_i. Each row has its diagonal and, if not terminal, a single unit entry in the next column (cyclic closure in cycle blocks). All rows are constrained to give 0<x_i<v_i, not assumed automatically for arbitrary HIGH matrices.

### Why at most two blocks?

Every unit path or cycle block has a cyclic raw quotient of determinant order N_k. For every odd prime p|D, all h coordinates are units modulo p (the possible extra 2 is also a unit), so each block raw quotient has mod-p defect at least one via A h=0 mod p. If D has no odd prime, D=2^j≥4; take p=2. Each block containing a unit numerator has the same defect argument. A block containing only the nonunit extra h=2 would be a singleton with diagonal divisible by D/2, hence also has defect at least one. Thus there is always a prime divisor of D with total defect at least the number of blocks. Adjoining x can reduce it by at most one; exact cyclic quotient requires at most two blocks. This also covers odd D directly, including D=3.

### Necessary row bounds under primitive HIGH residual

At a nonterminal row i let the successor's deficit be h_next. Strict row witness imposes
~~~text
v_i h_i+h_next ≥ 2D,   divisible by D.
~~~
At a terminal replace h_next by zero and the required lower sum by D. For an ordinary row h_i=1 the nonterminal lower diagonal is v_i≥2D−h_next.

For a nonterminal special row with h_i=H≠1,2 (a unit), define j=H^(-1) mod D and α=(−j h_next mod D), in {1,…,D−1}; the successor h=2 cannot give zero because j is a unit and D≥3. Then **primitivity additionally requires v_i≥D+α.**

Indeed choose fractional-class numerators g_k=(−j h_k mod D) except at i replace g_i=D−1 by −1. Ordinary coordinates are at most their f numerators; the complementary special has g=1, at most its f numerator. The extra h=2 coordinate also satisfies g≤D−2: exceeding it would give −2j≡−1 mod D, so 2j≡1 and because j=H^(-1), would force H=2, excluded. Thus the constructed λ=g/D≤f coordinatewise. Every coordinate other than i is positive (even the extra 2 since j unit and D≥3). If v_i≤α the row y_i=(α−v_i)/D is nonnegative, while its predecessor row, if present, contributes a positive diagonal term at least 2/D to offset the one negative unit term −1/D. This works for both path and cycle closure. Other rows are positive. The vector y=Aλ is integral, balanced, nonempty proper, contradiction. Since v_i≡α mod D, strict v_i>α forces v_i≥D+α. ∎

This necessary bound is useful but does not yet resolve h=2 rows in general. In even D, a nonterminal h=2 row is impossible in the unit model unless its successor has even numerator (all other numerators are odd by coprimality), so the solitary extra 2 must be terminal. In odd D there may be one or two h=2 rows; a separate weighted-parent/branch argument would be needed to generalize this witness beyond unit paths/cycles.

## 4. Exact bounded search below the prior modulus

For HIGH D=3,…,10, enumerate every unit path/cycle block template under the stated diagonal-witness and at-most-two-block model:
- every coprime complementary pair (unordered a,D−a), all placements of these two numerators and the extra 2 among ordinary ones;
- one path, one cycle, or each split into two nonempty blocks with path or (length at least two) cycle independently;
- quotient by permutation of entire blocks and cyclic rotations within cycle blocks (path order remains oriented). These are canonical templates, not labeled candidate multiplicities.

For each row solve the strict witness integrality congruence for the smallest allowed integer diagonal ≥2. If no solution exists, discard the template. For terminal, require the least positive integral target at x_i<D_i. Each row's subsequent diagonals form an arithmetic progression of step D/gcd(D,h_i). Since every diagonal is at least two, block determinants (product of diagonals for paths, product plus the signed cycle permutation for cycles) are strictly increasing in each diagonal. Thus a recursive coordinate enumeration with the remaining diagonals at their minima is an exact pruning rule: stop increasing a diagonal as soon as even that minimum-completion index reaches the reference. This exhausts every allowed positive diagonal vector with index strictly below M_d^ref, not just its minimal diagonal vector.

The index is N/D (N the product of block determinants), because x=A f has exact order D modulo Aℤˢ. Each unit path/cycle block's raw quotient is cyclic of its determinant order N_k; signed recurrence labels with terminal label one witness this by the index. Let q_k be the residue of the x part of that block in Z/N_k. With two blocks the augmented quotient is cyclic iff gcd(gcd(N_1,N_2),q_1,q_2)=1: the mod-p defect before adjoining is two exactly at common prime divisors, and it falls to one iff at least one q_k is nonzero at p. This checks exact cyclicity, not just existence of a congruence containing the chosen columns.

For cyclic cases, check primitive residual directly by fractional classes in the exact augmented lattice. If y=Aλ lies in [0,x], choose t=−min λ for a negative minimum; a nonnegative interior row forces max λ≥v_min t (a terminal cannot be negative). At a maximizing row, including possible terminal, max λ≤F(1+1/v_min)+t/v_min for F=max f<1. Hence t≤F/(v_min−1)<1, using v_min≥2. The maximum is less than two; the all-nonnegative case is even simpler. Thus every λ coordinate lies in (−1,2). In each of D fractional classes, enumerate exactly the integer parts −1,0,1 satisfying this interval, and enforce 0≤Aλ≤x along each path or cycle, including its terminal/closing row. The components are independent conditional on the common fractional class. Class zero must admit only zero, class one only f, and every other class must have at least one component infeasible; otherwise a proper balanced subvector exists. This is complete within the model.

If any candidate passed primitivity, the validator would independently check label distinctness/nonzero via exact lattice membership of e_i and e_i−e_j, and solve the rational dual Aᵀz=1. For HIGH, sum f=d is integer, so a strictly positive such dual on a genuine exact distinct-label lattice certifies price≥1 for all nonzero balanced nonnegative vectors. It then gives full LP value d with the stated cover. No candidate reaches this final gate in the bounded undershoot search. For six small cyclic negative cases we still independently reconstruct residue labels, enumerate the entire residue box and verify positive rational covector and price d, including the explicit distinct-label failure example below. This avoids mistaking the positive covector alone for a valid dual when labels collide.

### Results

| D | Canonical templates | Integral strict-row templates | Smaller-min templates | All diagonal candidates smaller than reference | Noncyclic | Cyclic but nonprimitive | Valid primitive sharp |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 26 | 26 | 1 | 1 | 0 | 1 | 0 |
| 4 | 95 | 26 | 3 | 5 | 0 | 5 | 0 |
| 5 | 491 | 491 | 33 | 38 | 17 | 21 | 0 |
| 6 | 273 | 57 | 9 | 45 | 16 | 29 | 0 |
| 7 | 3865 | 3865 | 457 | 1124 | 542 | 582 | 0 |
| 8 | 4420 | 744 | 559 | 29715 | 16587 | 13128 | 0 |
| 9 | 9851 | 9851 | 1285 | 4622 | 3030 | 1592 | 0 |
| 10 | 10110 | 1430 | 628 | 4647 | 3086 | 1561 | 0 |
| **Total** | **29131** | **16490** | **2975** | **40197** | **23278** | **16919** | **0** |

Every one of the 16,919 cyclic failures comes with an exact proper nonempty balanced witness from the bounded class enumeration, directly checked in the original integer box. There are 44 independent augmented-minor cyclicity checks and six direct small residue-box/positive-covector checks. These are finite synthetic counts, not a proof for all denominators or weighted/branching graphs.

Explicit distinct-label negative example at D=4 (d=3):
~~~text
h=(1,1,1,3,2), diagonals=(4,7,5,2,2),
blocks: singleton followed by a four-row unit path,
m=140 < M_3^ref=240,
x=(3,6,4,1,1),    r=(35,120,4,138,1),
proper balanced y=(2,4,3,1,0),
z=(1/4,1/7,6/35,29/70,41/140).
~~~
All labels distinct; cyclic lattice exact by the unit block quotient and augmentation test; z is strictly positive and Aᵀz=1, z·x=3. Since HIGH has sum f=3 integral, every balanced supported nonnegative vector has positive integral price, so this is a valid full dual and L=3. But y is proper balanced, hence I≥2 and it does not attain sharp gap two. The smaller index and positive exact LP dual alone are insufficient.

### Stronger necessary-diagonal control

A separate scan imposes the proved primitive row bound v_i≥D+α on every nonterminal h_i not 1 or 2. Scan all canonical templates through D=12 using the minimum diagonals under this stronger requirement, without needing any cyclic or primitivity filter. All additional diagonal increases increase the index. In D=4,…,12 there is not **even a raw determinant** below the reference; D=3 has the already rejected m15 template. Across these ten denominators there are 96,188 canonical templates and 65,957 integral ones passing local congruences. The minima with the stronger row condition are listed in the supplemental output. This local bound explains much of the earlier negative search. It is not yet an all-parameter inequality for HIGH.

## Next falsifiable question

Can the HIGH profile's exceptional h=2 row permit an undershooting **weighted or branching** sparse relation topology, or can its finite row bound be strengthened enough to prove a denominator-uniform obstruction? The necessary special-row witness above handles every other nonordinary coordinate; h=2 is exceptional because the inverse-class negative witness can push another fractional coordinate above its target, especially if two 2 numerators are present or D is even. Moreover when a=1 one cannot automatically match witnesses bijectively because the extra 2 and numerator D−1 have pair sum exceeding D.

Evidence required: derive an exact all-parameter primitivity obstruction for h=2 or the unmatched-witness alternative, or exhibit a weighted/branched sparse matrix with exact cyclic index below reference, distinct labels, primitive residual and positive full configuration dual. Next executable action: test small weighted rooted/unicyclic HIGH templates filtered by the non-2 inverse-class bounds, then derive a symbolic determinant lower bound including the exceptional row or identify an explicit valid counterexample. This remains open; no global HIGH or next-denominator modulus optimum is claimed.

## Appendix: standalone bounded replay

The first executable script includes the LOW inequality arithmetic control for d=2,…,100, direct HIGH bounded validation and independent small cyclic/box controls. It uses standard Python 3 only. Its output is JSON lines. The second script is the stronger necessary-diagonal finite scan. Their recorded results follow.

~~~python
import itertools,math,json
from collections import Counter
from fractions import Fraction
# import scan functions without its top-level loop
import itertools,math
from collections import Counter
def bound(d):
    if d==2:return 18
    return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def min_diag(D,h,nxt):
    g=math.gcd(D,h)
    if nxt%g:return None
    step=D//g
    lo=max(2,((D if nxt==0 else 2*D-nxt)+h-1)//h) # terminal must give x<h? terminal D*h>=D
    rr=(-nxt//g*pow(h//g,-1,step))%step if step>1 else 0
    return lo+(rr-lo)%step
def build(D,h,blocks):
    di=[];N=[]
    for i,j,cyclic in blocks:
        vals=[]
        for k in range(i,j):
            nxt=h[k+1] if k+1<j else (h[i] if cyclic else 0)
            t=min_diag(D,h[k],nxt)
            if t is None:return None
            vals.append(t)
        det=math.prod(vals)+((-1)**(j-i-1) if cyclic else 0)
        if det==0:return None
        di.extend(vals);N.append(abs(det))
    return di,N


def matrix(D,blocks):
    n=len(D);A=[[0]*n for _ in range(n)]
    for i,j,c in blocks:
        for k in range(i,j):
            A[k][k]=D[k]
            if k+1<j:A[k][k+1]=1
            elif c:A[k][i]=1
    return A

def block_data(D,h,di,blocks):
    A=matrix(di,blocks);s=len(h);f=[Fraction(D-v,D) for v in h]
    x=[sum(a*b for a,b in zip(row,f)) for row in A];assert all(v.denominator==1 and 0<v<di[i] for i,v in enumerate(x));x=list(map(int,x))
    N=[];q=[]
    for i,j,c in blocks:
        det=math.prod(di[i:j])+((-1)**(j-i-1) if c else 0)
        r=[0]*(j-i);r[-1]=1
        for k in range(j-i-2,-1,-1):r[k]=-di[i+k+1]*r[k+1]
        N.append(abs(det));q.append(sum(a*b for a,b in zip(r,x[i:j]))%abs(det))
    assert math.prod(N)%D==0
    cy=len(N)==1 or math.gcd(math.gcd(*N),*q)==1
    return A,f,x,N,cy

def options_exists(D,di,x,h,block,t,exclude=None):
    i,j,c=block;g=[(-t*h[k])%D for k in range(i,j)]
    opts=[[v+D*z for z in (-1,0,1) if -D<v+D*z<2*D] for v in g]
    for first in opts[0]:
        def walk(k,z):
            if k==j:
                last=di[j-1]*z[-1]+(first if c else 0)
                if not 0<=last<=D*x[j-1]:return None
                if exclude is not None and z==exclude:return None
                return z
            for v in opts[k-i]:
                if 0<=di[k-1]*z[-1]+v<=D*x[k-1]:
                    ans=walk(k+1,z+[v])
                    if ans is not None:return ans
            return None
        ans=walk(i+1,[first])
        if ans is not None:return ans
    return None

def primitive(D,di,x,h,blocks):
    for block in blocks:
        i,j,c=block
        for t,ex in [(0,[0]*(j-i)),(1,[D-v for v in h[i:j]])]:
            alt=options_exists(D,di,x,h,block,t,ex)
            if alt is not None:
                z=[0]*len(h) if t==0 else [D-v for v in h];z[i:j]=alt;return z
    for t in range(2,D):
        z=[]
        for block in blocks:
            ans=options_exists(D,di,x,h,block,t)
            if ans is None:break
            z+=ans
        else:return z
    return None

def solve(A,b):
    n=len(A);M=[list(map(Fraction,row))+[Fraction(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[i],M[j]=M[j],M[i];v=M[j][j];M[j]=[u/v for u in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[a-v*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]

def in_lattice(D,h,lam):
    return any(all((v+Fraction(t*a,D)).denominator==1 for v,a in zip(lam,h)) for t in range(D))

def det(A):
    a=[list(row) for row in A];n=len(a)
    if not n:return 1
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

def minor_gcd(A,k):
    g=0
    for I in itertools.combinations(range(len(A)),k):
        for J in itertools.combinations(range(len(A[0])),k):
            g=math.gcd(g,det([[A[i][j] for j in J] for i in I]))
            if g==1:return 1
    return g

def labels_small(D,di,blocks,x,N):
    m=math.prod(N)//D;local=[];q=[]
    for i,j,c in blocks:
        r=[0]*(j-i);r[-1]=1
        for k in range(j-i-2,-1,-1):r[k]=-di[i+k+1]*r[k+1]
        local.append(r);q.append(sum(a*b for a,b in zip(r,x[i:j])))
    if len(N)==1:coeff=[1]
    else:
        coeff=next((list(v) for v in itertools.product(*[range(0,m,m//math.gcd(m,t)) for t in N]) if math.gcd(m,*v)==1 and sum(a*b for a,b in zip(v,q))%m==0),None)
        if coeff is None:return None
    r=[u*v%m for u,rs in zip(coeff,local) for v in rs]
    assert math.gcd(m,*r)==1
    return r

def low_bound_checks():
    n=0
    for d in range(2,101):
        D=d+1
        # exact rational form, including exponent -1 at d=2
        z=Fraction(D*(D+1)**3)*Fraction(2*D-1)**(d-3)
        assert z>bound(d)
        if d>=3:
            t=d-3
            poly=2*t**5+62*t**4+529*t**3+1830*t**2+2700*t+1625
            assert poly==(d+2)**3*((2*d-1)**2+2*(d-3)*(2*d-1)+2*(d-3)*(d-4))-d*(d+1)*(2*d-1)**3 and poly>0
        n+=1
    return n

audit=Counter();
def validate(D,h,di,blocks):
    A,f,x,N,cy=block_data(D,h,di,blocks);m=math.prod(N)//D
    if D<=5:
        assert cy==(minor_gcd([row+[x[i]] for i,row in enumerate(A)],len(h)-1)==1)
        audit['independent_cyclic_minors']+=1
    if not cy:return 'noncyclic',None
    z=primitive(D,di,x,h,blocks)
    if z is not None:
        y=[sum(a*b for a,b in zip(row,z))//D for row in A]
        assert all(sum(a*b for a,b in zip(row,z))%D==0 for row in A)
        assert any(y) and y!=x and all(0<=v<=w for v,w in zip(y,x))
        # Independently compare negative witness and direct small residue enumeration.
        audit['proper_witnesses']+=1
        if D<=4:
            r=labels_small(D,di,blocks,x,N);assert r is not None
            assert all(sum(a*b for a,b in zip(c,r))%m==0 for c in zip(*A))
            assert sum(a*b for a,b in zip(x,r))%m==0 and sum(a*b for a,b in zip(y,r))%m==0
            good=[v for v in itertools.product(*(range(w+1) for w in x)) if sum(a*b for a,b in zip(v,r))%m==0]
            assert len(good)>2
            audit['independent_residue_boxes']+=1
            dual=solve(list(zip(*A)),[1]*len(h));assert min(dual)>0 and sum(a*b for a,b in zip(dual,x))==D-1
            audit['positive_dual_negative_cases']+=1
            return 'nonprimitive',dict(y=y,x=x,r=r,dual=list(map(str,dual)))
        return 'nonprimitive',dict(y=y)
    s=len(h)
    e=[[int(i==j) for i in range(s)] for j in range(s)]
    if any(in_lattice(D,h,solve(A,v)) for v in e) or any(in_lattice(D,h,solve(A,[a-b for a,b in zip(e[i],e[j])])) for i,j in itertools.combinations(range(s),2)):return 'collision',None
    dual=solve(list(zip(*A)),[1]*s)
    if min(dual)<=0:return 'dual_negative',None
    assert sum(v*w for v,w in zip(dual,x))==D-1 and sum(f)==D-1
    return 'sharp',dict(D=D,h=h,diag=di,blocks=blocks,x=x,modulus=m,dual=list(map(str,dual)))

def run():
    results=[]
    for D in range(3,11):
        d=D-1;s=D+1;ref=bound(d);stats=Counter();win=None;negative=None;seen=set()
        for a in range(1,D//2+1):
            if math.gcd(a,D)!=1:continue
            b=D-a;hs=set()
            for i,j,k in itertools.permutations(range(s),3):
                h=[1]*s;h[i]=a;h[j]=b;h[k]=2;hs.add(tuple(h))
            for h in sorted(hs):
              for blocks in [[(0,s,False)],[(0,s,True)]]+ [[(0,t,c1),(t,s,c2)] for t in range(1,s) for c1,c2 in itertools.product((False,True),repeat=2) if (not c1 or t>=2) and (not c2 or s-t>=2)]:
                # canonicalize block order and cycle rotations; orientation of path fixed.
                key=[]
                for i,j,c in blocks:
                    v=tuple(h[i:j])
                    if c:v=min(v[k:]+v[:k] for k in range(len(v)))
                    key.append((c,v))
                key=tuple(sorted(key))
                if key in seen:continue
                seen.add(key)
                z=build(D,h,blocks);stats['templates']+=1
                if z is None:continue
                di,N=z;stats['integral']+=1
                if math.prod(N)//D>=ref:continue
                stats['smaller_minimal']+=1
                # All larger congruent diagonals below the same ref, monotone by block product.
                steps=[D//math.gcd(D,v) for v in h]
                def index(vals):
                    return math.prod(abs(math.prod(vals[i:j])+((-1)**(j-i-1) if c else 0)) for i,j,c in blocks)//D
                def search(k,vals):
                    if k==s:
                        m=index(vals)
                        state,ex=validate(D,h,vals,blocks);stats[state]+=1;stats['tested']+=1
                        return [(m,ex,state,vals[:])]
                    ans=[];v=di[k]
                    while index(vals+[v]+di[k+1:])<ref:
                        ans.extend(search(k+1,vals+[v]));v+=steps[k]
                    return ans
                for m,ex,state,vals in search(0,[]):
                    if state=='sharp' and (win is None or m<win['modulus']):win=ex
                    if state=='nonprimitive' and (negative is None or m<negative['modulus']):negative=dict(h=h,diag=vals,blocks=blocks,modulus=m,**ex)
        r=dict(D=D,ref=ref,stats=dict(stats),win=win,negative=negative);results.append(r);print(json.dumps(r),flush=True)
if __name__=='__main__':
    n=low_bound_checks();run();print(json.dumps(dict(audit=dict(audit),low_bound_checks=n)),flush=True)
~~~

~~~json
{"D": 3, "ref": 18, "stats": {"templates": 26, "integral": 26, "smaller_minimal": 1, "nonprimitive": 1, "tested": 1}, "win": null, "negative": {"h": [1, 1, 2, 2], "diag": [5, 3, 2, 2], "blocks": [[0, 2, false], [2, 4, true]], "modulus": 15, "y": [2, 1, 0, 1], "x": [4, 2, 1, 1], "r": [12, 1, 5, 5], "dual": ["1/5", "4/15", "1/3", "1/3"]}}
{"D": 4, "ref": 240, "stats": {"templates": 95, "integral": 26, "smaller_minimal": 3, "nonprimitive": 5, "tested": 5}, "win": null, "negative": {"h": [1, 1, 1, 3, 2], "diag": [4, 7, 5, 2, 2], "blocks": [[0, 1, false], [1, 5, false]], "modulus": 140, "y": [2, 4, 3, 1, 0], "x": [3, 6, 4, 1, 1], "r": [35, 120, 4, 138, 1], "dual": ["1/4", "1/7", "6/35", "29/70", "41/140"]}}
{"D": 5, "ref": 4900, "stats": {"templates": 491, "integral": 491, "smaller_minimal": 33, "nonprimitive": 21, "tested": 38, "noncyclic": 17}, "win": null, "negative": {"h": [1, 1, 2, 2, 3, 1], "diag": [5, 8, 4, 6, 3, 5], "blocks": [[0, 1, false], [1, 6, false]], "modulus": 2880, "y": [3, 5, 1, 1, 0, 3]}}
{"D": 6, "ref": 119070, "stats": {"templates": 273, "integral": 57, "smaller_minimal": 9, "nonprimitive": 29, "tested": 45, "noncyclic": 16}, "win": null, "negative": {"h": [1, 1, 1, 1, 1, 5, 2], "diag": [6, 11, 11, 11, 7, 2, 3], "blocks": [[0, 1, false], [1, 7, false]], "modulus": 55902, "y": [4, 8, 8, 8, 5, 1, 1]}}
{"D": 7, "ref": 4304454, "stats": {"templates": 3865, "integral": 3865, "smaller_minimal": 457, "nonprimitive": 582, "tested": 1124, "noncyclic": 542}, "win": null, "negative": {"h": [1, 1, 1, 1, 3, 2, 4, 1], "diag": [7, 13, 13, 11, 4, 5, 5, 7], "blocks": [[0, 1, false], [1, 8, false]], "modulus": 1301300, "y": [5, 10, 10, 8, 1, 2, 0, 5]}}
{"D": 8, "ref": 143947440, "stats": {"templates": 4420, "integral": 744, "smaller_minimal": 559, "nonprimitive": 13128, "tested": 29715, "noncyclic": 16587}, "win": null, "negative": {"h": [1, 1, 1, 1, 3, 1, 5, 1, 2], "diag": [8, 15, 15, 13, 5, 11, 3, 14, 4], "blocks": [[0, 1, false], [1, 9, false]], "modulus": 27027000, "y": [6, 12, 12, 10, 2, 8, 0, 11, 2]}}
{"D": 9, "ref": 7381125000, "stats": {"templates": 9851, "integral": 9851, "smaller_minimal": 1285, "nonprimitive": 1592, "tested": 4622, "noncyclic": 3030}, "win": null, "negative": {"h": [1, 1, 1, 1, 1, 4, 2, 1, 5, 1], "diag": [9, 17, 17, 17, 14, 4, 13, 13, 7, 9], "blocks": [[0, 1, false], [1, 10, false]], "modulus": 2929287816, "y": [7, 14, 14, 14, 11, 1, 8, 10, 0, 7]}}
{"D": 10, "ref": 310650513030, "stats": {"templates": 10110, "integral": 1430, "smaller_minimal": 628, "nonprimitive": 1561, "tested": 4647, "noncyclic": 3086}, "win": null, "negative": {"h": [1, 1, 1, 1, 1, 1, 1, 1, 1, 9, 2], "diag": [10, 19, 19, 19, 19, 19, 19, 19, 11, 2, 5], "blocks": [[0, 1, false], [1, 11, false]], "modulus": 98325891290, "y": [8, 16, 16, 16, 16, 16, 16, 16, 9, 1, 3]}}
{"audit": {"independent_cyclic_minors": 44, "proper_witnesses": 16919, "independent_residue_boxes": 6, "positive_dual_negative_cases": 6}, "low_bound_checks": 99}
~~~

~~~python
import itertools,math
from collections import Counter
def bound(d):
    if d==2:return 18
    return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
def min_diag(D,h,nxt):
    g=math.gcd(D,h)
    if nxt%g:return None
    step=D//g
    lo=max(2,((D if nxt==0 else 2*D-nxt)+h-1)//h, D+(-nxt*pow(h,-1,D))%D if nxt and h not in (1,2) else 0) # terminal must give x<h? terminal D*h>=D
    rr=(-nxt//g*pow(h//g,-1,step))%step if step>1 else 0
    return lo+(rr-lo)%step
def build(D,h,blocks):
    di=[];N=[]
    for i,j,cyclic in blocks:
        vals=[]
        for k in range(i,j):
            nxt=h[k+1] if k+1<j else (h[i] if cyclic else 0)
            t=min_diag(D,h[k],nxt)
            if t is None:return None
            vals.append(t)
        det=math.prod(vals)+((-1)**(j-i-1) if cyclic else 0)
        if det==0:return None
        di.extend(vals);N.append(abs(det))
    return di,N

if __name__=='__main__':
 import json
 results=[]
 for D in range(3,13):
    s=D+1;ref=bound(D-1);seen=set();st=Counter();best=None
    for a in range(1,D//2+1):
      if math.gcd(a,D)!=1:continue
      b=D-a
      hs=set()
      for i,j,k in itertools.permutations(range(s),3):
        h=[1]*s;h[i]=a;h[j]=b;h[k]=2;hs.add(tuple(h))
      for h in hs:
       for blocks in [[(0,s,False)],[(0,s,True)]]+ [[(0,t,c1),(t,s,c2)] for t in range(1,s) for c1,c2 in itertools.product((False,True),repeat=2) if (not c1 or t>=2) and (not c2 or s-t>=2)]:
        key=[]
        for i,j,c in blocks:
            v=tuple(h[i:j])
            if c:v=min(v[k:]+v[:k] for k in range(len(v)))
            key.append((c,v))
        key=tuple(sorted(key))
        if key in seen:continue
        seen.add(key);st['templates']+=1
        z=build(D,h,blocks)
        if z is None:continue
        di,N=z;st['integral']+=1;P=math.prod(N);assert P%D==0;m=P//D
        best=m if best is None else min(best,m)
        if m<ref:st['below']+=1
    results.append(dict(D=D,ref=ref,best=best,**dict(st)))
 print(json.dumps(results,indent=2))
~~~

~~~json
[
  {
    "D": 3,
    "ref": 18,
    "best": 15,
    "templates": 26,
    "integral": 26,
    "below": 1
  },
  {
    "D": 4,
    "ref": 240,
    "best": 300,
    "templates": 95,
    "integral": 26
  },
  {
    "D": 5,
    "ref": 4900,
    "best": 5880,
    "templates": 491,
    "integral": 491
  },
  {
    "D": 6,
    "ref": 119070,
    "best": 177870,
    "templates": 273,
    "integral": 57
  },
  {
    "D": 7,
    "ref": 4304454,
    "best": 5110560,
    "templates": 3865,
    "integral": 3865
  },
  {
    "D": 8,
    "ref": 143947440,
    "best": 200475000,
    "templates": 4420,
    "integral": 744
  },
  {
    "D": 9,
    "ref": 7381125000,
    "best": 8599322160,
    "templates": 9851,
    "integral": 9851
  },
  {
    "D": 10,
    "ref": 310650513030,
    "best": 414276123690,
    "templates": 10110,
    "integral": 1430
  },
  {
    "D": 11,
    "ref": 16617075628010,
    "best": 23547946181760,
    "templates": 47023,
    "integral": 47023
  },
  {
    "D": 12,
    "ref": 1038464426615616,
    "best": 1453765130756484,
    "templates": 20034,
    "integral": 2444
  }
]
~~~
