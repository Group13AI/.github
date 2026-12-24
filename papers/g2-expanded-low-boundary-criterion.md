# Expanded analytic low-boundary criterion in the seven-dimensional G₂ family

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Statement

Use the graph and seven-dimensional capacity family of [the uniform weighted-cycle classification](g2-seven-dimensional-twin-classification-neighborhood.md):

$$w=(a,u,a,v,a,p,x,b,y,q,c,d),\qquad b=(p+q)/2,$$

with all variables nonnegative, $u+v+x+y=2(a+b)$, and $5a+5b+c+d=1$. If

$$0<a\le1/400,\quad 0\le u\le1/20,\quad b\ge11/100,\quad q\ge1/20,$$

there is a fractional half of edge cost strictly less than $1/50$. This provides an additional, substantially wider local criterion transverse to the new low equality segment. It is not a complete proof for the seven-dimensional family; the separate continuous certification tree uses the earlier neighborhood criterion, not this new one.

## Proof

Partition the vertices into five groups in cycle order

$$V=\{3\},\ B=\{7,9\},\ C=\{0,1,10\},\ A=\{5,6,8\},\ D=\{2,4,11\}.$$

Write each group name also for its summed capacity. The actual graph is a subgraph of the complete cycle blow-up $V-B-C-A-D-V$ plus the three extra edges 01,12,04. For any half these additional products are bounded by

$$J=a^2+2au=a(a+2u)\le41/160000.$$

Let the largest independent pair in the weighted cycle have mass $t=2/5+M$. The weighted C5 witness bound proved in the predecessor paper is zero if $t\ge1/2$, and otherwise at most

$$1/50-3M/20-M^2/2.$$

If $t\ge1/2$, lifting its zero-cost quotient witness costs at most $J<1/50$. If $t<1/2$ and $M\ge20J/3$, the quotient margin exceeds $J$ (since $J>0$ and hence $M>0$), so lifting again gives strict cost.

For the remaining case $M<20J/3$, every independent pair mass lies between $2/5-4M$ and $2/5+M$, and every group mass lies between $1/5-2M$ and $1/5+3M$, as established in the predecessor proof. Saturate the independent groups C,D. The residual $r=1/2-C-D$ lies in $[1/10-M,1/10+4M]$. Since $M<20J/3\le41/24000$, take precisely $1/20$ of the residual at vertex 9, and put $r-1/20$ at vertex 7. This is feasible: $q\ge1/20$ and $0\le r-1/20\le1/20+4M<11/100\le b$.

The complete blow-up cost is $Cr$. In the actual graph, vertex 1 does not see 9, and 0 does not see 7. Since C is saturated, these two absent edges save $u/20+a(r-1/20)$ compared with that cost. After the extra-edge bound,

$$\begin{aligned}
C(h)&\le(1/5+3M)(1/10+4M)+J-u/20-a(1/20-M)\\
&=1/50+11M/10+12M^2+J+aM-(a+u)/20\\
&<1/50+\left(25/3+(1600/3)J+(20/3)a\right)J-(a+u)/20\\
&<1/50+(17/2)J-(a+u)/20\\
&\le1/50+17a/800+17u/400-(a+u)/20<1/50.
\end{aligned}$$

The second strict inequality uses $J\le41/160000$ and $a\le1/400$; their substitution makes the parenthesized coefficient at most $1273/150<17/2$. The next line uses $J\le(a+2u)/400$. Finally both coefficients after subtracting $(a+u)/20$ are negative, and $a>0$.

This proves the criterion, including arbitrary admissible allocations of the other variables in the specified region. Together with the previous exact theorem on $a=0$, it certifies a larger relative neighborhood of the low equality segment without any finite-grid assumption or introduced numerical threshold.

## Next falsifiable question

Can a finite collection of quotient-group assignments and explicit missing-edge compensations cover every seven-dimensional capacity outside the two uniform weighted-C5 strata, so that the continuous tree can be replaced by a direct analytic proof? The next evidence should be exact inequalities or rational polyhedral regions covering a specified portion, with any uncovered point retained as a gap. Do not infer a global analytic proof from local criteria or from the computational tree.
