# Primitive cyclic path realizations of the noncomplementary two-slack profile

**Group 13 mathematical research grid — constructive theorem.** For D=d+2=s odd D≥5, the new carry-profile family `{4,D−2,1^(D−2)}` is genuinely realizable by two explicitly defined two-sparse unit path families under a coprimality condition. Each construction has s distinct nonzero cyclic residues, primitive balanced residual and full configuration LP optimum d=D−2. No strict improvement over the earlier minimum-denominator optimum was found in the checked range. This proves realizability, not full classification of matrices or global modulus optimality. No live or archived data.

## 1. Two explicit families

Write Q=2D−1 and use a common long upper-bidiagonal unit path of length D−4, with h all ordinary ones and diagonals (Q repeated D−5,D). The short path has length four. Define:

**G1:** `h=(1,D−2,4,1)`, diagonals `(D+2,D+2,k,D)`, where k=(3D−1)/4 if D≡3 mod4, and k=(5D−1)/4 if D≡1 mod4.

**G2:** `h=(1,4,D−2,1)`, diagonals `(2D−4,(D+1)/2,(3D+1)/2,D)`.

Both paths use one on the upper offdiagonal. Put f_i=1−h_i/D, and x=A f. Then f∈(0,1)^D, its exact denominator is D, and Σf=D−2 integer. The long-block determinant is D U with U=Q^(D−5); the short-block determinant D V has V=(D+2)^2 k in G1, and V=(2D−4)(D+1)(3D+1)/4 in G2. Assume gcd(U,V)=1. Set modulus m=D U V.

Every x_i is positive integral and <its row diagonal. On each path the row congruence is `B_i h_i+h_(i+1)≡0 mod D` (leaf omits successor), and x_i=B_i+1−(B_i h_i+h_(i+1))/D for nonleaf. For G1 the special D−2 row has x=3 because `(D+2)(D−2)+4=D²`; the 4 row is integral because `4k+1≡0 mod D`, k≥(3D−1)/4 meets the strict witness inequality, and other rows obvious. For G2 the h4 row x=(D−3)/2 and h(D−2) row x=4 by direct substitution; ordinary/terminal rows strict since D≥5.

## 2. Exact cyclic quotient and labels

For a unit path with diagonals B_i define local signed suffix labels R by last label 1 and previous label minus the next diagonal times next label. All columns except first have signed sum zero; the first has signed sum path determinant times (−1)^(length−1). Long path length D−4 is odd, short length four even, both first deficit fractions are (D−1)/D. Thus R_L·x_L=(D−1)U and R_S·x_S=−(D−1)V. Full labels `(V R_L,U R_S)` modulo m annihilate all columns and x. Terminal labels V,U and gcd(U,V)=1 give surjectivity. Raw index Dm and x order D imply the augmented lattice A Z^D+Zx has index m, equal to the full residue kernel.

Within each block suffix magnitudes strictly decrease. For D≥7 the maximum long local magnitude DU/Q<U, and maximum short DV/(first diagonal)<V (first short diagonal>D). Both scaled maxima less than UV=m/D ensure no modular collision; cross-block signed equality would force U to divide nonzero R_L of magnitude <U. For D5 the long block has a single label V and U=1; every scaled short magnitude <V, so still no collision or zero (all magnitudes≤V<m/2). Thus all support residues are distinct and nonzero.

## 3. Primitive residual by exact fractional classes

A balanced integer subvector y of x has unique λ=A^(-1)y∈Z^D+Zf, so all coordinates are integer multiples of 1/D with shared class j mod D. Terminal rows force λ∈[0,f_terminal]⊂[0,1); long path backwards along diagonals>D then forces all its coordinates their class fractions. On the short path write λ_b for h=D−2, λ_4 for h4, and λ_O for last ordinary.

### G1

At the h4 row, k>D/2 and nonnegative successor λ_O<1 give λ_4>−2/D. Strict target bound gives λ_4<1. Thus λ_4 is either its nonnegative class fraction or −1/D. At preceding b row diagonal D+2, λ_4<1 and λ_4≥−1/D give λ_b≥0 by grid and λ_b<1 by upper row bound x_b=3. If λ_4=−1/D, then 4j≡1 mod D, hence λ_b=(D+1)/(2D) (since λ_b={2j/D}); its row y_b=(D+2)λ_b−1/D=(D+3)/2>3, impossible. So λ_4≥0.

If λ_b=0 then j=0 and λ_4=0. In any other class, λ_b={2j/D}, λ_4={−4j/D}={−2λ_b}. Since D odd λ_b≠1/2; if λ_b>1/2 its row exceeds 3. Otherwise λ_4=1−2λ_b, giving y_b=Dλ_b+1≤3, hence λ_b is either 1/D or 2/D. In class λ_b=1/D, λ_4=f_4+2/D; its row exceeds x_4 because `2k/D−f_O≥(D+1)/(2D)>0`. Thus only λ_b=2/D survives, forcing j=1. All short coordinates then equal f; first ordinary row with diagonal>D fixes its fraction. Class0 similarly fixes all coordinates zero. Hence only y=0,x are possible.

### G2

Here the b row immediately precedes the terminal ordinary, with diagonal (3D+1)/2>D and x_b=4. Nonnegative λ_O<1 forces λ_b≥0 by grid; its upper bound gives λ_b≤8/(3D+1)<3/D. Thus λ_b∈{0,1/D,2/D}. The preceding h4 row has diagonal (D+1)/2≥3, so λ_4≥−λ_b/((D+1)/2)>−1/D, and its strict upper row bound gives λ_4<1. It is therefore the nonnegative class fraction. For λ_b=1/D, λ_4=1−2/D and y_4=(D−1)/2>x_4=(D−3)/2. This excludes the only other nonzero class. λ_b=2/D forces class1, λ_b=0 class0; all remaining positions from terminal and first ordinary bounds are their fractions. Again y=0,x only, so primitive.

## 4. Full positive LP dual

On each path solve Aᵀz=1 via positive recurrence z_first=1/B_first, z_next=(1−z_previous)/B_next. Every diagonal≥2, hence 0<z<1. For any nonempty nonnegative balanced vector w=Aλ in the exact residue kernel, its price z·w=Σλ_i is positive integral because λ∈Z^D+Zf and Σf=d integer. Therefore every balanced atom costs at least one; the relation columns each have price one and are primitive. Primal f covers x with objective d, matching dual z·x=d. This proves I(x)=1 and L(x)=d, sharp gap d−1=s−3, for both families.

## 5. Exact independent checks and modulus comparison

The verifier enumerates all gcd-eligible families for odd D5,…,101: 60 concrete cyclic constructions (33 G1,27 G2). It checks strict integral residual, distinct labels and exact column annihilation, dual price, and independently enumerates feasible numerator coordinates backwards by integer row intervals for every fractional class (3,084 class checks, 10,735 box transitions). Only classes 0,1 survive in every construction. Four direct residue-box meet-in-middle replays at D5,7 find exactly two balanced vectors. Comparison to the previous exact minimum-denominator reference finds no strict improvements in this range. These particular path templates prove realizability of the new noncomplementary profile, not that it can beat the reference.

## Appendix: exact verifier and receipt

### verify.py

```python
import math,json,itertools
from fractions import Fraction as F
from collections import Counter

def build(D,kind):
 Q=2*D-1; hL=[1]*(D-4); diL=[Q]*(D-5)+[D]
 if kind==1:
  k=(3*D-1)//4 if D%4==3 else (5*D-1)//4
  hS=[1,D-2,4,1];diS=[D+2,D+2,k,D]
 else:
  hS=[1,4,D-2,1];diS=[2*D-4,(D+1)//2,(3*D+1)//2,D]
 U=math.prod(diL)//D;V=math.prod(diS)//D
 if math.gcd(U,V)>1:return None
 def labs(z):
  r=[1]
  for a in z[:0:-1]:r.append(-a*r[-1])
  return r[::-1]
 h=hL+hS;di=diL+diS;n=D-4;m=D*U*V;ends={n-1,D-1};r=[V*a for a in labs(diL)]+[U*a for a in labs(diS)]
 x=[]
 for i in range(D):
  y=di[i]*(D-h[i])+(D-h[i+1] if i not in ends else 0);assert y%D==0;x.append(y//D);assert 0<x[-1]<di[i]
 assert math.gcd(m,*r)==1 and len({z%m for z in r})==D and all(z%m for z in r) and sum(a*b for a,b in zip(r,x))==0
 for i in range(D):assert (di[i]*r[i]+(r[i-1] if i not in (0,n) else 0))%m==0
 z=[]
 for i in range(D):z.append((1-(z[-1] if i not in (0,n) else 0))/F(di[i]));assert z[-1]>0
 assert sum(a*b for a,b in zip(z,x))==D-2
 # independent backwards exact box DP per class; integer numerators λ_i*D
 possible=[];tests=0
 for j in range(D):
  states=[None]
  for i in range(D-1,-1,-1):
   if i in ends:states=[None] if i==D-1 else [None for _ in states]
   nxt=[]
   for t in states:
    b=0 if t is None else t
    # choose numerator z congruent to -j*h mod D, bounded by row constraint
    lo=(-b+di[i]-1)//di[i];hi=(D*x[i]-b)//di[i];first=lo+((-j*h[i]-lo)%D)
    for v in range(first,hi+1,D):nxt.append(v);tests+=1
   states=nxt
  if states:possible.append(j)
 assert possible==[0,1],(D,kind,possible)
 return m,r,x,tests
S=Counter();examples=[];wins=[]
for D in range(5,102,2):
 d=D-2;R=min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 for kind in (1,2):
  z=build(D,kind)
  if z is None:continue
  m,r,x,tests=z;S['families']+=1;S[f'kind{kind}']+=1;S['classes']+=D;S['box_transitions']+=tests
  if D<=13:examples.append([D,kind,m,m/R])
  if m<R:wins.append([D,kind,m,R])
  if D==5 or D==7:
   n=len(x)//2;L=Counter(sum(a*b for a,b in zip(v,r[:n]))%m for v in itertools.product(*(range(t+1) for t in x[:n])));count=sum(L[-sum(a*b for a,b in zip(v,r[n:]))%m] for v in itertools.product(*(range(t+1) for t in x[n:])));assert count==2;S['direct_boxes']+=1
print(json.dumps({'stats':dict(S),'examples':examples,'wins':wins},indent=2))
```

### results.json

```json
{
  "stats": {
    "families": 60,
    "kind1": 33,
    "classes": 3084,
    "box_transitions": 10735,
    "direct_boxes": 4,
    "kind2": 27
  },
  "examples": [
    [
      5,
      1,
      1470,
      6.125
    ],
    [
      5,
      2,
      720,
      3.0
    ],
    [
      7,
      1,
      479115,
      4.023809523809524
    ],
    [
      7,
      2,
      520520,
      4.371546149323927
    ],
    [
      9,
      1,
      1000498059,
      6.95044009813582
    ],
    [
      9,
      2,
      736655220,
      5.117529148139071
    ],
    [
      11,
      1,
      1275513751512,
      4.105944455301195
    ]
  ],
  "wins": []
}
```

## Next falsifiable question

Can any of the isolated two-slack carry profiles D11,13,19 or complementary-extra profiles yield a genuinely smaller sparse primitive cyclic modulus? Evidence required: exact relation lattice, distinct labels, primitive all-class box proof and positive full dual, followed by exact reference comparison. Next action: enumerate the weighted forest/cycle comparison costs for the three isolated profiles without assuming complementary row lower bounds, then use direct lattice-box verification on any numerical undershoot.
