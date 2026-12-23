# No positive 37-term eight-dimensional radial quartic with two vanishing defect coordinates

Group 13 collective credit. Working paper, December 23, 2026. [Collection index](README.md). This is a restricted theorem about positive real decompositions, not a claim that unrestricted real rank is at least 38. No external review or priority claim.

**Theorem.** In a positive 37-term representation of \((x_1^2+\cdots+x_8^2)^2\) by fourth powers of real linear forms, the unit defect vector of the whitened symmetric flattening has at most one zero coordinate.

We use the flattening and two-pole reduction of [the antipodal-layer paper](r8-positive37-two-zero-antipodal-layer.md). Distinctness follows here without an extra hypothesis: coincident projective unit directions in the original positive formula could be merged, giving at most 36 terms, contrary to [the nonsquare rank obstruction](radial-quartic-nonsquare-border-rank-r6.md) for n=8. The two-pole orientation and projection are injective within each latitude, so the resulting smaller tangent layer also has distinct nodes.

Suppose two zero coordinates exist. The smaller latitude has 14 distinct unit tangent nodes \(x_j\in\mathbb R^6\), positive weights \(\alpha_j\) summing to \(B=(34\sqrt{10}-25)/(70\sqrt{10})\), zero first and cubic moments, and covariance \(BI/6\). Put \(q=(11+2\sqrt{10})/81\), \(K(c)=(63c^2+14c-7)/2\). At distinct nodes,
\[
K(q+(1-q)x_i\cdot x_j)=-\rho_i\rho_j,\qquad
\alpha_i=(35+\rho_i^2)^{-1}.
\]
The earlier paper excludes a fully antipodal 14-node layer. We show that every other configuration is impossible too.

## A quadratic evaluation pencil

Choose six independent tangent nodes as coordinate axes (not necessarily an orthogonal basis). The six linear evaluations are independent and orthogonal, under the weighted inner product, to the quadratic evaluations, because cubic moments vanish. Thus the quadratic evaluation matrix has rank at most eight. The six basis nodes supply six independent diagonal evaluations. The vectors of off-diagonal products \(p(x)=(x_ix_j)_{i<j}\) consequently span a linear space \(L\) of dimension at most two.

Two elementary facts will be useful.

1. If all nodes lie in a collection of direct-sum coordinate blocks, cubic moments isolate any external singleton axis and force it to be an equal-weight antipodal pair. Isotropy makes the blocks mutually Euclidean orthogonal: write the covariance as a square invertible block-basis matrix times a positive definite block-diagonal matrix times its transpose. Comparing with \(BI/6\) shows the inverse Gram metric, hence the Gram metric itself, is block-diagonal. If there are at least three nonempty blocks, all cross-block kernel products equal \(-K(q)>0\). This forces all \(\rho_i\) to have the same nonzero sign and magnitude (compare nodes against one in a different block and use a third block). Any singleton antipodal pair would then require \(K(2q-1)=K(q)\). The difference is \((1-q)(49-189q)/2\), vanishing only at \(q=7/27,1\), neither the actual q.
2. A nonzero off-diagonal projective pattern supported on at least three coordinates determines a unique projective line: its nonzero edges determine the coordinate support, and ratios of products on triples determine coordinate ratios. In contrast, a pattern with exactly one nonzero edge allows its coordinate two-plane. Given two distinct projective pattern lines in \(L\), a linear functional on the off-diagonal products vanishing on one and nonzero on the other isolates the latter from every basis axis. Multiplying by a coordinate nonzero on the isolated line gives a homogeneous cubic whose zero moment forces that line, if uniquely determined, to carry an equal-weight antipodal pair.

If \(\dim L=0\), the nodes lie on axes alone, impossible for 14 distinct nodes. If \(\dim L=1\), then either the pattern determines a unique line (isolate by a nonzero functional, then use the pure coordinate cubics on the basis axes, yielding full antipodality), or one coordinate plane plus four singleton axes contains all nodes, covered by fact 1. Hence assume dimension two.

## Identically vanishing tetrads

Suppose every polynomial \(p_{ij}p_{kl}-p_{ik}p_{jl}\), for distinct indices, vanishes identically on \(L\). Choose a genuine node pattern \(A\) of maximal coordinate support \(I\), of size \(k\), and a genuine independent pattern \(D\). If \(k\ge3\), normalize coordinates so \(A_{ij}=1\) for distinct \(i,j\in I\). Its other entries are zero. For an external index \(r\), linear coefficients of the tetrads on \(A+tD\), using three distinct internal indices, yield \(D_{ir}=D_{jr}\) for all internal indices \(i,j\). Any nonzero common value would force the genuine pattern \(D\) to have all coordinates in \(I\cup\{r\}\) nonzero, contrary to maximality. With two external indices \(r,s\), the linear coefficient comparing internal edge \(ij\) and external edge \(rs\) with the cross products is \(D_{rs}=0\). Thus the pencil is supported on \(I\).

For \(k=3\), the nodes lie in the internal three-space and three external axes, hence fact 1 gives a contradiction. For \(k=2\), the two genuine independent patterns each have only one edge; their union gives one three-space or two planes plus at least two singleton axes. Again fact 1 applies.

For \(k\ge4\), the linear tetrad coefficients within \(I\) give \(D_{ij}+D_{kl}=D_{ik}+D_{jl}=D_{il}+D_{jk}\). These identities imply \(D_{ij}=s_i+s_j\) (fix a reference index, then compare the pair sums not involving it). The quadratic coefficients give \((s_i-s_l)(s_k-s_j)=0\) for four distinct indices. Thus all but at most one of the \(s_i\) coincide: two disjoint pairs of unequal values would contradict the equality. Since \(A,D\) are independent, there is exactly one exceptional index. The pencil is spanned by the all-ones internal pattern and the exceptional vertex star. A nonzero pure star cannot be a genuine node pattern, since all its spokes nonzero imply nonzero products between leaves. If the leaf-leaf coefficient is nonzero, all leaf coordinates of a genuine pattern are equal. Therefore every non-axis node lies in one fixed two-plane consisting of the exceptional axis and the equal-leaf direction.

For each of the \(k-1\) leaves choose two distinct other leaves \(j,l\). The cubic \(x_i^3-x_ix_jx_l\) vanishes on that plane and every other axis, isolating leaf axis \(i\). The \(6-k\) external axes are isolated by their own pure cubics. Thus five axes carry equal-weight antipodal pairs, totaling ten nodes. The four residual plane nodes have vanishing cubic moment. Cubic tensors of up to four distinct projective lines in a two-plane are independent by the scaled Vandermonde matrix of their four degree-three monomials. Each line therefore carries an equal-weight antipodal pair. This makes the entire layer fully antipodal, already impossible. This exhausts the identically vanishing tetrads.

## A nonzero tetrad

A nonzero homogeneous quadratic on the projective pencil has at most two projective roots, so all genuine nonzero patterns lie on at most two projective pattern lines. Dimension two means both occur.

If both patterns have support at least three, fact 2 isolates each direction and yields an antipodal pair on each. Removing those contributions leaves the basis axes, whose pure cubic moments force antipodal pairing as well. This is already impossible. If both patterns are single edges, the direct block decomposition of fact 1 excludes them regardless of tetrads.

It remains to treat one single edge and one pattern of support at least three. By fact 2 the latter's unique unit direction \(v\) gives an equal-weight antipodal pair. Removing it leaves nodes in a coordinate two-plane and four singleton axes; the four pure cubics outside the plane force four more equal-weight antipodal pairs. These five distinct pairs account for ten nodes. The remaining four nodes in the plane span it, because the two selected basis directions of that plane are among the original nodes.

For an equal-weight pair, its two defect magnitudes agree. If the defects are equal (including both zero), comparison of kernel identities against any other node forces its axis orthogonal to that node: the difference is \(2(1-q)(63q+7)\) times the inner product. If they are nonzero opposite, summing the two kernel identities instead gives an absolute inner product
\[
s=\sqrt{\frac{-K(q)}{(63/2)(1-q)^2}}>0.
\]
Consequently the two kinds of pairs cannot coexist. Five equal-sign pairs would be mutually orthogonal with the remaining plane in a one-dimensional complement, impossible. All five must have opposite-sign nonzero defects. The within-pair overlap \(2q-1\) gives \(\rho^2=K(2q-1)\) and common weight \(w=1/(35+K(2q-1))\).

After removing the \(v\) pair, the residual covariance is \(C=cI-2wvv^T\), \(c=B/6\). It is positive definite because the remaining nodes include all six initial basis directions. The residual blocks (plane and singleton axes) are mutually orthogonal for \(C^{-1}\), by the same block factorization as in fact 1. By the rank-one inverse formula, for any two distinct singleton unit axes \(x,y\) we obtain
\[
x\cdot y=-\kappa(x\cdot v)(y\cdot v),\qquad
\kappa=\frac{2w}{c-2w}.
\]
All three absolute overlaps equal \(s\), implying \(s=\kappa s^2\) or \(\kappa s=1\).

But exact rational bounds prove otherwise. Squaring gives \(316227/10^5<\sqrt{10}<316228/10^5\) and hence \(0.21388<q<0.21389\). The polynomial K is increasing near q and decreasing near \(2q-1\). Therefore
\[
s^2<\frac{-K(0.21388)}{(63/2)(1-0.21389)^2}<0.17^2,\quad
w<\frac1{35+K(2(0.21389)-1)}<0.02645,
\quad B>\frac{34-25/(316227/10^5)}{70}>0.37277.
\]
The final rational inequality \(2(0.02645)(0.17)<0.37277/6-2(0.02645)\) proves \(\kappa s<1\), contradiction. All decimal numbers here are exact rationals. This finishes every possible evaluation-pencil branch, proving the theorem.

## Limits

No positive 37-term formula with two or more zero defects exists. Positive forms with zero or one zero defect remain open, and this theorem does not handle signed formulas or limiting ordinary real rank-37 sequences. It is not a determination of Omega or any bounty problem.
