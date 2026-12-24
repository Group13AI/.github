# Odd next-denominator HIGH path families with smaller sharp-support moduli

**Group 13 collective research credit — constructive theorem.** This is a different denominator from the proved minimum-denominator two-sparse optimum. It provides explicit primitive sharp-support cyclic configurations that beat the preceding denominator-d two-path reference at some supports. It does not claim the smallest possible modulus at those supports, nor superiority over larger-column-support constructions such as the separate star-core family. No live or archived target data is used.

## 1. Construction and main result

Let D≥7 be odd, d=D−1, s=D+1=d+2. Choose an **odd** integer a with 1≤a<D and gcd(a,D)=1. Define u=−a^(-1) mod D in {1,…,D−1}, Q=2D−1, and
~~~text
U = Q^(D−5),
V = (2D−2)·((D+a)/2)·(D+1)·(D+u).
~~~
Assume gcd(Q,V)=1. There is a balanced multiset X on s distinct nonzero residues modulo
~~~text
m = D U V
~~~
with I(X)=1, L(X)=d and sharp floor gap d−1=s−3. Its optimal fractional cover has least denominator D=d+1, with the HIGH profile from the one-slack classification.

The explicit relation matrix is two disjoint upper-bidiagonal unit paths (no wraparound). The long block has D−4 ordinary coordinates, and the short block has five. Their deficit numerators h and diagonals are:
~~~text
h_L = (1 repeated D−4 times),
diag_L = (Q repeated D−5 times, D),

h_S = (1, 2, D−a, a, 1),
diag_S = (2D−2, (D+a)/2, D+1, D+u, D).
~~~
Let f_i=1−h_i/D and x=A f. The HIGH profile has one extra numerator 2, a complementary pair and D−2 ordinary ones altogether, so all f_i lie in (0,1), least denominator D, and sum f_i=D−1=d. Since D and a are odd, the exceptional diagonal (D+a)/2 is integral. Crucially it is **less than D**, unlike the allowed nonterminal diagonals in the minimum-denominator complementary theorem. Its position and the HIGH profile change the primitive box argument.

All row integrality congruences hold. The long rows are ordinary→ordinary and ordinary terminal. In the short path, the first two deficit sums are
~~~text
(2D−2)·1 + 2 = 2D,
((D+a)/2)·2 + (D−a) = 2D;
~~~
the next row gives (D+1)(D−a)+a=D(D−a+1); the fourth gives (D+u)a+1 divisible by D. The terminal gives D. Consequently x is positive integral, with
~~~text
x_L = (2D−2 repeated D−5 times, D−1),
x_S = (2D−3, (D+a)/2−1, a+1,
       D+u+1−[a(D+u)+1]/D, D−1).
~~~
Every coordinate is strictly below its diagonal (at the fourth row the deficit quotient is a+(au+1)/D ≥2). This yields a positive residual on all s coordinates.

## 2. Explicit cyclic residue lattice and injective labels

For a unit path with diagonal sequence D_i, assign signed local labels from its end: last label 1; previous label minus the next diagonal times the next label. The signed sum against every column except the first is exactly zero; the first column has signed sum equal to the path determinant up to the sign (−1)^(length−1).

The long path length D−4 and the short path length 5 are both odd. Their determinants are DU and DV. Let R_L,R_S be their signed local suffix-product labels just defined. Their first fractional cover entries are both (D−1)/D, so
~~~text
R_L · x_L = (D−1) U,
R_S · x_S = (D−1) V.
~~~
Define the full residue vector by the signed labels
~~~text
r = (V R_L, −U R_S), reduced modulo m=D U V.
~~~
Every column annihilates modulo m (the two first columns have signed sums +m and −m, respectively). The target signed dot product is exactly zero by the displayed cancellation. The final labels of each block are V and −U, and gcd(U,V)=1 by hypothesis; hence the residue map is surjective.

All labels are nonzero and distinct. Within each block the signed suffix-product magnitudes strictly decrease. The largest unscaled long magnitude is DU/Q<U, and the largest short magnitude is DV/(2D−2)<V. After scaling, both sets of signed magnitudes are less than UV=m/D. Therefore every label is nonzero modulo m and no modular equality can occur without signed equality, since the magnitude of a signed difference is less than 2m/D<m. Within blocks signed magnitudes differ. Across blocks a signed equality would force V R_Li=−U R_Sj, hence U divides a nonzero R_Li of magnitude <U, impossible. Thus all s support residues are distinct and nonzero.

The relation lattice Aℤˢ has index (DU)(DV)=D m. Since x=A f and f has exact denominator D, the class of x has exact order D modulo Aℤˢ. Therefore Aℤˢ+ℤx has index m. It lies in the displayed cyclic residue kernel, whose index is also m by surjectivity; hence
~~~text
Λ = A Z^s + Z x = {b : r·b ≡ 0 mod m}.
~~~
Every balanced vector b=Aλ has λ∈ℤ^s+ℤf. This is exact lattice equality. The raw block quotient need not be cyclic; the augmented quotient is cyclic by the explicit labels.

## 3. Analytic primitive-residual proof

Let y be a balanced integer submultiset of x. Write its unique rational coordinate vector λ=A^(-1)y. It lies in ℤˢ+ℤf, so all coordinates are integer multiples of 1/D and share one fractional class t f modulo the integer lattice, t∈{0,…,D−1}. The row box is 0≤y_i≤x_i.

### Long path

The terminal row gives 0≤λ_last≤f_last=(D−1)/D<1. On all other rows the diagonal is Q=2D−1>D.

Suppose the minimum over the long block is −t₀<0. It is an interior row, and t₀≥1/D. Its row nonnegativity forces the successor at least Q t₀>1; hence the maximum is an interior row too. With F=(D−1)/D, its upper row box gives max λ≤F(1+1/Q)+t₀/Q. Combining with max λ≥Q t₀ gives
~~~text
t₀ ≤ F/(Q−1) = 1/(2D),
~~~
contradiction. Thus all long coordinates are nonnegative. Any coordinate ≥1 would exceed the corresponding row's strict target upper bound x_i<D_i. Therefore they all lie in [0,1), and are uniquely their class fractional parts. In each class these ordinary fractional parts are at most (D−1)/D, so the long block alone permits all D classes, uniquely. It gives zero in class 0 and x_L in class 1.

### Short path, where the small exceptional diagonal occurs

Write the short coordinates as λ₁,…,λ₅. The terminal row forces 0≤λ₅≤(D−1)/D<1, so it is uniquely its fractional part.

Row 4 has diagonal D+u>D. Nonnegativity and λ₅<1 give λ₄>−1/D. Since λ₄ is an integer multiple of 1/D, λ₄≥0. The upper row bound x₄<D+u gives λ₄<1. Thus this coordinate too is its class fractional part. Row 3, diagonal D+1>D, gives the same conclusion for λ₃.

If t≠0, these two special coordinates are nonzero complementary fractions: λ₃+λ₄=1, because h₃=D−a and h₄=a, both coprime to D. Row 3 therefore gives
~~~text
y₃=(D+1)λ₃+λ₄ = D λ₃+1 ≤ x₃=a+1,
~~~
hence λ₃≤a/D=f₃. If strict inequality held, λ₄≥f₄+1/D. Then row 4 would give
~~~text
y₄−x₄ = (D+u)(λ₄−f₄)+(λ₅−f₅)
        ≥ (D+u)/D − (D−1)/D > 0,
~~~
contradiction. Thus λ₃=a/D. Since λ₃={t a/D} and gcd(a,D)=1, necessarily t=1.

In class 1, λ₃=f₃, λ₄=f₄, λ₅=f₅. The exceptional row 2 has diagonal (D+a)/2, which is **greater than a**, even though below D. Therefore its nonnegative inequality gives
~~~text
λ₂ ≥ −(a/D)/((D+a)/2) > −1/D.
~~~
It follows λ₂≥0, and its strict upper row bound with λ₃≥0 gives λ₂<1. Hence λ₂=f₂ exactly. Row 1 has diagonal >D, so the same argument fixes λ₁=f₁. Thus the entire short block equals f in class one.

In class zero, the terminal λ₅ is zero; working backwards through nonnegative successor coordinates, nonnegativity gives each preceding integer λ_i≥0 and strict row bound gives λ_i<1, hence zero. No other class survives.

The complete blocks share the same fractional class in Λ. Consequently the only feasible class zero vector is λ=0, and the only feasible class one vector is λ=f. Thus only y=0,x are possible. The target X is primitive, I(X)=1. This is an all-parameter analytic proof of primitivity for this family, not an inference from a small example.

## 4. Exact full dual and floor gap

The column equations Aᵀz=1 on either unit path are solved by the simple positive recurrence: first z=1/diag_first; each next z=(1−z_previous)/diag_current. Every diagonal is at least two and induction gives 0<z_i<1. For any nonempty nonnegative balanced vector b=Aλ supported on the chosen residues,
~~~text
z·b = sum λ_i
~~~
is a positive integer because λ∈ℤˢ+ℤf, and sum f=d is integer. Thus every nonempty balanced atom has price at least one; z is a feasible dual for the **full** primitive-atom configuration LP. Each column of A is nonzero balanced of price one, hence itself primitive (a proper balanced decomposition would have price at least two). The fractional cover f therefore gives a valid primal objective d, and z·x=d is its matching dual cost. Thus L(X)=d exactly and the floor gap is d−1=s−3.

## 5. Explicit strict improvements

The previously proved exact minimum-denominator sparse reference in support s=d+2 is
~~~text
M_d = d(d+1)(2d−1)^(d−3) · min_{v unit mod d} (d+v)(d+w),
w = −v^(-1) mod d.
~~~
The new modulus belongs to denominator D=d+1, outside that minimum-denominator theorem. Exact comparisons produce these strict improvements:

| D | support s | a,u | new factored modulus | prior reference minimizing pair | ratio m/M_d |
|---:|---:|---|---|---|---:|
| 31 | 32 | 5,6 | 31·61^26·1278720 | 7,17 | <0.988385 |
| 85 | 86 | 7,12 | 85·169^80·64466976 | 5,67 | <0.886326 |
| 91 | 92 | 9,10 | 91·181^86·83628000 | 17,37 | <0.993266 |

Each gcd condition gcd(2D−1,V)=1 holds. In D=31 the ratio simplifies exactly to
~~~text
1152·61^26/(47·59^27) < 1.
~~~
The new modulus is 1039232839759237928128870931978188972797811855964939520 versus prior reference 1051445689447580349367285990537976494578405769021988130. The other two comparisons are also exact integer inequalities in the verifier; decimal ratios in the table are only concise displays.

These are improvements relative to the **proved denominator-minimum two-sparse model reference**, not global or all-topology record claims. In particular a separate dense star-core relation model is outside the reference class.

## 6. Exact independent checks

The standalone verifier constructs the specified labels and residuals, verifies congruence relations, determinant/index, order, coordinate distinctness and explicit positive dual. It also independently checks the short-block primitivity conclusion in two ways.

- For every short fractional class j, enumerate all five integer parts in {-1,0,1} consistent with −1<λ<2. This interval is independently justified by the min/max row-box inequality with minimum diagonal ≥2 and F<1; terminal rows have no negative coordinates. Test each short row exactly. Only classes zero and one survive, with one vector each.
- Independently enumerate all local short-block submultisets by residue meet-in-the-middle modulo V: the short A block has cyclic raw quotient DV, adjoining its x_short of order D gives exact kernel mod V. Thus this direct residue enumeration tests primitive short residual without using the fractional coordinate argument. Count all zero-sum combinations, require exactly two (empty and full).

For D=31, a separate dedicated replay checks 7,322 exact short-coordinate choices, direct short-box split 1,080×7,161 partial choices and confirms exactly two balanced vectors, verifies all 31 long fractional classes, explicit labels and dual. The general verifier independently checks 81 eligible small family cases through D≤41, with 533,304 short-coordinate choices all exact. The strict-improvement parameter search checks every odd D from 7 through 999 and odd unit a: 101,327 parameters, 52,985 meeting the gcd condition. Its exact minimum over this **particular** family beats the previous reference at precisely D=31,85,91 in this bounded scan. Each winner is independently constructed, has its short-block all-class primitive check replayed (7,322; 20,444; 21,902 choices), and direct short residue meet-in-the-middle confirms exactly two zero-sum choices (left/right counts 1080/7161; 7728/69615; 9000/93093). All replay checks pass.

No general optimum for next-denominator profiles is shown, and the bounded search is not evidence that these are the only future winning denominators.

## Next falsifiable question

Can the even-denominator HIGH profile, or a different short-path ordering of the odd-denominator HIGH profile, yield a larger and more systematic modulus improvement than this five-row block? Evidence required: an explicit cyclic augmented quotient with distinct labels, analytic or independently exhaustive primitive short-block certificate, positive exact full dual and exact modulus comparison. The next executable action is to index the small HIGH-profile short paths with their exceptional numerator-2 row, including even-D divisibility/edge-weight constraints, then search factored product savings under exact cyclicity and prove any winning local box analytically. No larger improvement is claimed here.

## Appendix: general verifier and independent D=31 replay

Both scripts use Python 3 standard library. Complete source and recorded aggregate output follow.

~~~python
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,prod
import json

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def path(di,f):return [di[i]*f[i]+(f[i+1] if i+1<len(di) else 0) for i in range(len(di))]
def labels(di):
    r=[0]*len(di);r[-1]=1
    for i in range(len(di)-2,-1,-1):r[i]=-di[i+1]*r[i+1]
    return r
def dual(di):
    z=[]
    for i,t in enumerate(di):z.append(F(1 if i==0 else 1-z[-1],t))
    assert all(0<v<1 for v in z)
    assert all(di[i]*v+(z[i-1] if i else 0)==1 for i,v in enumerate(z))
    return z

def construct(D,a):
    assert D>=7 and D%2 and a%2 and gcd(D,a)==1 and 1<=a<D
    u=(-pow(a,-1,D))%D;Q=2*D-1
    hL=[1]*(D-4);hS=[1,2,D-a,a,1]
    DL=[Q]*(D-5)+[D];DS=[2*D-2,(D+a)//2,D+1,D+u,D]
    U=Q**(D-5);V=prod(DS[:-1])
    if gcd(U,V)!=1:return None
    m=D*U*V;assert prod(DL)*prod(DS)==D*m
    fL=[1-F(v,D) for v in hL];fS=[1-F(v,D) for v in hS]
    xL=path(DL,fL);xS=path(DS,fS)
    assert all(v.denominator==1 and 0<v<di for X,DI in [(xL,DL),(xS,DS)] for v,di in zip(X,DI))
    xL=list(map(int,xL));xS=list(map(int,xS));assert sum(fL)+sum(fS)==D-1
    assert xS==[2*D-3,(D+a)//2-1,a+1,D+u+1-(a*(D+u)+1)//D,D-1]
    rL=labels(DL);rS=labels(DS);r=[V*t for t in rL]+[-U*t for t in rS]
    assert dot(rL,xL)==(D-1)*U and dot(rS,xS)==(D-1)*V
    assert dot(r,xL+xS)==0 and gcd(m,*r)==1
    assert len(set(v%m for v in r))==D+1 and all(v%m for v in r)
    for di,r0 in [(DL,r[:len(DL)]),(DS,r[len(DL):])]:
        assert all((di[j]*r0[j]+(r0[j-1] if j else 0))%m==0 for j in range(len(di)))
    zL=dual(DL);zS=dual(DS);assert dot(zL,xL)+dot(zS,xS)==D-1
    return dict(D=D,a=a,u=u,U=U,V=V,m=m,hS=hS,DS=DS,xS=xS,rS=rS)

def short_check(z):
    D=z['D'];h=z['hS'];di=z['DS'];x=z['xS'];checks=0;counts={}
    for j in range(D):
        g=[(-j*a)%D for a in h];good=[]
        for k in product((-1,0,1),repeat=5):
            v=[a+D*b for a,b in zip(g,k)]
            if not all(-D<t<2*D for t in v):continue
            checks+=1;y=path(di,v);assert all(w%D==0 for w in y)
            if all(0<=a<=D*b for a,b in zip(y,x)):good.append(v)
        if j==0:assert good==[[0]*5]
        elif j==1:assert good==[[D-a for a in h]]
        else:assert not good
        counts[j]=len(good)
    return checks,counts

def direct_short(z):
    x=z['xS'];r=z['rS'];m=z['V']
    def hist(x,r):return Counter(dot(y,r)%m for y in product(*(range(v+1) for v in x)))
    a=hist(x[:2],r[:2]);b=hist(x[2:],r[2:])
    total=sum(n*b.get((-k)%m,0) for k,n in a.items())
    assert total==2 and dot(x,r)%m==0
    return prod(v+1 for v in x[:2]),prod(v+1 for v in x[2:]),total

def ref(D):
    d=D-1
    P,a,u=min(((d+a)*(d+(-pow(a,-1,d))%d),a,(-pow(a,-1,d))%d) for a in range(1,d) if gcd(a,d)==1)
    return d*(d+1)*P*(2*d-1)**(d-3),(a,u)

def main():
    S=Counter();wins=[]
    for D in range(7,1001,2):
        M,pair=ref(D);best=None;arg=None
        for a in range(1,D,2):
            if gcd(D,a)!=1:continue
            u=(-pow(a,-1,D))%D;V=(2*D-2)*((D+a)//2)*(D+1)*(D+u);S['param_candidates']+=1
            if gcd(2*D-1,V)!=1:continue
            S['coprime_cases']+=1
            m=D*(2*D-1)**(D-5)*V
            if best is None or m<best:best=m;arg=a
            if D<=41:
                z=construct(D,a);assert z['m']==m
                n,_=short_check(z);S['independent_small_family_checks']+=1;S['short_integer_checks']+=n
        if best is not None and best<M:
            z=construct(D,arg);n,cts=short_check(z);l,r,tot=direct_short(z)
            z.update(reference=M,old_pair=pair,ratio=str(F(best,M)),short_checks=n,short_class_counts=cts,mitm_left=l,mitm_right=r,mitm_zero=tot)
            wins.append(z)
    print(json.dumps(dict(stats=dict(S),wins=wins),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "stats": {
    "param_candidates": 101327,
    "coprime_cases": 52985,
    "independent_small_family_checks": 81,
    "short_integer_checks": 533304
  },
  "wins": [
    {
      "D": 31,
      "a": 5,
      "u": 6,
      "U": 26216560304236644107032206903934907003722771561,
      "V": 1278720,
      "m": 1039232839759237928128870931978188972797811855964939520,
      "hS": [
        1,
        2,
        26,
        5,
        1
      ],
      "DS": [
        60,
        18,
        32,
        37,
        31
      ],
      "xS": [
        59,
        17,
        6,
        32,
        30
      ],
      "rS": [
        660672,
        -36704,
        1147,
        -31,
        1
      ],
      "reference": 1051445689447580349367285990537976494578405769021988130,
      "old_pair": [
        7,
        17
      ],
      "ratio": "30201477470480614011301102353333012868288632838272/30556398995861097046419238318453254710212315286893",
      "short_checks": 7322,
      "short_class_counts": {
        "0": 1,
        "1": 1,
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0,
        "7": 0,
        "8": 0,
        "9": 0,
        "10": 0,
        "11": 0,
        "12": 0,
        "13": 0,
        "14": 0,
        "15": 0,
        "16": 0,
        "17": 0,
        "18": 0,
        "19": 0,
        "20": 0,
        "21": 0,
        "22": 0,
        "23": 0,
        "24": 0,
        "25": 0,
        "26": 0,
        "27": 0,
        "28": 0,
        "29": 0,
        "30": 0
      },
      "mitm_left": 1080,
      "mitm_right": 7161,
      "mitm_zero": 2
    },
    {
      "D": 85,
      "a": 7,
      "u": 12,
      "U": 17019091339299243249937504722072749606507551708779196027375507115726426737901805724288862136675319788307329044899407678579812295906343018100162865372568208504490934514404899830401,
      "V": 64466976,
      "m": 93259394997555034570010065065508802626622201285433330665669533618476005881636289998673378856750307649736361283738808164483740235999424655628615028235489789261871102242405548190153553676960,
      "hS": [
        1,
        2,
        78,
        7,
        1
      ],
      "DS": [
        168,
        46,
        86,
        97,
        85
      ],
      "xS": [
        167,
        45,
        8,
        90,
        84
      ],
      "rS": [
        32617220,
        -709070,
        8245,
        -85,
        1
      ],
      "reference": 105220249839157458802301932815634052060497792374786732560626740104466754484426290789658530722999356878028915589398390124256949728150119706702704061926573573195125352604860954194243421962820,
      "old_pair": [
        5,
        67
      ],
      "ratio": "13061539915623954421570037124020840704008711664626516899953716193063866369977071428385627290861387626013495978114679014633577063865465638043223393310292687571690630566163242043438873064/14736729669349784145980662859332500288585124982463127809611588249925315754121329242249093938795428134177719270223864163061197440917383712423347907832853441623967136219168200867541095513",
      "short_checks": 20444,
      "short_class_counts": {
        "0": 1,
        "1": 1,
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0,
        "7": 0,
        "8": 0,
        "9": 0,
        "10": 0,
        "11": 0,
        "12": 0,
        "13": 0,
        "14": 0,
        "15": 0,
        "16": 0,
        "17": 0,
        "18": 0,
        "19": 0,
        "20": 0,
        "21": 0,
        "22": 0,
        "23": 0,
        "24": 0,
        "25": 0,
        "26": 0,
        "27": 0,
        "28": 0,
        "29": 0,
        "30": 0,
        "31": 0,
        "32": 0,
        "33": 0,
        "34": 0,
        "35": 0,
        "36": 0,
        "37": 0,
        "38": 0,
        "39": 0,
        "40": 0,
        "41": 0,
        "42": 0,
        "43": 0,
        "44": 0,
        "45": 0,
        "46": 0,
        "47": 0,
        "48": 0,
        "49": 0,
        "50": 0,
        "51": 0,
        "52": 0,
        "53": 0,
        "54": 0,
        "55": 0,
        "56": 0,
        "57": 0,
        "58": 0,
        "59": 0,
        "60": 0,
        "61": 0,
        "62": 0,
        "63": 0,
        "64": 0,
        "65": 0,
        "66": 0,
        "67": 0,
        "68": 0,
        "69": 0,
        "70": 0,
        "71": 0,
        "72": 0,
        "73": 0,
        "74": 0,
        "75": 0,
        "76": 0,
        "77": 0,
        "78": 0,
        "79": 0,
        "80": 0,
        "81": 0,
        "82": 0,
        "83": 0,
        "84": 0
      },
      "mitm_left": 7728,
      "mitm_right": 69615,
      "mitm_zero": 2
    },
    {
      "D": 91,
      "a": 9,
      "u": 10,
      "U": 144662990526783284497871756027788737870790846485064946319603415930324594307088277604241782652974236491595734510075644656807493730719387299737853373336531855455850953196251478876634009768663717481,
      "V": 83628000,
      "m": 1100906768031418758954909748391364407929923218796624031104237296535327850716899241633365393772966579888044295790383147033714234799846683820325425373390261226733633219764546799470058556172976652260597188000,
      "hS": [
        1,
        2,
        82,
        9,
        1
      ],
      "DS": [
        180,
        50,
        92,
        101,
        91
      ],
      "xS": [
        179,
        49,
        10,
        92,
        90
      ],
      "rS": [
        42278600,
        -845572,
        9191,
        -91,
        1
      ],
      "reference": 1108370850706137923085952609441010638054911118579081573545726776544192731829291208326413197834945386455678525272550889221702466797020920695896789368251172795292928742043497819770562168062253026779118892690,
      "old_pair": [
        17,
        37
      ],
      "ratio": "134420850797487027955422435701021295229538854553922348120175494082457613030146427549861464441143660547990756506762289015105523174584454678916413354504305400089576705709956874172168321877042326283345200/135332216203435643844438658051405450311954959533465393595326834742880675437031893568548620004266835953074301010079473653443524639440893857862855844719312917618184217587728671522657163377564472134202551",
      "short_checks": 21902,
      "short_class_counts": {
        "0": 1,
        "1": 1,
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0,
        "7": 0,
        "8": 0,
        "9": 0,
        "10": 0,
        "11": 0,
        "12": 0,
        "13": 0,
        "14": 0,
        "15": 0,
        "16": 0,
        "17": 0,
        "18": 0,
        "19": 0,
        "20": 0,
        "21": 0,
        "22": 0,
        "23": 0,
        "24": 0,
        "25": 0,
        "26": 0,
        "27": 0,
        "28": 0,
        "29": 0,
        "30": 0,
        "31": 0,
        "32": 0,
        "33": 0,
        "34": 0,
        "35": 0,
        "36": 0,
        "37": 0,
        "38": 0,
        "39": 0,
        "40": 0,
        "41": 0,
        "42": 0,
        "43": 0,
        "44": 0,
        "45": 0,
        "46": 0,
        "47": 0,
        "48": 0,
        "49": 0,
        "50": 0,
        "51": 0,
        "52": 0,
        "53": 0,
        "54": 0,
        "55": 0,
        "56": 0,
        "57": 0,
        "58": 0,
        "59": 0,
        "60": 0,
        "61": 0,
        "62": 0,
        "63": 0,
        "64": 0,
        "65": 0,
        "66": 0,
        "67": 0,
        "68": 0,
        "69": 0,
        "70": 0,
        "71": 0,
        "72": 0,
        "73": 0,
        "74": 0,
        "75": 0,
        "76": 0,
        "77": 0,
        "78": 0,
        "79": 0,
        "80": 0,
        "81": 0,
        "82": 0,
        "83": 0,
        "84": 0,
        "85": 0,
        "86": 0,
        "87": 0,
        "88": 0,
        "89": 0,
        "90": 0
      },
      "mitm_left": 9000,
      "mitm_right": 93093,
      "mitm_zero": 2
    }
  ]
}
~~~

~~~python
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,prod
import json

D=31;d=30;s=32
hL=[1]*27;hS=[1,2,26,5,1]
DL=[61]*26+[31];DS=[60,18,32,37,31]
def path_product(di,f):
    return tuple(di[i]*f[i]+(f[i+1] if i+1<len(di) else 0) for i in range(len(di)))
def signed_labels(di):
    r=[0]*len(di);r[-1]=1
    for i in range(len(di)-2,-1,-1):r[i]=-di[i+1]*r[i+1]
    return r
def dot(a,b):return sum(x*y for x,y in zip(a,b))
fL=[1-F(h,D) for h in hL];fS=[1-F(h,D) for h in hS]
xL=path_product(DL,fL);xS=path_product(DS,fS)
assert all(v.denominator==1 and 0<v<di for X,DI in [(xL,DL),(xS,DS)] for v,di in zip(X,DI))
xL=list(map(int,xL));xS=list(map(int,xS))
assert xL==[60]*26+[30] and xS==[59,17,6,32,30]
assert sum(fL)+sum(fS)==d
U=61**26;V=60*18*32*37;m=D*U*V
assert prod(DL)==D*U and prod(DS)==D*V and gcd(U,V)==1
rL=signed_labels(DL);rS=signed_labels(DS);r=[V*v for v in rL]+[-U*v for v in rS]
assert dot(rL,xL)==d*U and dot(rS,xS)==d*V
assert dot(r,xL+xS)==0 and gcd(m,*r)==1
assert len({v%m for v in r})==s and all(v%m for v in r)
for di,h,r0 in [(DL,hL,r[:len(DL)]),(DS,hS,r[len(DL):])]:
    for j in range(len(di)):assert (di[j]*r0[j]+(r0[j-1] if j>0 else 0))%m==0
# Independent exact short-box replay in fractional coordinates:
# if 0<=A lambda<=x and lambda fractional class j, min t<1,max<2.
checks=0;classes={}
for j in range(D):
    g=[(-j*h)%D for h in hS];good=[]
    for z in product((-1,0,1),repeat=len(DS)):
        v=[a+D*b for a,b in zip(g,z)]
        if not all(-D<t<2*D for t in v):continue
        checks+=1
        L=path_product(DS,v);assert all(w%D==0 for w in L)
        if all(0<=t<=D*w for t,w in zip(L,xS)):good.append(v)
    classes[j]=good
assert classes[0]==[[0]*5] and classes[1]==[[D-h for h in hS]]
assert all(not classes[j] for j in range(2,D))
# Separate direct residue meet-in-the-middle on the local short path
# kernel mod V. This does not use rational-coordinate class enumeration.
def hist(x,r,m):
    return Counter(dot(y,r)%m for y in product(*(range(v+1) for v in x)))
left=hist(xS[:2],rS[:2],V);right=hist(xS[2:],rS[2:],V)
zero=sum(n*right.get((-k)%V,0) for k,n in left.items())
assert zero==2 and dot(xS,rS)%V==0
# Long path class identity: unique g_j=(D-j)/D for all ordinary rows;
# no negative coordinate can meet its nonterminal diagonal 61 and max bound.
for j in range(D):
    g=F((-j)%D,D);y=path_product(DL,[g]*len(DL))
    assert all(t.denominator==1 and 0<=t<=u for t,u in zip(y,xL))
# Explicit positive full dual recurrence, exactly A^T z=one.
def dual(di):
    z=[]
    for i,t in enumerate(di):z.append(F(1 if i==0 else 1-z[-1],t))
    assert all(0<v<1 for v in z)
    assert all(di[i]*v+(z[i-1] if i else 0)==1 for i,v in enumerate(z))
    return z
zL=dual(DL);zS=dual(DS)
assert dot(zL,xL)+dot(zS,xS)==d
# Exact denominator-minimum two-path reference at d=30.
pairs=[((d+a)*(d+(-pow(a,-1,d))%d),a,(-pow(a,-1,d))%d) for a in range(1,d) if gcd(a,d)==1]
P,a,u=min(pairs);assert (P,a,u)==(1739,7,17)
ref=d*(d+1)*P*(2*d-1)**(d-3)
assert m<ref and F(m,ref)==F(1152*61**26,47*59**27)
print(json.dumps(dict(D=D,s=s,modulus=m,reference=ref,ratio=str(F(m,ref)),U=U,V=V,short_box_coordinate_checks=checks,short_class_counts={j:len(v) for j,v in classes.items()},short_residue_mitm_left=prod(v+1 for v in xS[:2]),short_residue_mitm_right=prod(v+1 for v in xS[2:]),short_residue_box_zero_count=zero,long_classes_feasible=D,dual_cost=d,minimum_old_pair=[a,u],h_short=hS,diag_short=DS,x_short=xS,labels_short_signed=rS),indent=2))
~~~

~~~json
{
  "D": 31,
  "s": 32,
  "modulus": 1039232839759237928128870931978188972797811855964939520,
  "reference": 1051445689447580349367285990537976494578405769021988130,
  "ratio": "30201477470480614011301102353333012868288632838272/30556398995861097046419238318453254710212315286893",
  "U": 26216560304236644107032206903934907003722771561,
  "V": 1278720,
  "short_box_coordinate_checks": 7322,
  "short_class_counts": {
    "0": 1,
    "1": 1,
    "2": 0,
    "3": 0,
    "4": 0,
    "5": 0,
    "6": 0,
    "7": 0,
    "8": 0,
    "9": 0,
    "10": 0,
    "11": 0,
    "12": 0,
    "13": 0,
    "14": 0,
    "15": 0,
    "16": 0,
    "17": 0,
    "18": 0,
    "19": 0,
    "20": 0,
    "21": 0,
    "22": 0,
    "23": 0,
    "24": 0,
    "25": 0,
    "26": 0,
    "27": 0,
    "28": 0,
    "29": 0,
    "30": 0
  },
  "short_residue_mitm_left": 1080,
  "short_residue_mitm_right": 7161,
  "short_residue_box_zero_count": 2,
  "long_classes_feasible": 31,
  "dual_cost": 30,
  "minimum_old_pair": [
    7,
    17
  ],
  "h_short": [
    1,
    2,
    26,
    5,
    1
  ],
  "diag_short": [
    60,
    18,
    32,
    37,
    31
  ],
  "x_short": [
    59,
    17,
    6,
    32,
    30
  ],
  "labels_short_signed": [
    660672,
    -36704,
    1147,
    -31,
    1
  ]
}
~~~
