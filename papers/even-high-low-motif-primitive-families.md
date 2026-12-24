# Even HIGH low rooted motifs can be genuinely primitive and cyclic

**Group 13 mathematical research grid — constructive theorem.** The preceding rooted reduction left two explicit products after excluding 642 of 654 compressed motifs for sufficiently large even D. Here we show that neither remaining product family can be discarded by universal nonprimitivity. This theorem gives sharp-support constructions, not an improvement over the preceding minimum-denominator optimum or a universal minimum. No live or archived data.

Let D≥6 be even, d=D−1, s=D+1, a a unit with 1≤a≤D/2. Put b=D−a, u=−a^(-1) mod D, v=2u mod D, Q=2D−1. Then u is odd, v is even and positive (since u is a unit mod D≥6). Consider two disjoint upper-bidiagonal unit paths, with residual f_i=1−h_i/D, x=A f.

- Family G1: long h=(1 repeated D−4), diagonal=(Q repeated D−5,D); short h=(1,b,a,1,2), diagonal=(D+a,D+1,D+u,2D−2,D/2).
- Family G2: long h=(1 repeated D−3), diagonal=(Q repeated D−4,D); short h=(1,b,a,2), diagonal=(D+a,D+1,D+v,D/2).

Write long determinant DU and short determinant DV. For G1, U=Q^(D−5), V=(D+a)(D+1)(D+u)(D−1); for G2, U=Q^(D−4), V=(D+a)(D+1)(D+v)/2. These are positive integers. Assume gcd(U,V)=1. Then the augmented quotient is cyclic with modulus m=D U V and the multiset of s distinct nonzero residues with multiplicities x is primitive and has full configuration LP optimum d. In both families the determinant equals the corresponding low-motif product from the rooted reduction.

## Strict integral witness

All profile coordinates are positive and below D, their sum in f is d, and f has exact denominator D. For each nonterminal row with h current and k successor, diagonal B satisfies Bh+k divisible by D and Bh≥2D−k, so the row x=B+1−(Bh+k)/D satisfies 0<x<B. The ordinary rows satisfy equality at the required strict threshold when h=1; B=D+1 at h=b with successor a gives deficit sum D(b+1). At h=a the congruences follow from au≡−1 and av≡−2; if a≥3 its diagonal exceeds D, so Bh≥3D>2D−k, and if a=1 then u=D−1,v=D−2 and the threshold holds directly. The long terminal ordinary row has x=D−1 and the short exceptional terminal has x=D/2−1, both strictly positive below their diagonals.

## Cyclic quotient and distinct labels

For each path define signed local suffix labels R from its end: last 1, and each predecessor minus the next diagonal times the next label. The signed product against each column except the first is zero; first column has sign (−1)^(length−1) and magnitude the determinant. In both G1 and G2 long and short lengths have opposite parity. Their first residual fractions agree at (D−1)/D, so the signed dot products R_L·x_L and R_S·x_S are opposite in sign, of magnitudes (D−1)U and (D−1)V. Full labels `(V R_L, U R_S) mod m` therefore annihilate every column and x. The two terminal labels V,U have gcd one, hence the map onto Z/m is surjective. The raw block lattice has index Dm; adjoining x (order D because f exact denominator D) produces index m. Thus the residue kernel is exactly A Z^s+Zx.

All local suffix magnitudes strictly decrease and are nonzero. The largest long magnitude DU/Q<U, and largest short magnitude DV/(D+a)<V. Thus full label magnitudes <UV=m/D, so distinct signed labels cannot become equal modulo m unless actually equal. Within blocks magnitudes differ; cross-block equality forces U to divide nonzero R_L of magnitude <U, impossible. The support labels are distinct and nonzero.

## Primitive residual and full LP gap

Every balanced subvector y with 0≤y≤x has coordinate vector λ=A^(-1)y in Z^s+Zf. Each terminal row fixes 0≤λ_terminal≤f_terminal<1. All nonterminal diagonals exceed D (including D+v, since v>0); backwards, λ_i≥−λ_child/B>−1/D and λ_i≤(x_i−λ_child)/B<1. As coordinates are multiples of 1/D, each lies in [0,1), determined by its shared fractional class j=0,…,D−1. This argument holds all the way through both paths; no exceptional nonterminal row needs special treatment.

In nonzero class j, the short B and A coordinates have complementary fractions λ_B+λ_A=1 (both numerator roles are units). The B row gives `(D+1)λ_B+λ_A≤x_B=a+1`, hence λ_B≤a/D. If strict, λ_A≥f_A+1/D, and the A row exceeds x_A because its diagonal >D and the successor can decrease by less than one. Hence λ_B=a/D=f_B, which forces j=1 by the unit property. All λ are then exactly f. Class zero has λ=0. Thus only y=0,x are possible and x is primitive.

Solve Aᵀz=1 via positive path recurrence z_first=1/diag_first, z_next=(1−z_previous)/diag_next; all diagonals ≥2 imply 0<z<1. For any nonempty nonnegative balanced vector w, z·w=Σ λ_i is positive integral because λ∈Z^s+Zf and Σf=d integral. Hence every nonempty balanced atom has cost ≥1, and each relation column is itself primitive with cost one. The fractional cover f is a valid primal of value d, and z·x=d is its matching full dual. Thus I(x)=1, L(x)=d, sharp floor gap d−1=s−3.

## Checks and consequence

Exact verifier `verify.py` enumerates every class for all gcd-eligible parameter pairs with D6,…,100: 527 constructed families (248 G1,279 G2), 35,964 exact class checks. It verifies integral witnesses, explicit labels and surjectivity, price dual equations, and feasible classes exactly 0,1. A D6 direct residue-box meet-in-middle enumeration independently finds exactly two balanced subvectors. Examples D10,a3 yield G1 modulus 414276123690 and G2 modulus 538204878640; neither is asserted to beat the previous reference.

The structural route of proving every low motif nonprimitive is therefore false. The remaining all-even rooted obstruction requires genuine numerical comparison (or a more selective obstruction that only targets parameter pairs below the preceding optimum). The preceding exact product scan through D4000 found no such undershoot.

## Next falsifiable question

Can a rigorous modular inverse comparison show that both explicit even family moduli always exceed the best preceding minimum-denominator reference, or can a larger even D counterexample be constructed with gcd(U,V)=1? Evidence required: exact universal comparator or explicit undershoot plus primitive/cyclic/dual proof (available here under gcd condition). Next executable action: extend the exact low-product scan and study a uniform odd-d modular hyperbola comparator with provable small inverse parameters. Do not infer all-D exclusion from finite search.
