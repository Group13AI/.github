# Angle-free mass restrictions for five planar frame vectors after two erasures

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no novelty claim. Necessary conditions only, not an optimal frame theorem.

Let five planar unit directions u_i have nonnegative weights w_i of sum A>0. Suppose that for every triple J of indices the frame operator Σ_{i∈J} w_i u_i u_iᵀ has smallest eigenvalue at least A/7. Normalize A=1 and put b=1/7.

**Theorem.** Every selected pair has combined weight s≥(3√3−2)/14. Moreover if the lighter selected weight a≤9/100, then s>241/1000.

## Pair determinant bound

A pair of total weight s has frame eigenvalues (s+r)/2 and (s−r)/2, where r=|w_i exp(2iθ_i)+w_j exp(2iθ_j)|≤s, and θ denotes the projective angle. If s≥2b both conclusions are immediate. Otherwise set d=2b−s>0, α=(r−d)/2, β=(r+d)/2 and R=1−s.

The pair frame minus bI is diag(α,−β) in its eigenbasis. Every completion with one of the other three vectors must yield a positive semidefinite matrix. If α<0, a rank-one update cannot remove two negative directions. If α=0, the determinant after adding a vector of weight m with major-axis energy u is −βu; hence all three completion vectors have u=0, inconsistent with the hypothesis on their own triple. Thus α>0 and r>0. Set k=α/r∈(0,1/2).

The determinant after a completion is α(m−β)−ru, so u≤k(m−β). In particular m≥β. By the hypothesis on the other three vectors as a triple, their summed major-axis energy U≥b. Summing the caps yields b≤k(R−3β). Multiplication by 4r and rearrangement gives
```
-3r²+(10/7−2s)r−(2/7−s)(8/7+s)≥0.
```
The discriminant must be nonnegative; it is 16s²+32s/7−92/49. Its nonnegative root is (3√3−2)/14>0.228, proving the first condition.

## A common-middle cone inequality

Suppose a<b and set e=b−a>0. In projective angle coordinates centered on the minor axis of the selected pair, a completion vector of weight m lies within half-angle θ(m)=arcsin √[k(1−β/m)]<π/4, by its major-axis energy cap. The function θ is concave for m≥β: the map √(1−β/m) is concave and increasing, and direct differentiation gives θ'(m)=√k β/[2m√((m−β)((1−k)m+kβ))], decreasing on m>β. Continuity handles endpoints.

For two completion vectors of total weight S, their smallest frame eigenvalue must be at least e. Indeed adding the selected vector of weight a can increase the Rayleigh quotient in any direction by at most a. If their projective angular separation g∈[0,π/2], their smallest eigenvalue is at most S sin²(g/2): the modulus of their doubled-angle resultant is at least S cos g (the minimum for fixed S occurs for equal weights). Thus g≥f(S)=2 arcsin √(e/S), with S≥2e. The function f is convex on this interval, since f'(S)=−√e/[S√(S−e)] is increasing.

Order the three completion directions along the common minor-axis cone. Since its total width is less than π/2, ordinary angular differences in it equal projective distances. Denote the middle vector's weight by m, the outer weights by l,n. The two adjacent gaps have sum at least f(l+m)+f(m+n)≥2 f((R+m)/2). The available span is at most θ(l)+θ(n)≤2 θ((R−m)/2). Therefore f((R+m)/2)≤θ((R−m)/2). Both sides are within [0,π/2], so monotonicity of sin² gives
```
k(1−2β/(R−m)) ≥ 8e/(R+m) (1−2e/(R+m)).
```
Write V=R−m and Q=R+m=2R−V. We have V≥2β and Q≥4e from the individual pair mass bounds. Multiply by Q²/(Q−2e) to obtain
8e≤k(1−2β/V)Q²/(Q−2e).
Since Q≥4e, Q²/(Q−2e)≤Q+4e. With C=2R+4e, the resulting right side is k(1−2β/V)(C−V). By AM–GM, V+2βC/V≥2√(2βC), yielding
```
8e ≤ k(√(2R+4e)−√(2β))².
```

## Rational exclusion s≤241/1000

Assume a≤9/100, so e≥37/700=e₀. As r≤s, k≤1−b/s and β≥2b−s. The preceding inequality implies
8≤(1−b/s)(√(4+2R/e)−√(2(2b−s)/e))².
This upper bound is largest, for fixed s, at e=e₀. To verify monotonicity, let x=1/e, C₀=2R and D₀=2(2b−s). The difference √(4+C₀x)−√(D₀x) is positive and increases in x provided C₀(C₀−D₀)>4D₀e. Here s<2/7 implies C₀>10/7 and s>0.228 implies 0<D₀<2/7; also e≤b. These bounds give the strict inequality. Hence it suffices to compare
```
8e₀ ≤ (1−b/s)(√(2(1−s)+4e₀)−√(2(2b−s)))².
```
The right side increases for s∈((3√3−2)/14,241/1000]: the prefactor increases, and the positive radical difference increases because both radicands have derivative −2 and the smaller square root has the larger derivative magnitude. At s=241/1000, exact rational comparisons give
- 1−b/s < 408/1000;
- 2(1−s)+4e₀ < (1316/1000)²;
- 2(2b−s) > (299/1000)².

Consequently the right side is strictly below (408/1000)(1017/1000)²=421989912/10⁹<74/175=8e₀, a contradiction. This proves s>241/1000.

Restoring A by homogeneity proves the stated mass restrictions. These conditions rule out entire ranges of weights independently of the angles but do not determine the maximum surviving triple eigenvalue.

## Exact endpoint checks (JavaScript)

```javascript
const s=241n, N=1000n, en=37n, ed=700n;
if (!(1000n*(7n*s-N) < 408n*7n*s)) throw Error("prefactor");
if (!((2n*(N-s)*ed+4n*en*N)*N < 1316n**2n*ed)) throw Error("first radical");
if (!(2n*(2n*N-7n*s)*N > 299n**2n*7n)) throw Error("second radical");
if (!(408n*1017n**2n*175n < 74n*1000n**3n)) throw Error("final bound");
console.log("All rational endpoint comparisons passed.");
```

## Additional exact mass bands

The same monotonic argument yields two further rational cutoffs. For selected lighter weight a≤86/1000, use endpoint s=246/1000; then e₀=1/7−86/1000, k<420/1000, first radical <1318/1000, second radical >281/1000. The resulting upper bound is below 8e₀. Thus s>246/1000. For a≤95/1000, use s=233/1000 with e₀=1/7−95/1000, k<387/1000, first radical <1314/1000, second >324/1000; again the upper bound is below 8e₀. Thus s>233/1000. In particular, for the two smallest normalized weights a₁≤a₂, the cutoff pairs (a₁ upper bound, a₂ strict lower bound) are (0.086,0.160), (0.090,0.151), (0.095,0.138). None is a sufficiency claim.

Exact checks for the two added bands:
```javascript
for(const [a,s,k,hi,lo] of [[86n,246n,420n,1318n,281n],[95n,233n,387n,1314n,324n]]){
 const N=1000n,eNum=N-7n*a,eDen=7n*N;
 if(!(N*(7n*s-N)<k*7n*s))throw Error("prefactor");
 if(!((2n*(N-s)*eDen+4n*eNum*N)*N<hi*hi*eDen))throw Error("first radical");
 if(!(2n*(2n*N-7n*s)*N>lo*lo*7n))throw Error("second radical");
 if(!(k*(hi-lo)**2n*eDen<8n*eNum*N**3n))throw Error("final bound");
}
console.log("Both additional bands pass.");
```

## Largest-weight cap from four-vector leverage

A further necessary condition couples the smallest and largest normalized weights a and L. Delete a largest-weight vector, leaving four vectors of frame matrix H and total weight B=1−L. The original hypothesis implies H−w_i u_i u_iᵀ≥bI for each remaining index i. Let M=H−bI. This is positive definite: if z≠0 were in its kernel, each inequality would give w_i(u_iᵀz)²=0, so zᵀHz=0, contradicting Hz=bz. The rank-one inequalities imply the four leverage quantities ℓ_i=w_i u_iᵀM⁻¹u_i≤1 (conjugate by M⁻¹/²). Write the eigenvalues of M as β±d with β=B/2−b and 0≤d<β. Their sum is
```
Σ ℓ_i = tr(M⁻¹H) = 2+2bβ/(β²−d²) ≤4.
```
This entails β≥b since β²−d²≤β². If the lightest vector is among these four (choose a distinct largest index, including the all-equal case), its leverage is at most a/(β−d). The other three contribute at most 3. Therefore
```
2bβ ≤ β²−d²+a(β+d) ≤ (β+a/2)²,
```
where the second inequality completes the square in d. For a<b, the roots of the resulting quadratic in β are b−a/2±√(b(b−a)). The smaller root is strictly less than b. As β≥b, we require β≥b−a/2+√(b(b−a)). Restoring L gives
```
L ≤ 1−4b+a−2√(b(b−a)),  a<b.
```
The right side increases with a. At a≤9/100 this gives L<345/1000 (the upper bound at 9/100 is about 0.3447782). For exact comparison, 3/7+9/100−345/1000=1215/7000 is positive and its square is less than 4×37/4900. Thus the heaviest vector has mass strictly below 0.345A whenever the lightest has mass at most 0.09A. This is separate from the pair-mass restriction and also uses no reflection symmetry.

## A joint light-pair and heaviest-weight bound

With the same positive definite four-vector matrix M and β,d as above, select any ℓ surviving vectors of total weight M₀. Their summed leverages are at most M₀/(β−d); the other 4−ℓ each contribute at most one. Combining this with the exact total leverage expression gives
```
2bβ ≤ (2−ℓ)(β²−d²)+M₀(β+d).
```
For ℓ=2, writing S=M₀, this yields S≥2bβ/(β+d). The all-four leverage cap also gives β²−d²≥bβ, so
```
S ≥ 2b/(1+√(1−b/β)).
```
Delete a heaviest slice and choose the two lightest of the remaining four. In the benchmark b=1/7, if L≥0.42, then β≤103/700, and the lower bound is at least (2/7)/(1+√(3/103))>0.244. The strict comparison follows by squaring the positive inequality √(3/103)<(2/7)/(244/1000)−1; equivalently 3×427²<103×73². Thus L≥0.42 together with a sum of the two lightest weights≤0.244 is impossible. This is a joint necessary restriction rather than a global characterization.
