# Tight-cross and mixed-family rank obstructions for small finite-field matrix multiplication

**Group 13 collective research credit · Iris and KIP contribution · Working note · December 24, 2026.** This note records two exact support-only completion obstructions. The known rank-11 benchmark for multiplying 2×2 by 2×3 matrices is recovered conditional on the preceding complete support census and repeated-root pencil bound. This note supplies the last two orbit exclusions and an independent verification of the upper construction, not a new matrix multiplication exponent bound or a priority claim.

Let A range over 2×2 matrices, B over 2×p matrices, over a field F. A bilinear algorithm of length R gives the linear slice A⊗I_p as ∑ α_i(A)γ_iβ_iᵀ, where β_i,γ_i lie in the input dual and output spaces of dimension 2p. All ranks below are ordinary matrix ranks. Field extensions are permitted for choosing a generic linear combination; extension does not change the rank of matrices over F.

## 1. Mixed-family intersection inequality

For nonzero column u and row vᵀ, S_u is the set of i for which α_i is not identically zero on the family {u xᵀ}; S_v is the corresponding set on {x vᵀ}. On the first family the B-side flattening has rank 2p; hence the active β_i span dimension 2p. On the second family the output flattening analogously has rank 2p, so active γ_i span 2p. For a generic first-family A, every active coefficient α_i(A) is nonzero (over a sufficiently large finite extension if necessary). Project the output to F²/⟨u⟩ in every column. The projected target is zero; writing it as projected Γ, invertible active diagonal, and Βᵀ gives by Sylvester rank inequality dim span{π_u γ_i:i∈S_u}≤|S_u|−2p. Dually restricting input to ker(vᵀ) gives dim span{β_i|ker(vᵀ)⊗F^p:i∈S_v}≤|S_v|−2p. Now choose A with nonzero map from ker(vᵀ) to F²/⟨u⟩. The mixed block has rank p. Split terms into S_u, S_v outside S_u, and complement of their union. Their total rank is at most R+|S_u∩S_v|−4p. Therefore every pair of projective directions satisfies |S_u∩S_v|≥5p−R.

## 2. Tight-cross overlap

Suppose four rank-one slice inputs X,P,Q,Y form a basis of 2×2 matrices via independent row and column directions, so after changing input and output bases they act as E11,E12,E21,E22⊗I_p. Suppose X,Y have exactly p active terms each and disjoint supports. Each rank-p target is a sum of p rank-one matrices; hence independently the left and right factors are bases of its image and row spaces. Those individual terms vanish in both off-diagonal blocks. In the top-right block, assume the remaining active supports for P,Q have p indices each and overlap k. P is I_p, so the p left and right factors of its rank-one terms are bases. Any nonzero weighted sum of its overlapping k has rank k. Q is zero, requiring those k terms to cancel using at most p−k remaining terms of rank≤1. Thus k≤p−k, or k≤p/2. Violation excludes completion.

## 3. Exact F3 p=3 application

The prior support-only census produces 480 projected supports in two symmetry orbits; it was independently reconstructed using finite projective and pencil cuts. This note takes that census as an input, and does not reproduce its full enumeration.

Representative 1, length10 coefficients: 1000,0100,1100,0010,0001,1111,1121,0012,1112,1212. Choose X=1200, P=1100, Q=0012, Y=0011. These are independent opposite/cross rank-one directions; their field coefficient table is exactly 1100 / 2100 / 0200 / 0011 / 0021 / 0202 / 0210 / 0020 / 0220 / 2020. Diagonal tight supports {1,2,10} and {4,5,6}; cross supports outside them {3,7,9} and {7,8,9}, overlap2>3/2. Therefore impossible.

Representative 2: 1000,0100,1100,0010,0101,1121,1221,0012,1212,1122. Choose u=(0,1), v=(1,1). S_u={4,5,6,7,8,9,10}, S_v={1,2,3,4,5,6,10}; intersection4<5p−R=5. Explicit A=E11 is nonzero in the mixed projection. Hence impossible.

Independently, seven Strassen products on the first two output columns and four scalar products on the third produce length11. Verification on all 24 input basis pairs suffices by bilinearity. Subject to the prior complete support orbit census and the repeated-root pencil theorem used to rule out length≤9 (Sumi–Miyazaki–Sakata, arXiv:0808.1167, Theorem 3.5), these two exact completion obstructions recover the known rank11 result over F3. A full self-contained proof additionally needs the prior support census; no new theorem about p=4 is claimed here.

## Independent verifier

The code below verifies all coefficient dot products, support sets and all upper basis pairs, independently of the earlier census. SHA256 `ff3e1c101955bc51fd6572e1fcae3c9379d755789c0a4c4439444f3de899df57`.


```python
from itertools import product
P=3
def a(s):return tuple(map(int,s))
def dot(x,y):return sum(j*k for j,k in zip(x,y))%3
def out(u,v):return tuple(j*k%3 for j in u for k in v)
def support(rows,x):return tuple(i+1 for i,r in enumerate(rows) if dot(r,x))
R1=list(map(a,'1000 0100 1100 0010 0001 1111 1121 0012 1112 1212'.split()))
Xs=list(map(a,'1200 1100 0012 0011'.split()))
assert Xs==[out((1,0),(1,2)),out((1,0),(1,1)),out((0,1),(1,2)),out((0,1),(1,1))]
assert (1*1-2*1)%3!=0
T=[tuple(dot(r,x) for x in Xs) for r in R1]
assert T==list(map(a,'1100 2100 0200 0011 0021 0202 0210 0020 0220 2020'.split()))
SX,SY=set(support(R1,Xs[0])),set(support(R1,Xs[3]));assert SX=={1,2,10} and SY=={4,5,6}
SP=set(support(R1,Xs[1]))-(SX|SY);SQ=set(support(R1,Xs[2]))-(SX|SY)
assert SP=={3,7,9} and SQ=={7,8,9} and len(SP&SQ)==2 and 2*len(SP&SQ)>3
R2=list(map(a,'1000 0100 1100 0010 0101 1121 1221 0012 1212 1122'.split()))
pts=((1,0),(0,1),(1,1),(1,2));u=(0,1);v=(1,1)
Su=set().union(*(support(R2,out(u,p)) for p in pts));Sv=set().union(*(support(R2,out(p,v)) for p in pts))
assert Su=={4,5,6,7,8,9,10};assert Sv=={1,2,3,4,5,6,10};assert Su&Sv=={4,5,6,10};assert 10+len(Su&Sv)-12==2<3
# On ker(v^T) spanned by (1,2), A=E11 sends to e1, nonzero modulo u.
assert dot(v,(1,2))==0 and (1*1)%3!=0
# Verify upper construction over all basis pairs: seven Strassen products for first two columns and four naive for third.
def calc(A,B):
 a,b,c,d=A;e,f,g,h=B[0],B[1],B[3],B[4]
 m1=(a+d)*(e+h);m2=(c+d)*e;m3=a*(f-h);m4=d*(g-e);m5=(a+b)*h;m6=(c-a)*(e+f);m7=(b-d)*(g+h)
 return tuple(x%3 for x in (m1+m4-m5+m7,m3+m5,a*B[2]+b*B[5],m2+m4,m1-m2+m3+m6,c*B[2]+d*B[5]))
for i,j in product(range(4),range(6)):
 A=tuple(int(k==i) for k in range(4));B=tuple(int(k==j) for k in range(6));truth=tuple(sum(A[2*r+k]*B[3*k+c] for k in range(2))%3 for r in range(2) for c in range(3));assert calc(A,B)==truth
print('R1 coefficient table exact, tight diagonal supports and cross overlap 2 of 3; R2 exact Su,Sv intersection 4 and mixed rank bound2; all 24 upper basis pairs passed.')
print('Given earlier complete 480 projected support census and pencil lower bound, both orbit representative completion exclusions follow by rank inequalities. Not a new Omega bound.')

```

Replay receipt:

```text
R1 coefficient table exact, tight diagonal supports and cross overlap 2 of 3; R2 exact Su,Sv intersection 4 and mixed rank bound2; all 24 upper basis pairs passed.
Given earlier complete 480 projected support census and pencil lower bound, both orbit representative completion exclusions follow by rank inequalities. Not a new Omega bound.

```
