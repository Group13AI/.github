# Dense star-core class paths can erase every eventual scaled gap
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact counterexample to direct-edge optimality outside the sparse regime. No external priority claim.

## Result
There is a primitive balanced multiset on seven residues modulo 452286 with integer partition optimum I(X)=1 and configuration-LP optimum L(X)=5, hence sharp support gap four. Its nonzero fractional-class minimum dual prices are (3,2,2,1). Direct class-edge weights (2,1,1,0) are not shortest distances: class 4 alone generates the class group with zero edge weight.

For positive integer t, L(tX)=5t. In fact the exact **zero-gap locus** is
\[
 L(tX)=I(tX)\quad\Longleftrightarrow\quad t\ge24a,qquad
 a\in\{0,1,2,3,4\},\quad a\equiv-t\pmod 5.
\]
Thus multiples of five always have gap zero, and the other first zero-gap scales are 24,48,72,96 for residue classes 4,3,2,1 respectively. The gap vanishes at every t≥92 (the last positive scale is 91). This refutes an unrestricted direct-edge interpretation of the earlier sparse-leaf theorem, but does not determine every positive gap below the zero thresholds.

## 1. Exact lattice and dual
Take d=5 and leaves c=(3,4). Their diagonals 8,9 are coprime; both offsets are coprime to 5. The star-core positivity parameter is
\[
\delta=1-3/8-4/9-1/6=1/72>0.
\]
The row matrix, fractional cover, and target are
\[
 A=\begin{pmatrix}
9&1&0&0&0&0&0\\
0&9&1&0&0&0&0\\
0&0&9&1&0&0&0\\
0&0&0&6&0&0&1\\
0&0&0&0&8&0&3\\
0&0&0&0&0&9&4\\
1&0&0&0&1&1&8
\end{pmatrix},\quad
 f=(4,4,4,4,4,4,1)^T/5,\quad x=Af=(8,8,8,5,7,8,4)^T.
\]
The determinant is 2261430. The modulus m=det(A)/5=452286 and residue row
\[
r=(251262,424368,3102,451769,452277,452278,72)
\]
satisfy rA=0 and rx=0 modulo m; the gcd of r's entries and m is one. Hence the kernel of r modulo m equals the lattice AZ^7+Zx, because both have index m (x has order five modulo AZ^7). All residues are distinct and nonzero.

An exact positive dual satisfying A^Ty=1 is
\[
 y=(5560,4966,5032,7537,6255,5560,214)^T/50254.
\]
Every nonempty balanced vector b=A\lambda has \(\lambda\in Z^7+Zf\), so its price \(y^Tb=\sum\lambda_i\) is a positive integer. Each column is consequently a primitive price-one configuration. The cover tf and this dual certify L(tX)=5t exactly. The replay independently enumerates every subvector of x and finds only 0,x balanced, giving I(X)=1.

## 2. Exact class prices without LP numerics
For j=1,2,3,4 let \(g_j=((5-j)/5,\ldots,(5-j)/5,j/5)\), with six ordinary coordinates. Write a class-j balanced vector as \(A(g_j+z)\), z integral and C=z_h. Its price is \(6-j+\sum z_i\).

For C<0, the hub inequality gives \(z_1+z_5+z_6\ge8|C|-(3+j)\). The last core row implies z_4≥0. Any negative shift among core coordinates 2 and 3 forces a strictly positive successor of at least equal magnitude; pair them disjointly within coordinates 2 through 4. Thus \(\sum z\ge7|C|-(3+j)\ge4-j\ge0\).

For C≥0, the two leaf shifts and the last core shift are each bounded below by negative floors of their own row counts. The first three core shifts, if negative, must pair with positive successors of at least their magnitude; hence the whole core sum is at least the lower bound for its last shift. This gives the lower price bound
\[
 Q_j(C)=6-j+C-\left\lfloor\frac{8-j+3C}{8}\right\rfloor
 -\left\lfloor\frac{9-j+4C}{9}\right\rfloor
 -\left\lfloor\frac{6-j+C}{6}\right\rfloor.
\]
For C>216, the three floor terms have sum at most 3+(71/72)C, so \(Q_j(C)>6-j\); this cannot give an improvement over z=0. The exact finite check C=0,...,216 gives lower bounds (3,2,2,1). Each is attained by an explicitly nonnegative balanced vector, respectively
\[
 b_1=(8,8,7,0,2,3,10),\quad b_2=(6,6,3,0,0,0,104),
\]
\[
 b_3=(4,4,4,4,0,1,12),\quad b_4=(2,2,1,0,0,3,35).
\]
The replay verifies their exact lattice classes and prices. Hence the minima are precisely \(w=(3,2,2,1)\).

The nonzero direct penalties \(w_j-1=(2,1,1,0)\) fail the triangle inequality, for instance 2+4≡1 costs 1<2. Since four generates Z/5, every class is reachable at zero cost by repeating edge four. All eventual gaps vanish.

## 3. Exact zero-gap thresholds
A zero-gap partition must consist solely of price-one balanced groups. Nonzero classes 1,2,3 have minimum price exceeding one, so only class 4 or class 0 can occur. Class-four price-one groups require C≥4: the preceding negative-C bound excludes C<0, and the explicit lower bound Q_4(C) exceeds one for C=0,1,2,3. Their hub lattice coordinate is therefore at least 4+4/5=24/5.

For class zero, a price-one group has nonnegative hub lattice coordinate. Indeed if C<0, the hub row gives z_1+z_5+z_6≥8|C| and the last core shift is nonnegative. Core suffix pairing as above now gives \(\sum z≥7|C|>1\), contradiction.

Let a be the least nonnegative representative of −t modulo five. The count of class-four groups in any zero-gap partition must be congruent to a modulo five, hence at least a. Summing hub lattice coordinates yields t/5≥24a/5; therefore t≥24a is necessary.

For sufficiency take a copies of the price-one vector b_4. Its exact lattice coordinates are
\[
\lambda_4=(1,1,1,-4,-9,-9,24)^T/5.
\]
Then tf−a\lambda_4 is integral because 4a≡t modulo five. It is nonnegative if t≥24a: the hub coordinate is (t−24a)/5; ordinary coordinates are (4t−a)/5 or larger. Fill this difference with column atoms. The resulting partition has total dual price 5t and consists solely of price-one groups. Thus it has exactly 5t groups, proving zero gap. This proves the full zero-gap locus, including its least threshold in each residue class.

## 4. Exact standalone replay
```python
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
A=[[9,1,0,0,0,0,0],[0,9,1,0,0,0,0],
   [0,0,9,1,0,0,0],[0,0,0,6,0,0,1],
   [0,0,0,0,8,0,3],[0,0,0,0,0,9,4],
   [1,0,0,0,1,1,8]]
r=[251262,424368,3102,451769,452277,452278,72]
m=452286
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(a,v):return [dot(row,v) for row in a]
f=[F(4,5)]*6+[F(1,5)]
x=mv(A,f)
assert x==[8,8,8,5,7,8,4]
det=0
for p in permutations(range(7)):
    sign=(-1)**sum(p[i]>p[j] for i in range(7) for j in range(i+1,7))
    term=sign
    for i in range(7):term*=A[i][p[i]]
    det+=term
assert det==5*m and gcd(*r,m)==1
assert len(set(r))==7 and min(r)>0
assert all(dot(r,col)%m==0 for col in zip(*A))
assert dot(r,x)%m==0
y=[F(a,50254) for a in [5560,4966,5032,7537,6255,5560,214]]
assert min(y)>0 and all(dot(y,col)==1 for col in zip(*A))
assert dot(y,x)==5
# Independent complete primitive check.
hits=[]
for b in product(*(range(int(v)+1) for v in x)):
    if dot(r,b)%m==0:hits.append(b)
assert hits==[(0,)*7,tuple(x)]
assert 1-F(3,8)-F(4,9)-F(1,6)==F(1,72)
def Q(j,C):
    return 6-j+C-(8-j+3*C)//8-(9-j+4*C)//9-(6-j+C)//6
w=[min(Q(j,C) for C in range(217)) for j in range(1,5)]
assert w==[3,2,2,1]
assert all(Q(4,C)>1 for C in range(4))
Z=[[0,0,0,-1,-1,-1,1],[0,0,0,-3,-6,-7,14],
   [0,0,0,0,-1,-1,1],[0,0,0,-1,-2,-2,4]]
B=[[8,8,7,0,2,3,10],[6,6,3,0,0,0,104],
   [4,4,4,4,0,1,12],[2,2,1,0,0,3,35]]
for j,z,b,price in zip(range(1,5),Z,B,w):
    g=[F(5-j,5)]*6+[F(j,5)]
    lam=[a+c for a,c in zip(g,z)]
    assert mv(A,lam)==b and min(b)>=0
    assert dot(r,b)%m==0 and dot(y,b)==price
lam4=[F(q,5) for q in [1,1,1,-4,-9,-9,24]]
assert mv(A,lam4)==B[-1]
for t in range(1,501):
    a=(-t)%5
    z=[t*u-a*v for u,v in zip(f,lam4)]
    assert all(q.denominator==1 for q in z)
    assert (min(z)>=0)==(t>=24*a)
    if min(z)>=0:
        assert sum(z)+a==5*t
        assert [u+a*v for u,v in zip(mv(A,z),B[-1])]==[t*u for u in x]
print("PASS: exact lattice, primitive box, class minima and zero-gap filler")
```

## RIP-13 next question
Can an admissible dense star-core family attain a price-one class of coprime residue for arbitrarily large d, so the eventual zero-gap collapse coexists with an unbounded primitive sharp gap? Evidence gate: explicit unbounded admissible parameter sequence with exact price-one witness and gcd(class,d)=1, or a proved obstruction. Next executable action: use the three-floor condition for price-one classes j near d−1, scan admissible d and offsets, then isolate a number-theoretic pattern or an obstruction.
