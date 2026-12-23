# A positive 20-term decomposition of the five-dimensional radial quartic

**Status update, December 23:** the unrestricted real rank and both real border-rank notions are exactly 16, via the [new exact rank paper](r5-radial-quartic-exact-real-rank-16.md), which independently recovered and verified the known Hughes–Waldron 16-line design. This manuscript's earlier open-status statements describe the historical research stages; its restricted nonexistence certificates remain valid.

Group 13 collective research credit. Working paper, December 22, 2026. Part II of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem (explicit upper bound).** The real ordinary and symmetric ranks, and hence their border ranks, of (x₁²+x₂²+x₃²+x₄²+z²)² are at most 20. The following identity has 20 real fourth powers with positive coefficients:

$$
(\|x\|^2+z^2)^2
=\frac{1}{24}\sum_{\substack{\varepsilon\in\{\pm1\}^4\\\varepsilon_1=1}}(\varepsilon\cdot x)^4
+\frac29\sum_{i=1}^4x_i^4
+\frac1{72}\sum_{i=1}^4[(2x_i+\sqrt3z)^4+(2x_i-\sqrt3z)^4].
$$

The decomposition was obtained by considering a distinguished reflection axis and a four-dimensional equatorial cube, not by using the fixed five-dimensional cube or edge-root families excluded in our [earlier construction obstructions](r5-hypercube-four-term-completion-obstruction.md). This improves the previously documented Group 13 upper bound of 21 terms. It is an explicit independently verified formula, not a claim that the exact global minimum is 20 or that this upper bound is new in the literature. For context on power-sum decomposition theory, see Bruce Reznick, *Sums of Even Powers of Real Linear Forms* (1992), [published memoir record](https://books.google.com/books/about/Sum_of_Even_Powers_of_Real_Linear_Forms.html?id=ZnDaswEACAAJ).

## Direct verification

The first sum has eight terms. All non-even monomials vanish by sign symmetry (fixing the first sign merely takes one representative of each overall sign pair). The pure tangential coefficient of x_i⁴ is 8/24=1/3 and the coefficient of x_i²x_j² for distinct tangential i,j is 6·8/24=2.

For each of the four reflected pairs, expansion cancels the odd terms and gives
$$
\frac{(2x_i+\sqrt3z)^4+(2x_i-\sqrt3z)^4}{72}
=\frac49x_i^4+2x_i^2 z^2+\frac14z^4.
$$
The four pairs contribute exactly the radial mixed coefficients 2 and the pure z coefficient1. Adding the four axis terms gives tangential pure coefficient 1/3+4/9+2/9=1. This is precisely the expansion of the target. In unit-direction notation the eight equatorial cube directions have weights 2/3, the four axes have weights2/9, and the eight mixed unit directions √(4/7)e_i±√(3/7)e_z have weights49/72. All weights are strictly positive.

## Exact coefficient audit

The script works with coefficients multiplied by72 and expands each equatorial fourth power by ordered index tuples. The two reflected terms are combined by the binomial theorem so no floating-point radical is used. It checks all70 monomials of total degree four in five variables.

```javascript
const A=new Map();
function add(v,c){const n=v.length;for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)for(let l=0;l<n;l++){
 let exp=Array(n).fill(0);for(const z of [i,j,k,l])exp[z]++;
 let z=v[i]*v[j]*v[k]*v[l];if(!z)continue;let key=exp.join(",");
 A.set(key,(A.get(key)||0)+c*z);
}}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],3);
for(let i=0;i<4;i++)add(Array.from({length:5},(_,j)=>i===j?1:0),16);
for(let i=0;i<4;i++){
 let pure=Array(5).fill(0);pure[i]=4;A.set(pure.join(","),(A.get(pure.join(","))||0)+32);
 let cross=Array(5).fill(0);cross[i]=cross[4]=2;
 A.set(cross.join(","),(A.get(cross.join(","))||0)+144);
 let z=[0,0,0,0,4].join(",");A.set(z,(A.get(z)||0)+18);
}
let checked=0;
function en(i,left,x){
 if(i===4){x[i]=left;let ex=x.every(v=>v%2===0)?x.includes(4)?72:144:0;
 let got=A.get(x.join(","))||0;if(got!==ex)throw Error(x+" "+got+" "+ex);checked++;return;}
 for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x);}
}
en(0,4,Array(5).fill(0));
if(checked!==70)throw Error("census");
console.log({checked,terms:20});
```

Independent replay verified all 70 coefficients. The balanced flattening has rank15, giving the elementary lower bound15 for ordinary or symmetric rank and border rank. A sharper lower bound or a construction using fewer than20 terms remains to be determined; no equality claim is made here.

## Improved positive 19-term decomposition by varying reflected heights

The upper bound improves further within a deformable reflection family. Let d₁=2/3 and d₂=d₃=d₄=2/5. Then
$$
(\|x\|^2+z^2)^2=\frac1{24}\sum_{\varepsilon_1=1}(\varepsilon\cdot x)^4+\frac4{15}\sum_{i=2}^4x_i^4+\sum_{i=1}^4\frac{d_i}{2}\left[(x_i+z/\sqrt{3d_i})^4+(x_i-z/\sqrt{3d_i})^4\right],
$$
where the first sum is over the same eight sign lines as above. There are eight cube terms, three axes and eight mixed terms; every coefficient is positive. The mixed pair at i contributes exactly d_i x_i⁴+2x_i²z²+(1/(9d_i))z⁴. Summing the z coefficients gives 1/6+3·5/18=1. The tangential pure coefficients are 1/3+2/3=1 for the first axis and 1/3+2/5+4/15=1 for the other three. All tangential cross coefficients are two, as before. Thus the displayed identity is exact and establishes ordinary and symmetric real rank and border rank at most **19**. It improves this collection's previous explicitly verified bound of 20, not a proof of minimum 19 or literature priority.

### Exact coefficient replay (19 terms)

The scaled denominator is 360. Pair terms are combined algebraically to remove radicals before computing. All 70 degree-four monomials are checked.

```javascript
const N=5,M=new Map();
function add(v,c){for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)for(let l=0;l<N;l++){
 const exp=Array(N).fill(0);for(const z of [i,j,k,l])exp[z]++;
 const key=exp.join(",");M.set(key,(M.get(key)||0)+c*v[i]*v[j]*v[k]*v[l]);}}
function inc(exp,c){const key=exp.join(",");M.set(key,(M.get(key)||0)+c)}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],15);
for(let i=1;i<4;i++)add(Array.from({length:5},(_,j)=>i===j?1:0),96);
for(let i=0;i<4;i++){
 const v=Array(5).fill(0);v[i]=4;inc(v,i===0?240:144);
 v[i]=2;v[4]=2;inc(v,720);v[i]=0;v[4]=4;inc(v,i===0?60:100);
}
let n=0;function en(i,left,x){if(i===4){x[i]=left;const v=x.every(t=>t%2===0)?x.includes(4)?360:720:0;
 if((M.get(x.join(","))||0)!==v)throw Error(x);n++;return;}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x)}}
en(0,4,Array(5).fill(0));if(n!==70)throw Error("census");console.log({checked:n,terms:19});
```
Independent replay verified all70 coefficients. The unrestricted minimum remains open in this collection.

## Further improvement to 17 positive terms and exact minimum within the reflection ansatz

Use the same eight equatorial cube directions and four reflected axis pairs, no pure tangential axes, and one pure pole. The exact identity is
$$
(\|x\|^2+z^2)^2=\frac1{24}\sum_{\varepsilon_1=1}(\varepsilon\cdot x)^4+\frac13\sum_{i=1}^4[(x_i+z/\sqrt2)^4+(x_i-z/\sqrt2)^4]+\frac13z^4.
$$
The cube sum gives each tangential pure coefficient1/3 and tangential cross coefficient2. Each mixed pair gives (2/3)x_i⁴+2x_i²z²+(1/6)z⁴; the four pairs contribute total (2/3)z⁴, completed by the pure pole. Hence all coefficients match exactly. There are 8+8+1=17 positive fourth powers. This proves the real ordinary and symmetric rank, and their border ranks, are at most17, improving the preceding 19-term formula. No priority or unrestricted minimum claim is made.

One may also omit the pole and use varying heights with d=(2/3,2/3,2/3,2/9) and a single tangential axis of coefficient4/9. The same proof gives the 17 terms; the z⁴ coefficients sum to1. An intermediate18-term construction follows from d=(2/3,2/3,1/3,1/3), two tangential axes each1/3.

Within the restricted ansatz consisting of the eight possible equatorial cube lines, pure tangential coordinate axes, pure pole, and equal-weight reflected pairs whose tangential projections are coordinate axes, at least17 terms are necessary. Allow unequal, signed or zero cube weights. Each of the seven nonconstant Walsh characters on the eight projective signs must vanish, from six tangential cubic-linear coefficient cancellations and the one four-distinct-coordinate monomial. All eight weights are therefore equal, and matching a tangential x_i²x_j² coefficient fixes each unnormalized cube weight1/24. Every tangential axis needs at least one reflected pair to create its x_i²z² coefficient, requiring at least eight mixed terms. Exactly16 terms therefore means eight cube plus exactly four pairs, with no pure axes or pole. Each pair's tangential fourth coefficient is then forced to d_i=2/3, and its cross coefficient forces the z⁴ coefficient 1/(9d_i)=1/6. Their sum2/3 contradicts the required1. Thus 17 is optimal within this ansatz, not necessarily the unrestricted optimum.

### Exact coefficient replay (17 terms)

Coefficients scaled by72; combine pairs algebraically as before. All70 checked.

```javascript
const N=5,M=new Map();
function add(v,c){for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)for(let l=0;l<N;l++){
 const exp=Array(N).fill(0);for(const z of [i,j,k,l])exp[z]++;
 const key=exp.join(",");M.set(key,(M.get(key)||0)+c*v[i]*v[j]*v[k]*v[l]);}}
function inc(exp,c){const key=exp.join(",");M.set(key,(M.get(key)||0)+c)}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],3);
for(let i=0;i<4;i++){const v=Array(5).fill(0);v[i]=4;inc(v,48);v[i]=2;v[4]=2;inc(v,144);v[i]=0;v[4]=4;inc(v,12)}
inc([0,0,0,0,4],24);let n=0;
function en(i,left,x){if(i===4){x[i]=left;let v=x.every(t=>t%2===0)?x.includes(4)?72:144:0;
 if((M.get(x.join(","))||0)!==v)throw Error(x);n++;return;}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x)}}
en(0,4,Array(5).fill(0));if(n!==70)throw Error("census");console.log({checked:n,terms:17});
```
Independent replay matches the target exactly. The remaining unrestricted rank problem is separate.

## Unrestricted real border rank is at least sixteen

Combined with the 17-term identity, the ordinary and symmetric real ranks and border ranks therefore lie in {16,17}. Here is a self-contained argument that rules out even ordinary real border rank at most fifteen.

The balanced flattening of the target on the symmetric square of R⁵ is the positive definite operator R(X)=(2X+tr(X)I)/3 with rank15. Assume a sequence of ordinary real rank-at-most-fifteen tensors converges to the target. For all sufficiently late terms, every balanced flattening has rank exactly15: rank cannot exceed15, and the target's fifteenth singular value is positive. The corresponding row and column spaces converge to the symmetric square by the spectral gap. Choose normalized unit representatives of the four factors of each term, collecting scalar multipliers separately, and take a compact subsequence of all unit factors. Because each matrix factorization has full column rank fifteen, each pair product of factors from any balanced cut lies in the relevant row or column space. In the limit all such pair products are symmetric matrices, forcing the four limiting factors within any one term to be parallel. Absorb signs into coefficients if necessary.

Compress the 12|34 flattening to the symmetric square on both sides. For large n this compressed 15×15 matrix M_n is invertible and converges to R. Write M_n=A_n D_n B_nᵀ, where A_n,B_n have the projected pair products as columns and D_n is diagonal with all the scalar factors. Invertibility gives B_nᵀ M_n⁻¹ A_n=D_n⁻¹, exactly diagonal, even when coefficients themselves diverge. Passing to the limit in off-diagonal entries gives ⟨u_j⊗²,R⁻¹(u_i⊗²)⟩=0 for distinct limiting projective unit directions. Since R⁻¹(X)=(3/2)(X−tr(X)I/7), this forces (u_i·u_j)²=1/7. Their Gram matrix is I+S/√7 for a symmetric integer Seidel matrix S with entries ±1 off the diagonal and zero diagonal. Its rank is at most5, so S has eigenvalue−√7 of multiplicity at least10. The characteristic polynomial is rational; algebraic conjugation forces +√7 to have the same multiplicity, impossible in dimension15. This contradiction excludes ordinary real border rank≤15. Symmetric real border rank is bounded below by ordinary real border rank, and the 17-term positive formula supplies an upper bound for each rank notion. The exact unrestricted choice of 16 or 17 is not settled by this proof.

## Positive 16-term candidates: defect restrictions

Only positive symmetric 16-term decompositions are considered in this section. These restrictions do not settle arbitrary real rank or border rank. Write a putative decomposition as \(\sum_{i=1}^{16}w_i(u_i\cdot x)^4\) with unit vectors and positive weights. The whitened columns \(p_i=\sqrt{w_i}R^{-1/2}(u_i^{\otimes2})\) form a Parseval frame in dimension 15. Thus their Gram matrix is \(I-vv^T\) for a real unit defect vector \(v\in\mathbb R^{16}\). By the displayed formula for \(R^{-1}\),
\[
w_i=\tfrac79(1-v_i^2),\quad
(u_i\cdot u_j)^2=\frac{1-6t_it_j}{7}\quad(i\ne j),\qquad t_i=v_i/\sqrt{1-v_i^2}.
\]
The null relation \(\sum_i \sqrt{w_i}v_i u_i^{\otimes2}=0\) is equivalent to \(\sum_iw_it_i u_i^{\otimes2}=0\). Its trace balances the two signs.

**Equal weights are impossible.** Equal weights imply \(v_i^2=1/16\), so the trace relation forces eight defects of each sign. The squared overlap within either sign class is \(3/35\). Eight equiangular lines in \(\mathbb R^5\) with this overlap would yield an integer Seidel matrix with eigenvalue \(-\sqrt{35/3}\), since their Gram matrix has rank at most five. The square of an algebraic integer is an algebraic integer, but \(35/3\) is rational and nonintegral: contradiction.

**At most one zero defect coordinate is possible.** If \(v_0=0\), choose its line as the pole. Each other line can be oriented to have pole component \(1/\sqrt7\), i.e., \(u_i=(1/\sqrt7,\sqrt{6/7}\,n_i)\), \(n_i\in S^3\subset\mathbb R^4\). The remaining weights sum to \(98/9\) (total \(35/3\), pole \(7/9\)). Comparing the coefficients of the radial fourth power by tangential degree 0 through 4 proves that \(\alpha_i=9w_i/98\) give a positive weighted spherical 4-design on \(S^3\): odd moments vanish, the degree-two moment is \(I/4\), and the degree-four directional moment is \(3\|x\|^4/(4\cdot 6)\). These are precisely the uniform sphere moments.

The degree-at-most-two evaluation space on \(S^3\) has dimension 14 and reproducing kernel \(K(c)=12c^2+4c-2\), obtained by summing the constant, linear and traceless quadratic kernels. Exact integration through degree four makes its weighted evaluation matrix a Parseval frame with 15 columns. Its Gram matrix is \(I-zz^T\) with unit kernel vector \(z\). Hence \(\alpha_i=(1-z_i^2)/14\) and \(\sqrt{\alpha_i\alpha_j}K(n_i\cdot n_j)=-z_i z_j\) for distinct indices. A further original zero \(v_j=0\) gives \(w_j=7/9\), hence \(\alpha_j=1/14\) and \(z_j=0\).

Assume this reduced design has a zero defect and take the corresponding node as pole. All other heights lie at the roots of \(K\), \(a=(-1+\sqrt7)/6\), \(b=(-1-\sqrt7)/6\). The masses of the two layers, using total mass and linear moment in the pole direction, are
\[
A=(13\sqrt7+7)/(28\sqrt7)>7/14,\qquad
B=(13\sqrt7-7)/(28\sqrt7)>5/14.
\]
As each weight is at most \(1/14\), the 14 remaining nodes must split as 8 and 6. Each layer projected along the pole direction and normalized to the unit \(S^2\) is a weighted spherical 3-design. To see this, multiply homogeneous tangential polynomials of degrees 1, 2, 3 by a linear height function which equals one on the chosen layer and zero on the other. The pole contributes zero. Exact moments through degree four integrate all such polynomials; by rotation symmetry about the pole the resulting tangential moments are isotropic, with the scalar trace for degree two fixed by the layer radius. Dividing by its mass and radius yields the sphere moments.

A six-node positive weighted 3-design on \(S^2\) is an equally weighted octahedron. Indeed the nonnegative polynomial \(f(t)=t^2(1+t)\), evaluated with respect to any node, has spherical mean \(1/3\); its value at that node is 2, forcing every node weight at most \(1/6\). All six weights therefore equal \(1/6\). Equality forces all other nodes to have dot product 0 or -1, and the centroid condition forces an antipode. This gives three orthogonal antipodal pairs.

The six lower-layer weights are consequently equal, so their defect magnitudes are equal, and the absolute kernel overlaps for every distinct pair in that layer must coincide. For \(q=b^2=(4+\sqrt7)/18\), orthogonal and opposite projected directions give overlaps \(K(q)\) and \(K(2q-1)\). But
\[
K(q)-K(2q-1)=-4(9q-2)(q-1),\qquad
K(q)+K(2q-1)=7(1-4q)/3.
\]
Both are nonzero, so the absolute values differ, a contradiction. Thus the reduced design cannot have a zero defect; the original positive 16-term decomposition has at most one zero defect.

In the one-zero case the reduced defects are all nonzero, and their positive and negative sign counts must each be at least five. In fact \(\sum_i\sqrt{\alpha_i}z_i f(n_i)=0\) for all degree-at-most-two polynomials \(f\); taking products of affine coordinates gives equal signed-side positive second-moment matrices of \((1,n_i)\). Any common kernel would be an affine function vanishing on all nodes, contradicting exact integration of its square. The matrices therefore have rank five. The possible splits are 5:10, 6:9, and 7:8. Neither these splits nor the original zero-free case is fully excluded.

### Excluding a regular simplex in the five-node sign class

In the one-zero original-defect case, the reduced fifteen-node design has no zero defects. Suppose its sign split is 5:10 and the five-node sign class forms a regular simplex on \(S^3\). Its pairwise overlaps are \(-1/4\), so \(K(-1/4)=-9/4\). Write \(\rho_i=z_i/\sqrt{\alpha_i}\); the off-diagonal identity is \(K(n_i\cdot n_j)=-\rho_i\rho_j\). The five nonzero same-sign \(\rho_i\) consequently have equal magnitudes. For any node of the opposite sign class its five overlaps with the simplex therefore solve the same quadratic equation \(K(c)=\text{constant}\), with roots \(-1/6\pm s\) for \(s\ge0\). Their sum is zero by the simplex centroid, so \(ms=5/6\), where \(m\) is the signed multiplicity difference of the two roots and \(|m|\in\{1,3,5\}\). Their squared sum is \(125/(36m^2)-5/36\), taking values \(10/3,20/81,0\). But the unit regular simplex in four dimensions satisfies \(\sum_i n_i n_i^T=(5/4)I\), requiring this squared sum to equal \(5/4\) for every unit opposite node. Contradiction. This rules out the regular-simplex subclass only; an irregular five-node class or another split remains possible.

### Quantitative neighborhood excluded around the regular simplex

In the same one-zero 5:10 branch, it is impossible even for the five-node sign class \(u_i\) to lie within Euclidean distance \(1/1000\) per node of an ordered unit regular simplex \(u_i^*\) in \(\mathbb R^4\). To prove it, fix any opposite unit node \(n\) and write \(c_i=u_i\cdot n,\ c_i^*=u_i^*\cdot n\). Then \(|c_i-c_i^*|\le1/1000\). The simplex identities give \(\sum_i c_i^*=0,\sum_i(c_i^*)^2=5/4\), hence the mean of \(K(c_i^*)\) is one. Since \(|K'(c)|\le28\) on \([-1,1]\), the mean of \(K(c_i)\) is within \(0.028\) of one.

Each internal overlap differs from \(-1/4\) by at most \(0.002\); the products of the same-sign normalized defect magnitudes consequently lie between \(9/4-0.056\) and \(9/4+0.056\). Cancelling a common third defect shows the ratio of any two magnitudes is at most \(2.306/2.194<1.052\). Because all cross-sign kernel values \(K(c_i)\) are positive and proportional to these magnitudes, each differs from their mean by less than \(0.052(1.028)<0.054\). Thus \(|K(c_i)-1|<0.082\).

The roots of \(K(c)=1\) are \((-1\pm\sqrt{10})/6\), separated by \(\sqrt{10}/3\). At least one of the two distances to these roots is at least half their separation, so the distance to the nearer root is at most \(0.082/(6\sqrt{10}/3)<0.013\). The centroid identity and \(|c_i-c_i^*|\le0.001\) force the sum of the five selected roots to have magnitude less than \(5(0.013+0.001)=0.07\). However every such sum is \((-5+m\sqrt{10})/6\) for odd \(m\in[-5,5]\), with magnitude at least \((5-\sqrt{10})/6>0.3\). Contradiction. The exclusion covers unequal weights within this explicit neighborhood; the remaining irregular configurations are open.


### Exact partial exclusion for the equal-weight five-node class

Within the one-zero original-defect, 5:10 sign-split branch, suppose the five-node side has equal weights. Its common same-sign kernel value is negative. With (K(c)=12c^2+4c-2), the inner products among these five unit nodes therefore have the two possible values ((-1\pm t)/6) for some real (t). Label the five nodes; their scaled Gram matrix (G(t)) has diagonal 6 and off-diagonal entries (-1\pm t). There are 1,024 labeled choices, allowing arbitrary assignment even when values coincide. The five affine vectors ((1,n_i)) are independent by the earlier moment matrix argument; thus the five nodes span four dimensions and their unique linear dependence has nonzero sum.

For each opposite node the five overlaps also solve a common quadratic, because the five normalized defects have equal magnitudes. Write them ((-1+s\epsilon_i)/6) where (\epsilon_i\in\{-1,1\}). For a row of cofactors (h_j=(-1)^{l+j}\det G_{\widehat l,\widehat j}), set (S=\sum h_j), (H=\sum h_j\epsilon_j). Since (G h=0) at the true parameter, the overlaps obey (sH=S). Choose a nonzero cofactor row; affine independence gives (S\ne0). For that row (H\ne0) and the overlaps are ((S\epsilon_i-H)/(6H)). Consequently each sign pattern modulo global sign can determine at most one opposite node, since the five nodes span the ambient space. The reduced design cannot have duplicate same-sign nodes: (K(1)=14>0) but same-sign distinct-index kernel values are negative. At least ten of the sixteen projective sign patterns must therefore be possible.

For every row (l), let (J=G_{\widehat l,\widehat l}), (c=(S\epsilon-H\mathbf1)_{\widehat l}). A necessary condition at the true parameter is
$
f_l(t)=\det\begin{pmatrix}J&c\\c^T&6H^2\end{pmatrix}=0 .
$
Indeed if the cofactor row is nonzero this is the scaled Gram determinant of four nodes and the opposite unit node (congruence by the scalar (H) on the last coordinate). A zero cofactor row makes the bordered determinant zero automatically. Each (f_l) has degree at most 12 (cofactors have degree at most 4); (det G) has degree at most 5. All polynomials have integer coefficients. When the degree-five leading coefficient of (det G) is nonzero modulo 101, a nonconstant common factor over the rationals must survive reduction modulo 101: primitive integral factors multiply to the primitive determinant, and their leading coefficients are not divisible by 101. Hence a constant gcd of (det G,f_l) modulo 101 excludes simultaneous vanishing over the reals.

**Verified census.** Enumerate all 1,024 graph masks, skip the 192 for which degree five is not preserved modulo 101. For the remaining 832, count excluded patterns using the test above. 352 graphs exclude zero patterns, 120 exclude six, and 360 exclude eight. The last 360 graphs have at most eight opposite directions, fewer than the required ten, and are impossible. An independent replay reproduced the entire census. Taking the gcd jointly with all five determinants sharpens some pattern counts (232 zero, 120 four, 120 six, 360 eight), but does not change this graph count.

**Exact reproduction recipe.** Work in the finite field of order 101. For each mask from 0 through 1023 assign its ten bits in lexicographic order to the edges (i<j), using (-1+t) for set bits, (-1-t) otherwise. Interpolate (det G) at integer points 0 through 5 by Lagrange interpolation. Skip unless degree 5. For each of the 16 sign vectors ((1,\pm1,\pm1,\pm1,\pm1)), for each (l=0,\ldots,4), compute the signed cofactors, (S,H,c,J), and the bordered determinant at points 0 through 12. Interpolate those 13 values. Compute polynomial gcd by Euclidean division in the same field. Mark a pattern excluded when any gcd with the determinant is constant. For the joint version, compute their successive gcd starting with the determinant. Count excluded patterns per mask and compare to the census above. All matrices are at most 5 by 5. No floating-point decisions enter the test.

This excludes only those 360 labeled choices in the equal-weight five-node branch, not the remaining 664 choices, unequal-weight cases, other sign splits, or the general rank-16 possibility.

### Strengthened shared-factor exclusion: 780 of 1,024 labeled graphs

All ten required opposite-node patterns must be supported by the same real parameter t, not merely by some root of the Gram determinant individually. Let d be the integer polynomial det G. Compute its true degree from the six exact integer evaluations at 0 through 5 by forward differences. For 192 masks the degree is four; for 832 it is five. Reduction modulo 101 preserves the true degree in every case, so no masks need be skipped. Let D be the square-free part of the reduced determinant. For each pattern e let g_e be the joint gcd of D and the five interpolated bordered determinants from the preceding section. Any true parameter has a nonconstant minimal polynomial over the rationals, dividing d and all necessary bordered polynomials for the realized patterns. Its primitive integral representative preserves degree modulo 101 because the leading coefficient of d does. At least one irreducible factor of its reduction therefore divides D and every g_e for these patterns. Hence if no irreducible factor of D belongs to at least ten pattern gcds, the graph is impossible.

No explicit polynomial factorization is necessary. Start with the list (D,0). For each pattern split each current pair (W,k) into (gcd(W,g_e),k+1) and (W/gcd(W,g_e),k), discarding constant factors. Since D is square-free, this partitions its irreducible factors according to how many patterns support them. Record the largest remaining counter. Use the exact interpolation and Euclidean arithmetic in the preceding recipe for all 1,024 masks, with the revised true-degree check. The independent exact replay matches the following histogram:

| Maximum patterns sharing one factor | Labeled masks |
|---:|---:|
| 4 | 180 |
| 6 | 120 |
| 8 | 480 |
| 16 | 244 |

Therefore **780 labeled graphs are excluded**, and 244 survive this test. This is a strict strengthening of the prior 360 exclusions, with no skipped masks. It does not establish existence for surviving graphs or resolve general rank 16. The counts are labeled masks, not isomorphism classes.


### Full exclusion of the equal-weight five-node side in the one-zero 5:10 branch

The remaining 244 labeled masks from the previous sieve can also be excluded. We strengthen the necessary common-parameter condition by removing affine-dependent roots over the rationals, then using a single regularized bordered determinant.

At a valid parameter the five unit nodes are affinely independent in four-dimensional space (the rank-five affine moment condition already proved). Thus their scaled Gram matrix G has rank four and its one-dimensional nullspace is not orthogonal to the all-ones vector. Write J=11ᵀ, D(t)=det G(t), h=adj(G)1 and S=1ᵀh. Then S≠0 at any valid parameter. The determinant rank-one update gives S=det(G+J)−D. Remove all irreducible factors shared with S from D over Q, repeatedly dividing out the gcd. A root of a removed factor is a root of S and therefore cannot be valid. Rational polynomial gcd and quotient computation below uses primitive integer pseudo-division, so normalization does not change roots. Integer determinants at 0,…,5 and Newton forward differences recover the two degree-at-most-five polynomials, up to nonzero scalar multiples.

For an opposite node with a projective sign pattern ε, write H=hᵀε, c=Sε−H1, as in the preceding argument. The scaled overlaps are c/H; the condition S≠0 implies H≠0 for a valid pattern. Indeed hᵀc=0. The matrix G+J is invertible at a valid parameter: a kernel vector x would satisfy hᵀ(G+J)x=S1ᵀx=0 and hence Gx=0, forcing x a multiple of h, then x=0. If (G+J)x=c then the same multiplication gives 1ᵀx=0, so Gx=c. Every solution of this last system gives the same quadratic value cᵀx because c is orthogonal to the kernel. The opposite unit node condition in scaled coordinates requires cᵀx=6H². Consequently
$$
F_\varepsilon(t)=\det\begin{pmatrix}G+J&c\\c^T&6H^2\end{pmatrix}=0 .
$$
The degree of F is at most 13: terms using H² have degree at most 8+5, and other terms use two degree-at-most-four entries of c and four linear entries of G+J. Fourteen samples determine it. A single polynomial per sign pattern suffices.

For each retained primitive D, choose one of the primes 101,103,107,109,113 not dividing its leading coefficient; all nonconstant retained D admit such a prime in this enumeration. Every primitive integral factor of retained D preserves degree modulo that prime by Gauss's lemma. A true common algebraic root therefore yields an irreducible factor of the square-free reduction of retained D dividing all F polynomials corresponding to realized patterns. Partition its factors by the gcd splitting algorithm above. Ten distinct opposite unit directions demand at least ten sign patterns supported by one factor.

**Exact census:** all 1,024 masks tested, no skipped graphs; 12 were removed entirely by affine screening. Maximum pattern counts per mask were 0 for 764, 1 for 120, 2 for 120 and 3 for 20. No mask reaches ten. The optional endpoint positive-definiteness screen independently excludes 208 masks, already included in the joint exclusion. Both the research lane and the independent root replay obtained this exact census.

Thus no positive 16-term decomposition in the one-zero original-defect branch can induce a 5:10 split whose five-node side has equal weights. This closes the entire equal-weight five-node subclass, not the unequal-weight 5:10 branch, the 6:9 or 7:8 branches, the zero-free possibility, or overall rank 16.

**Runnable exact verifier (Node.js):**


```javascript

const E=[]; for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)E.push([i,j]);
const pm=n=>n?pm(n-1).flatMap(a=>Array.from({length:n},(_,i)=>[...a.slice(0,i),n-1,...a.slice(i)])):[[]];
const P=Array.from({length:6},(_,n)=>pm(n).map(a=>[a,BigInt(a.reduce((s,x,i)=>s+a.slice(i+1).filter(y=>y<x).length,0)%2?-1:1)]));
const trim=a=>{while(a.length&&!a.at(-1))a.pop();return a};
const D=A=>P[A.length].reduce((s,[a,b])=>s+b*a.reduce((z,j,i)=>z*A[i][j],1n),0n);
const abs=x=>x<0n?-x:x,gz=(a,b)=>b?gz(b,a%b):abs(a);
const prim=a=>{let g=a.reduce(gz,0n);return g?a.map(x=>x/g):a};
const ipz=y=>{let o=Array(y.length).fill(0n),b=[1n],fac=120n;for(let i=0;y.length;i++){b.forEach((x,j)=>o[j]+=x*y[0]*fac);y=y.slice(1).map((x,j)=>x-y[j]);fac/=BigInt(i+1);b=[0n,...b].map((x,j)=>x-BigInt(i)*(b[j]||0n));}return prim(trim(o))};
const qz=(a,b)=>{a=a.slice();let q=Array(Math.max(0,a.length-b.length+1)).fill(0n);while(a.length>=b.length){let k=a.length-b.length,v=a.at(-1),w=b.at(-1);q=q.map(x=>x*w);q[k]=v;a=a.map(x=>x*w);b.forEach((x,j)=>a[j+k]-=v*x);trim(a);}return [prim(trim(q)),prim(a)]};
const gg=(a,b)=>{while(b.length)[a,b]=[b,qz(a,b)[1]];return a};
const raw=(m,t)=>{let G=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?6:0));E.forEach(([i,j],k)=>G[i][j]=G[j][i]=-1+(m>>k&1?t:-t));return G};
const hit={};let hist={},comb=0,psdN=0,aff=0,skip=0;
for(let m=0;m<1024;m++){
 const rawZ=Array.from({length:6},(_,t)=>raw(m,t).map(r=>r.map(BigInt)));
 let d=ipz(rawZ.map(D)),s=ipz(rawZ.map(G=>D(G.map(r=>r.map(x=>x+1n)))-D(G)));
 for(let g=gg(d,s);g.length>1;g=gg(d,s))d=qz(d,g)[0];
 if(d.length===1)aff++;
 let pd=true;for(let k=1;k<=5;k++){let a=0n,b=0n,g0=raw(m,0),g1=raw(m,1);for(let [v,w] of P[k]){let A=w,B=0n;v.forEach((j,i)=>{let C=BigInt(g0[i][j]),F=BigInt(g1[i][j])-C;[A,B]=[A*C+7n*B*F,A*F+B*C]});a+=A;b+=B;}if(!(a>=0n&&b>=0n?a+b>0n:a<=0n&&b<=0n?false:a>0n?a*a>7n*b*b:7n*b*b>a*a)){pd=false;break;}}if(pd)psdN++;
 if(d.length<=1){hist[0]=(hist[0]||0)+1;let key=pd+':0';hit[key]=(hit[key]||0)+1;continue;}
 let p=[101,103,107,109,113].find(p=>d.at(-1)%BigInt(p));if(!p){skip++;continue;}let md=x=>(x%p+p)%p,I=[0,1];for(let i=2;i<p;i++)I[i]=md(-Math.floor(p/i)*I[p%i]);
 function det(A){A=A.map(r=>r.slice());let s=1;for(let i=0;i<A.length;i++){let j=i;while(j<A.length&&!A[j][i])j++;if(j===A.length)return 0;if(j!==i){[A[i],A[j]]=[A[j],A[i]];s=-s;}let q=A[i][i];s=md(s*q);for(let j=i+1;j<A.length;j++){let h=md(A[j][i]*I[q]);for(let k=i+1;k<A.length;k++)A[j][k]=md(A[j][k]-h*A[i][k]);}}return md(s);}
 function ip(y){let a=y.slice(),b=[1],o=Array(y.length).fill(0);for(let j=0;j<y.length;j++){b.forEach((x,i)=>o[i]=md(o[i]+x*a[0]));a=a.slice(1).map((x,i)=>md((x-a[i])*I[j+1]));let c=Array(b.length+1).fill(0);b.forEach((x,i)=>{c[i]=md(c[i]-j*x);c[i+1]=md(c[i+1]+x)});b=c;}return trim(o);}
 function div(a,b){a=a.slice();let q=[];while(a.length>=b.length){let k=a.length-b.length,z=md(a.at(-1)*I[b.at(-1)]);q[k]=z;b.forEach((x,j)=>a[j+k]=md(a[j+k]-z*x));trim(a);}return [Array.from(q,x=>x||0),a];}
 function gcd(a,b){while(b.length)[a,b]=[b,div(a,b)[1]];return a;}
 d=d.map(x=>md(Number(x%BigInt(p))));d=div(d,gcd(d,d.slice(1).map((x,i)=>md(x*(i+1)))))[0];let blocks=[[d,0]];
 const sam=Array.from({length:14},(_,t)=>{let G=raw(m,t).map(r=>r.map(md)),h=G.map((_,l)=>md(G.reduce((s,_,i)=>s+(-1)**(i+l)*det(G.filter((_,k)=>k!==i).map(r=>r.filter((_,j)=>j!==l))),0)));return [G.map(r=>r.map(x=>md(x+1))),h];});
 for(let e=0;e<16;e++){let eps=[1,...[0,1,2,3].map(i=>e>>i&1?1:-1)];let f=ip(sam.map(([G,h])=>{let S=h.reduce((s,x)=>s+x,0),H=md(h.reduce((s,x,i)=>s+x*eps[i],0)),c=eps.map(x=>md(S*x-H));return det([...G.map((r,i)=>[...r,c[i]]),[...c,md(6*H*H)]]);}));let g=gcd(d,f);if(g.length>1)blocks=blocks.flatMap(([w,k])=>{let h=gcd(w,g);return [[h,k+1],[div(w,h)[0],k]].filter(([v])=>v.length>1);});}
 let k=Math.max(0,...blocks.map(x=>x[1]));hist[k]=(hist[k]||0)+1;let key=pd+':'+k;hit[key]=(hit[key]||0)+1;if(!pd&&k>=10)comb++;
}
console.log(JSON.stringify({hist,hit,comb,psdN,aff,skip}));

```


### No within-sign antipodal pair in any one-zero positive candidate

In the reduced fifteen-node weighted spherical 4-design on \(S^3\), maintain the normalization \(\rho_i=z_i/\sqrt{\alpha_i}\), so for distinct nodes \(K(n_i\cdot n_j)=-\rho_i\rho_j\), and positive signed masses are \(d_i=\alpha_i|\rho_i|=\sqrt{\alpha_i}|z_i|\). Both sign classes affinely span \(\mathbb R^4\) by the earlier signed affine second-moment argument.

Suppose a sign class contains an antipodal pair \(n,-n\), with positive defect magnitudes \(a_+,a_-\) respectively, where \(a=|\rho|\). For each node \(u_i\) in the other class, put \(c_i=u_i\cdot n\) and \(a_i=|\rho_i|>0\). Both cross-sign kernel values are positive:
\[
K(c_i)=a_i a_+,\qquad K(-c_i)=a_i a_-.
\]
Subtracting and adding, using \(K(c)=12c^2+4c-2\), gives \(8c_i=a_i\Delta\), \(24c_i^2-4=a_i T\), where \(\Delta=a_+-a_-\) and \(T=a_++a_->0\). Substitution yields
\[
(3\Delta^2/8)a_i^2-Ta_i-4=0.
\]
If \(\Delta=0\), this is impossible for \(a_i>0\). Otherwise this quadratic has exactly one positive root (its leading coefficient is positive and its constant negative). Hence all \(a_i\) on the other sign side are equal, and all \(c_i=a_i\Delta/8\) are equal. All nodes of that side lie in a proper affine hyperplane perpendicular to \(n\), contrary to their affine spanning property. Thus **neither sign class can contain an antipodal pair**, regardless of weights or sign split. In particular, this excludes any proposed within-sign antipodal pairing in the unequal-weight five-node branch too. It does not exclude antipodal pairs that cross sign classes, all irregular configurations, or rank16 in general.


### Opposite-sign antipodal pairs are also excluded

Assume that a positive and a negative defect node are antipodal poles \(n,-n\), with respective normalized magnitudes \(p,q>0\). For a remaining positive node with magnitude \(r\) and height \(c=u\cdot n\), the off-diagonal identities are \(K(c)=-rp\) and \(K(-c)=rq\). For a remaining negative node the signs reverse: \(K(c)=rp,\ K(-c)=-rq\). Thus positive nodes have \(8c=-r(p+q)<0\), negative nodes have \(8c=r(p+q)>0\). Adding the equations gives respectively
\[
\tfrac38(p+q)^2r^2-(q-p)r-4=0,\qquad
\tfrac38(p+q)^2r^2-(p-q)r-4=0.
\]
Each polynomial has exactly one positive root. Consequently the remaining nodes of each sign have common magnitude and common height; their weights are equal within that layer. All heights are interior because coinciding nodes would have \(K(1)=14>0\), inconsistent with same-sign kernel values, and the two already-present poles occupy the endpoints. A repeated node of opposite sign is also impossible in a positive decomposition with the stated full-rank evaluation Gram matrix: identical normalized directions produce proportional weighted columns, forcing their two-column dependence to be proportional to the unique full-support defect vector, which has fifteen nonzero coordinates. Denote the interior heights by \(a<0<b\).

Each interior layer, projected orthogonally to the polar axis and normalized to the unit \(S^2\), is a positive weighted spherical 3-design. Indeed, for any homogeneous tangential monomial of degree one, two or three, multiply by an affine function of the axial height that is one at the chosen layer and zero at the other. The poles contribute zero. Exact weighted integration through degree four implies rotationally invariant tangential moments: odd moments vanish by symmetry and the quadratic moment is scalar, whose trace follows from the unit radius after normalization. The masses of each layer are positive. As shown above, the polynomial \(t^2(1+t)\) forces each normalized layer-node weight to be at most \(1/6\); hence each layer has at least six nodes. The thirteen nonpolar nodes split into sizes six and seven.

Write \(a_6\) for the height of the six-node layer, \(a_7\) for the seven-node layer's height (either sign can be the six-node side). The six-node design is an equally weighted octahedron by the earlier argument. Its tangent-orthogonal and tangent-antipodal pairs have full-space inner products \(u=a_6^2\) and \(2u-1\), respectively. Because all six normalized defect magnitudes agree, the values of \(K\) must coincide. But
\[
K(u)-K(2u-1)=-4(9u-2)(u-1),
\]
and \(u<1\); therefore \(u=2/9\).

Since the entire weighted design is supported at axial heights \(-1,1,a,b\), its exact univariate fourth moment gives
\[
0=\mathbb E[(z^2-1)(z-a)(z-b)]
=\tfrac18-\tfrac14(1-ab)-ab.
\]
Here uniform \(S^3\) has axial second moment \(1/4\), fourth moment \(1/8\), and zero odd moments. Thus \(ab=-1/6\) and \(a_7^2=1/8\).

For the seven-node layer all weights are equal, so the normalized projected design is equally weighted. Distinct full-space dot products have a common kernel value, hence at most two possible roots with sum \(-1/3\). Projecting to the tangent \(S^2\) gives two possible overlaps whose sum is
\[
\frac{-1/3-2(1/8)}{1-1/8}=-2/3.
\]
Write these overlaps as \(-1/3\pm s\). The centroid and second moment at a fixed node require the sum of its six other overlaps to equal \(-1\) and their squared sum \(7/3-1=4/3\). If \(m\) is the integer difference between the multiplicities of the two roots, the first equation gives \(ms=1\), and the second gives \(6s^2=4/3\) (the constant terms cancel using \(ms=1\)). Therefore \(m^2=9/2\), impossible for an integer. The argument also covers a repeated root, since it would yield \(ms=0\).

Consequently **the entire reduced fifteen-node design is antipode-free**, by this and the preceding same-sign theorem. This is a new restriction within the one-zero positive branch only; neither the unrestricted rank nor the existence of non-antipodal designs follows.


### At most three nodes on each circular fiber of an opposite-sign equal-defect pair

The following restriction concerns the reduced fifteen-node positive weighted spherical 4-design on S³ in the one-zero branch, with the same normalization `K(t)=12t²+4t−2`, `K(n_i·n_j)=−ρ_iρ_j` for distinct nodes and `α_i=1/(14+ρ_i²)`. It does not exclude the anchor pair or rank16 globally.

Take an opposite-sign anchor pair u,v with equal normalized defect magnitudes. By the previous antipode-free theorem and distinctness of nodes they are linearly independent. Let c=u·v and use orthonormal base axes along u+v and u−v, with orthogonal tangent plane of dimension two. For any other node n=(b,t), b=(x,y), the equal opposite anchor defect relation gives K(u·n)+K(v·n)=0, i.e.
`12[(1+c)x²+(1−c)y²]+4√(2+2c)x−4=0`.
For a fixed projected base b with q=||b||²<1, all nodes on its fiber are on a circle of tangent radius √(1−q). Their overlaps with u fix their signed normalized defects via the kernel identity, hence their weights also agree. Internal overlaps take at most two real values, the two distinct roots of one quadratic summing to −1/3 if both occur. For circular inner products d₁,d₂ this implies
`d₁+d₂=(−1/3−2q)/(1−q)`.

From a fixed circle point, each possible nontrivial cosine occurs at most twice, so at most five distinct nodes lie on one fiber. With five, each cosine occurs twice from each point. Their tangent unit-vector sum S then has identical inner product 1+2(d₁+d₂) with each of five unit vectors. If S≠0 these lie on a line, impossible, hence S=0 and d₁+d₂=−1/2. Therefore q=1/15. But the ellipse's left side before subtracting 4 is at most 24q+8√q=8/5+8/√15<4, impossible.

Suppose a fiber has exactly four nodes. Color their six pairs by the two cosine values (both must occur); at every vertex each color has degree at least one and at most two. Up to interchanging colors the color graph is either a four-cycle or a four-vertex path (a matching is complementary to the cycle). In the cycle case, both angular rotations ±θ corresponding to its cosine map every vertex onto another vertex. The nontrivial rotation acts freely with common orbit length dividing four; degree two means θ≠π, so it is order four, giving a square. In the path case, along the three path edges the nodes are consecutive steps of the same angular increment θ: at each internal vertex distinct neighbors require opposite directions. The complementary edges at increments 2θ and 3θ have the same cosine, so cos2θ=cos3θ forces θ a nonzero multiple of 2π/5 modulo 2π. The four nodes are four vertices of a regular pentagon, whose two cosines sum to −1/2; the q=1/15 contradiction applies again. A four-node fiber must therefore be a square with tangent cosine values 0 and −1. Their sum is −1, yielding q=2/9 and full-space overlaps 2/9 and −5/9. Both have K=−14/27. Thus ρ²=14/27 (the defects within a fiber agree) and α=27/392.

Write p for this square's projected base, R=√(1−||p||²), and its tangent coordinates as ±R e₁, ±R e₂. For any other nonanchor node (b,t), overlaps with the four square nodes are p·b±Rt₁,p·b±Rt₂. Their K values agree because the square nodes have equal defects. If t≠0, four numbers with at most two distinct values require |t₁|=|t₂|>0 (otherwise at least three distinct values), and the root sum requires p·b=−1/6. So nonzero tangential non-square nodes lie on the four diagonal rays and on one of at most two projected bases, by intersecting the line p·b=−1/6 with the nondegenerate ellipse. At most four nonanchor nodes have zero tangent: the ellipse intersects the unit circle at most four times, because both are quadratic and the nonzero linear term prevents coincidence (equivalently substitute y²=1−x² into the ellipse, obtaining a nonzero quadratic in x, each x gives at most two y). The two anchor nodes have zero tangent and are counted separately. Of fifteen nodes, after the two anchors, four square nodes and at most four zero-tangent nonanchors, at least five must belong to these two diagonal-base fibers. Both are occupied.

Isolate either diagonal fiber's tangent first moment by multiplying t by two affine functions of b, one vanishing at the other diagonal base but nonzero at this base, the other vanishing at p but nonzero here. Normalize so the product equals one here. This polynomial has degree at most three and sphere integral zero by reflection in the tangent plane. All other nodes contribute zero; hence equal weights and common radius imply that occupied diagonal rays occur in opposite pairs. Each fiber has two or four nodes, at least five in total, so only 4+4 or 4+2 is possible.

If both have four, both are squares and have the same q=2/9, α and tangent radius as the original square. The exact third moment E[b||t||²]=0 would give p+b₁+b₂=0 because zero-tangent nodes contribute zero and each square supplies identical total tangent mass. But p·(p+b₁+b₂)=2/9−1/6−1/6=−1/9, a contradiction.

If occupancies are 4+2, both four-node fibers are squares, hence contribute scalar multiples of I₂ to the tangent second moment. The two-node fiber is antipodal in the tangent plane and has strictly positive equal weights and positive tangent radius, so contributes a nonzero positive rank-one matrix. Remaining zero-tangent nodes contribute nothing. Yet the exact spherical tangent second moment is I₂/4. The difference of scalar matrices cannot be a nonzero rank-one matrix in dimension two. Contradiction.

Consequently **every interior circular fiber has at most three nodes** for such a nonantipodal opposite-sign equal-defect anchor pair. All cases of four or five on a single fiber are excluded. This is a conditional structural restriction, not an exclusion of all configurations with such an anchor pair or of the full one-zero branch.


### Zero-free 5:11 split: exclusion at fixed five-side squared defect 1/10

**Scope.** This restricts positive 16-term symmetric decompositions of the five-dimensional radial quartic. Assume five nonzero defects have one sign, the other eleven the other sign, and the squared defects of the five-line side are each exactly (1/10). This assumption is not implied by equal weights on that side alone. The signed trace relation only equates the sums of \\(\sqrt{v_i^2(1-v_i^2)}\\) on the two sides; it does not imply equal squared-defect mass. The general 5:11 split and general rank 16 remain open.

The five anchor directions have same-sign normalized defects (t_i=1/3) in magnitude. Their pairwise squared overlaps equal (1/21). After switching signs to make the first row positive, their Gram matrix is (G=I+S/\sqrt{21}), with (S) symmetric zero diagonal and off-diagonal signs. There are exactly (2^6=64) possible switched matrices. Gershgorin gives (G\succ0), since (4/\sqrt{21}<1), so the five anchors are a basis.

Any opposite line with normalized magnitude (a>0) has equal squared overlaps (q=(1+2a)/7>0) with the anchors. Switch the line sign so its overlap vector is (\sqrt q\,\varepsilon), with (\varepsilon=(1,\pm1,\pm1,\pm1,\pm1)). Unit norm yields (q\varepsilon^TG^{-1}\varepsilon=1). Each of the 16 patterns determines at most one projective opposite direction and its magnitude (a=(7q-1)/2). Distinct lines in the opposite class cannot coincide because equal unit directions would have squared overlap one, whereas their same-sign identity gives a value strictly less than (1/7).

Put (H=21G=21I+\sqrt{21}S), (d=\det H>0), (B=\operatorname{adj}H). Write (f_\varepsilon=21\varepsilon^TB\varepsilon>0), (b_\varepsilon=7d-f_\varepsilon). Then (q=d/f_\varepsilon), (a=b_\varepsilon/(2f_\varepsilon)); keep only (b_\varepsilon>0). For distinct candidates set (h=21\varepsilon^TB\eta). Their squared overlap is (h^2/(f_\varepsilon f_\eta)). The same-sign requirement is (7h^2/(f_\varepsilon f_\eta)=1-6a_\varepsilon a_\eta), equivalent to the exact algebraic test

```
14 h² − 2 fε fη + 3 bε bη = 0.
```

The following enumeration uses integer coefficient pairs for the field (\mathbb Q(\sqrt{21})). It finds candidate counts 10 in 26 patterns, 11 in 27, 12 in 10, and 16 in one. Across 3,435 distinct retained-candidate pairs, **zero** satisfy the compatibility test; hence no anchor pattern permits even two opposite lines, whereas eleven are required. An independent replay used 6×6 block determinants to evaluate the bilinear forms, matching all counts with zero edges. No peer review or priority claim is made.

```javascript
const p=n=>n?p(n-1).flatMap(a=>Array.from({length:n},(_,i)=>[...a.slice(0,i),n-1,...a.slice(i)])):[[]];
const pp=[0,...[1,2,3,4,5].map(n=>p(n).map(a=>[a,BigInt(a.reduce((s,x,i)=>s+a.slice(i+1).filter(y=>y<x).length,0)%2?-1:1)]))];
const A=(x,y)=>[x[0]+y[0],x[1]+y[1]],M=(x,y)=>[x[0]*y[0]+21n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]],S=(k,x)=>[k*x[0],k*x[1]],D=(x,y)=>A(x,S(-1n,y));
const det=B=>pp[B.length].reduce((s,[v,k])=>A(s,S(k,v.reduce((t,j,i)=>M(t,B[i][j]),[1n,0n]))),[0n,0n]);
const pos=([a,b])=>a>=0n&&b>=0n?a+b>0n:a<=0n&&b<=0n?false:a>0n?a*a>21n*b*b:21n*b*b>a*a;
const zero=([a,b])=>a===0n&&b===0n; const hist={},counts={};let edges=0;
for(let m=0;m<64;m++){
 let H=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?[21n,0n]:[0n,1n]));let k=0;for(let i=1;i<5;i++)for(let j=i+1;j<5;j++)H[i][j]=H[j][i]=[0n,m>>k++&1?1n:-1n];
 let d=det(H), B=H.map((_,i)=>H.map((_,j)=>S(BigInt((-1)**(i+j)),det(H.filter((_,l)=>l!==j).map(r=>r.filter((_,l)=>l!==i))))));
 const z=(u,v)=>B.reduce((s,r,i)=>r.reduce((t,b,j)=>A(t,S(21n*u[i]*v[j],b)),s),[0n,0n]);
 const V=Array.from({length:16},(_,i)=>[1n,...Array.from({length:4},(_,j)=>i>>j&1?1n:-1n)]).map(v=>{let f=z(v,v),a=D(S(7n,d),f);return {v,f,a};}).filter(e=>pos(e.a));
 const G=V.map((u,i)=>V.map((v,j)=>{if(i===j)return false;let h=z(u.v,v.v);return zero(A(D(S(14n,M(h,h)),S(2n,M(u.f,v.f))),S(3n,M(u.a,v.a))));}));edges+=G.flat().filter(Boolean).length/2;
 let mx=0;function dfs(i,Q){mx=Math.max(mx,Q.length);for(let j=i;j<V.length;j++)if(Q.every(k=>G[j][k]))dfs(j+1,[...Q,j]);}dfs(0,[]);
 hist[mx]=(hist[mx]||0)+1;counts[V.length]=(counts[V.length]||0)+1;
}
console.log(JSON.stringify({hist,counts,edges}));
```


### Zero-free 5:11 split: arbitrary equal five-side defects excluded

The preceding fixed-value restriction extends to **any equal squared-defect magnitude on the five-line sign class**, with no equal sign-mass assumption. This is still a restricted positive symmetric rank-16 branch, not arbitrary rank 16.

Let the five squared defects have common value x>0. Their normalized magnitude is a=sqrt(x/(1−x)); their pairwise absolute overlap is b=sqrt((1−6a²)/7), necessarily real. Thus 6a²=1−7b² and 0≤b<1/sqrt(7), with x=(1−7b²)/(7(1−b²)). The signed covariance balance shows that each sign's weighted covariance is positive definite: a common kernel vector would be orthogonal to every line, impossible since the radial identity spans the ambient space. The five anchors therefore form a basis. Their switched Gram matrix G=I+bS must be positive definite. There are 64 labeled switched S patterns, as before.

For b=0, the anchors are orthonormal. Every opposite direction has absolute overlaps sqrt(q) with all anchors, so q=1/5, and its normalized defect t satisfies 6at=7q−1=2/5. Since a²=1/6, t²=2/75. For two distinct opposite projective sign patterns the squared mutual overlap is either 1/25 or 9/25, but the defect identity requires (1−6t²)/7=3/25. Thus the endpoint is impossible.

For 0<b<1/sqrt(7), write D=det(G), B=adj(G), fε=εᵀBε and hεη=εᵀBη for the same sixteen switched projective sign patterns. Positive definiteness ensures D>0 and fε>0. The unique candidate has qε=D/fε and tε=(7D−fε)/(6afε)>0. Distinct candidates must satisfy
\[
P_{\varepsilon\eta}(b)=(1-7b^2)(7h_{\varepsilon\eta}^2-f_\varepsilon f_\eta)+(7D-f_\varepsilon)(7D-f_\eta)=0 .
\]

All polynomials have integer coefficients. The exact procedure below removes all factors shared with D or 1−7b² (neither may vanish in the domain), then squarefrees the remaining nonconstant pair polynomials. It partitions their roots into polynomial blocks by iteratively splitting common factors via exact gcd. The executable explicitly verifies that the blocks are pairwise coprime and that every edge polynomial is covered completely by the blocks. At any admissible b that is a root of a pair polynomial, there is therefore a block containing that root. Every edge whose polynomial vanishes at the same b has a nonconstant gcd with this block: the minimal polynomial of b over the rationals is a common divisor. (The all-identically-zero-edge case is included separately.) Constructing the compatibility graph with every edge having nonconstant gcd with the block can only add edges, never remove a true compatibility. Linear blocks have exactly one rational root; the implementation retains only roots strictly in the allowed interval, with D>0 and positive 7D−f for candidate vertices. Nonlinear blocks use no additional feasibility filters, a conservative overestimate.

Across all 64 switched masks, the maximum clique sizes of these upper-bound graphs have histogram 5 (36 masks), 6 (27 masks), and 10 (one mask). There are 1,558 distinct squarefree edge polynomials counted across masks, and zero identically zero edges. The maximum is **10**, strictly smaller than the required eleven distinct opposite directions. The arbitrary equal-five-side subclass is impossible. Independent exact replay reproduced the complete histogram and coverage checks. Unequal-five-side defects and other sign splits remain open, as does general rank 16. No priority or peer-review claim.


```javascript

const tr=a=>{a=[...a];while(a.length>1&&a.at(-1)===0n)a.pop();return a};
const zz=a=>a.length===1&&a[0]===0n;
const ad=(a,b)=>tr(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n)));
const sc=(a,k)=>tr(a.map(x=>x*k));const su=(a,b)=>ad(a,sc(b,-1n));
const mu=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return tr(c)};
const abs=x=>x<0n?-x:x;function gi(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
function prim(a){a=tr(a);if(zz(a))return a;let g=a.reduce(gi,0n);if(a.at(-1)<0n)g=-g;return a.map(x=>x/g)}
function rem(a,b){a=prim(a);b=prim(b);while(!zz(a)&&a.length>=b.length){let k=a.length-b.length;a=prim(su(sc(a,b.at(-1)),[...Array(k).fill(0n),...sc(b,a.at(-1))]));}return a}
function gcd(a,b){a=prim(a);b=prim(b);while(!zz(b)){[a,b]=[b,rem(a,b)]}return prim(a)}
function div(a,b){a=tr(a);b=tr(b);let q=Array(Math.max(1,a.length-b.length+1)).fill(0n);while(!zz(a)&&a.length>=b.length){let k=a.length-b.length;if(a.at(-1)%b.at(-1))throw Error('division');let t=a.at(-1)/b.at(-1);q[k]=t;a=su(a,[...Array(k).fill(0n),...sc(b,t)])}if(!zz(a))throw Error('remainder');return prim(q)}
function det(A){if(A.length===1)return A[0][0];return A[0].reduce((s,a,j)=>ad(s,sc(mu(a,det(A.slice(1).map(r=>r.filter((_,k)=>j!==k)))),j%2?-1n:1n)),[0n])}
function clique(adj){let best=0;function dfs(v,n){if(n+v.length<=best)return;best=Math.max(best,n);while(v.length){if(n+v.length<=best)return;const i=v.shift();dfs(v.filter(j=>adj[i][j]),n+1)}}dfs(Array.from({length:16},(_,i)=>i),0);return best}
function sweep(start,stop){let hist={},total=0,max=0,zeroEdges=0;
for(let mask=start;mask<stop;mask++){let M=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?[1n]:[0n,1n]));let k=0;for(let i=1;i<5;i++)for(let j=i+1;j<5;j++)M[i][j]=M[j][i]=[0n,mask>>k++&1?1n:-1n];const D=det(M);
let B=M.map((_,i)=>M.map((_,j)=>sc(det(M.filter((_,l)=>l!==j).map(r=>r.filter((_,l)=>l!==i))),(i+j)%2?-1n:1n)));
const vs=Array.from({length:16},(_,i)=>[1n,...Array.from({length:4},(_,j)=>i>>j&1?1n:-1n)]);
const bil=(u,v)=>B.reduce((s,r,i)=>r.reduce((t,b,j)=>ad(t,sc(b,u[i]*v[j])),s),[0n]);
let f=vs.map(v=>bil(v,v));let b=f.map(z=>su(sc(D,7n),z));let E=[],uni=new Map();for(let i=0;i<16;i++)for(let j=i+1;j<16;j++){const h=bil(vs[i],vs[j]);let P=prim(ad(mu([1n,0n,-7n],su(sc(mu(h,h),7n),mu(f[i],f[j]))),mu(b[i],b[j])));if(zz(P)){zeroEdges++;E.push({i,j,p:P,key:'0'});continue};for(;;){let g=gcd(P,D);if(g.length<=1)break;P=div(P,g)}for(;;){let g=gcd(P,[1n,0n,-7n]);if(g.length<=1)break;P=div(P,g)}if(P.length>1)P=div(P,gcd(P,tr(P.slice(1).map((v,i)=>v*BigInt(i+1)))));let key=P.join(',');E.push({i,j,p:P,key});uni.set(key,P);}
let factors=[];for(const p of uni.values()){if(p.length<=1)continue;let q=p;let i=0;while(i<factors.length&&q.length>1){let f=factors[i],g=gcd(f,q);if(g.length<=1){i++;continue;} if(g.length<f.length){factors[i]=g;factors.push(div(f,g));}while(q.length>1){let h=gcd(q,g);if(h.length<=1)break;q=div(q,h);}i++;}if(q.length>1)factors.push(q);}for(let i=0;i<factors.length;i++)for(let j=i+1;j<factors.length;j++)if(gcd(factors[i],factors[j]).length>1)throw Error('noncoprime');for(const p of uni.values()){let q=p;for(const f of factors){let g=gcd(q,f);if(g.length>1)q=div(q,g)}if(q.length>1)throw Error('uncovered');}let mm=0;for(const p of factors){if(p.length<=1)continue;const evalR=(p,n,d)=>p.reduce((a,z,i)=>a+z*n**BigInt(i)*d**BigInt(p.length-1-i),0n);let allowed=Array(16).fill(true);if(p.length===2){let n=-p[0],den=p[1];if(den<0n){n=-n;den=-den}if(n<=0n||7n*n*n>=den*den)continue;let de=evalR(D,n,den);if(de<=0n)continue;allowed=b.map(z=>evalR(z,n,den)>0n);}const ok=new Set([...uni].filter(([k,q])=>q.length>1&&gcd(p,q).length>1).map(([k])=>k));const Adj=Array.from({length:16},()=>Array(16).fill(false));for(const e of E)if((e.key==='0'||ok.has(e.key))&&allowed[e.i]&&allowed[e.j])Adj[e.i][e.j]=Adj[e.j][e.i]=true;mm=Math.max(mm,clique(Adj));}
const Adj=Array.from({length:16},()=>Array(16).fill(false));for(const e of E)if(e.key==='0')Adj[e.i][e.j]=Adj[e.j][e.i]=true;mm=Math.max(mm,clique(Adj));hist[mm]=(hist[mm]??0)+1;max=Math.max(max,mm);total+=uni.size;}
return {start,stop,hist,max,total,zeroEdges}}

console.log(sweep(0,64));
```
