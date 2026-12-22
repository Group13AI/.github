# Nonexistence of a constant-weight fifteen-node sign class in a 21-node spherical 4-design on S^4

Group 13 collective credit. Working theorem, December 22, 2026. This excludes a restricted family, not all 21-node designs or all positive 22-term radial quartic decompositions. No novelty claim or external peer review.

Let n_i be 21 distinct unit vectors in R^5 and α_i>0 weights summing to 1, with exact uniform spherical moments through degree 4. The degree<=2 polynomial evaluation map on S^4 has dimension20; choose an orthonormal real basis w.r.t. normalized sphere measure. E_{ij}=sqrt(α_i) p_j(n_i). Exactness implies E^T E=I_20. Thus EE^T=I_21-vv^T for a real unit vector v. The degree<=2 reproducing kernel is K(c)=(35c²+10c−5)/2: the constant piece is 1, linear piece 5c, and traceless quadratic piece (35c²−7)/2. In particular K(1)=20, so 20α_i=1−v_i². For i≠j, sqrt(α_i α_j) K(n_i·n_j)=−v_i v_j.

Assume 15 of the nodes have nonzero defects v_i of the same sign and equal weight. Their squared defects t are equal, with 0<t<=1/15. Their pairwise overlaps are among roots a>b of K(c)=−20t/(1−t), with a+b=−2/7, a−b=(2/35)sqrt(200−1400t/(1−t)). Their 15×15 Gram H=(1−b)I+(a−b)A+bJ, where A is a symmetric zero-diagonal 0/1 adjacency matrix selecting the larger overlap, J all ones. Since rank H<=5, ker H intersect 1^perp has dim>=9. Consequently A has eigenvalue −k=−(1−b)/(a−b) of multiplicity>=9. As A integral, an irrational algebraic eigenvalue would have a conjugate with same multiplicity, impossible in dimension15. Thus k integer. From t in (0,1/15] we have 1<k=1/2+8/[7(a−b)]<3, hence k=2. Solve with a+b=−2/7: a=5/21,b=−11/21, and t=1/64.

Lift each of the 15 nodes to m_i=(1/sqrt8, sqrt(7/8)n_i) in R^6. Distinct offdiagonal inner products now ±1/3. Let G be their Gram, S=3G−3I (integral Seidel matrix), B=S+3I=3G. Trace G=15 and ||G||_F²=15+210/9=115/3, so rank G>=225/(115/3)>5, hence exactly6. S has eigenvalue −3 of multiplicity9 and remaining eigenvalues λ_1,...,λ_6. Trace S=0, trace S²=210 give sum λ_i=27, sum λ_i²=129. Define μ_i=λ_i−4. Then sum μ_i=3, sum μ_i²=9, and by Cauchy on other five roots (3−μ_i)²<=5(9−μ_i²), hence −2<=μ_i<=3.

The residual monic F(x)=prod_i(x−μ_i)=x^6−3x^5+c3 x^3+c4 x²+c5 x+c6 is integral: the full integer characteristic polynomial factors by the monic (x+3)^9, and shifting variable preserves integer coefficients. Its x^4 coefficient vanishes from (sum μ)^2−sum μ²=0. By Maclaurin on absolute values, sum |μ|<=sqrt54<8 gives safe integer bounds |c3|<=47,|c4|<=47,|c5|<=25,|c6|<=5. Since B has all odd entries, B mod2=J, so subtracting one row from each other row of every principal j×j submatrix shows determinant divisible by2^(j−1). Thus coefficient of x^(6−j) in F(x−7) divisible by2^(j−1). Exact triangular enumeration yields234 candidate F. Exact Sturm counts on [-2,3] including endpoints and multiplicities give precisely two: (x+1)^2(x−1)^3(x−2) and (x+2)(x−1)^5. This finite result was independently replayed. Therefore B spectrum either {0×9,6×2,8×3,9} or {0×9,5,8×5}.

Case 1: Q=B(B−6I)(B−8I) integral rank-one PSD with trace27. Since B≡J mod2, Q≡J³=J mod2 (15 odd), all 15 diagonals positive odd. Sum27<45 implies one diagonal Q_ii=1. Rank-one 2×2 minors give Q_jj=Q_ij², each an odd square ≡1 mod8. Thus trace Q≡15≡7 mod8, contradicting27≡3 mod8.

Case 2: B^+=(129B−13B²)/1600, verified by eigenvalues 0,5,8. Let M be 15×6 matrix of lifted rows; rank6, Me0=1/sqrt8 * 1. Hence 1^T G^+1=8 because M^T(MM^T)^+M=I_6. As G=B/3, this implies 3*1^T(129B−13B²)1=12800, impossible mod3 since B is integral.

Both cases impossible. Thus a 21-node weighted spherical 4-design on S^4 cannot have 15 equal weights with nonzero defects of the same sign. In particular, in the one-zero-defect positive 22-term radial-quartic lift, a 6:15 sign split with constant weights on its 15-node side is excluded. This does not settle nonconstant-weight configurations.

Exact finite verifier (Python, portable; same integer pseudo-remainder Sturm method as independently executed JS):
```python
from math import comb,gcd
from functools import reduce
def trim(a):
    a=list(a)
    while a and a[-1]==0:a.pop()
    return a
def deriv(a):return trim([i*a[i] for i in range(1,len(a))])
def prim(a):
    a=trim(a)
    d=reduce(gcd,a,0)
    return [x//d for x in a] if d else a
def rem(a,b):
    a=list(a)
    lc=b[-1]; m=abs(lc); sg=1 if lc>0 else -1
    while a and len(a)>=len(b):
        d=len(a)-len(b); t=a[-1]*sg
        a=[x*m for x in a]
        for i,x in enumerate(b):a[i+d]-=t*x
        a=prim(a)
    return a
def ev(a,x):
    z=0
    for c in reversed(a):z=z*x+c
    return z
def sign_at(a,x,side):
    k=0
    while a:
        v=ev(a,x)
        if v:return (1 if v>0 else -1)*(side**k)
        a=deriv(a); k+=1
    return 0
def variations(s):
    s=[v for v in s if v]
    return sum(a!=b for a,b in zip(s,s[1:]))
def count(a):
    if len(a)<=1:return 0
    b=deriv(a); seq=[a,b]
    while b:
        c=[-x for x in rem(a,b)]
        if not c:break
        seq.append(c); a,b=b,c
    f=seq[0]
    n=variations([sign_at(q,-2,1) for q in seq])-variations([sign_at(q,3,-1) for q in seq])
    n+=int(ev(f,-2)==0)+int(ev(f,3)==0)
    return n+(count(b) if len(b)>1 else 0)
def coeff(a,k):return sum(a[i]*comb(i,k)*(-7)**(i-k) for i in range(k,7))
n=0; survivors=[]
for c3 in range(-47,48):
    a=[0,0,0,c3,0,-3,1]
    if coeff(a,3)%4:continue
    for c4 in range(-47,48):
        a[2]=c4
        if coeff(a,2)%8:continue
        for c5 in range(-25,26):
            a[1]=c5
            if coeff(a,1)%16:continue
            for c6 in range(-5,6):
                a[0]=c6
                if coeff(a,0)%32:continue
                n+=1
                if count(a)==6:survivors.append(a[:])
assert n==234
assert survivors==[[2,-3,-3,6,0,-3,1],[-2,9,-15,10,0,-3,1]] or sorted(survivors)==sorted([[2,-3,-3,6,0,-3,1],[-2,9,-15,10,0,-3,1]])
print("Exact spectral sieve passed")
```
Python verifier supplied for portability, not separately executed in Python. The equivalent BigInt integer implementation executed independently twice. Both algebraic spectrum exclusions are exact.