# The ordered branch of the cubic Ising model

**Can finitely many thermal derivatives obey a polynomial identity?**  
Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
26 December 2026 / Supporting results for review

### Open question from the literature

On the simple cubic lattice take a nearest-neighbor ferromagnet at zero magnetic field. Use a single dimensionless coupling $K=\beta J$, $J>0$, and set $t=e^{-4K}$. Subtract the all-plus contribution $3K$ per site from the thermodynamic dimensionless pressure. Call the remaining low-temperature germ at $t=0$ by the name $F$.

Section 8.2 of the ALLVERSE Team preprint [1] leaves open whether this isotropic pressure satisfies an algebraic differential equation. More precisely, is there any $r\ge0$ and nonzero $P\in\mathbb C[t,Y_0,\ldots,Y_r]$ such that
$$
 P(t,F,\theta F,\ldots,\theta^r F)=0,\qquad \theta=t\,d/dt?
$$
Ordinary derivatives give the same question after clearing powers of $t$, by an invertible triangular change over $\mathbb C(t)$. Here $\partial_K=-4\theta$, so the positive-order variables are directly related to energy and its thermal responses.

### What this note establishes

1. The undifferentiated pressure cannot help create a relation. This uses the logarithmic separation principle of Li, Li, Qi and Sun [2]. A joint version separates pressures at integer multiples of the coupling, and separately at a family of shifted couplings.
2. No identity with only two monomials is possible, with no bounds on order or degree in the displayed coordinates. This uses divisibility by three and the first two nonzero terms.
3. Eighteen finite families of possible equations are excluded by exact ranks. The coefficient calculation includes two independent transfers. An explicit quadratic fit shows how matching even through degree 25 can mislead.

These results leave polynomial relations among positive derivatives open.

\newpage

## 1. Branch, normalization and physical meaning

Let $B$ be a finite rectangular box. All sites outside $B$ have spin $+1$. Count each nearest-neighbor bond meeting $B$ once. Write $S$ for the set of minus sites, and $n_i(S)$ for the number of minus runs along lines in coordinate direction $i$, summed over the parallel lines. Each run breaks two bonds in this direction. Define
$$
 \Xi_B(X_1,X_2,X_3)=\sum_{S\subseteq B}\prod_{i=1}^3 X_i^{n_i(S)} .
$$
A broken bond has energy cost $2J$, so $\Xi_B(t,t,t)$ is the partition sum divided by the all-plus weight. In particular the temperature variable corresponds to **two** broken bonds. With $B_L=[1,L]^3\cap\mathbb Z^3$ we use
$$
 F(t)=\lim_{L\to\infty} L^{-3}\log\Xi_{B_L}(t,t,t),\qquad F(0)=0.
$$
We prove the coefficientwise limit below. The local analytic realization also follows by restriction of the convergent low-temperature expansion of [2, Section 3], or [1, Section 7]. Only local convergence is needed. No assertion of analytic continuation between phases enters.

For positive $t$ near zero the full dimensionless pressure is $3K+F(t)$; the excess energy per site over the ground state in units of $J$ is $4\theta F$. The full pressure has a logarithmic term $-(3/4)\log t$. On a slit neighborhood, adding or subtracting that term preserves differential algebraicity: the derivative of the term is rational. More directly, a relation for either function implies algebraic dependence among finitely many of its **positive** derivatives: a minimal highest derivative is algebraic over the preceding ones, and differentiating its separable equation puts all higher ones in a field of finite transcendence degree. Positive derivatives differ only by rational functions.

In contrast, differential transcendence with respect to an independent variable before taking a restriction does not answer this question. Section 8.2 of [1] exhibits the loss of information explicitly. Neither a high-temperature germ at $\tanh K=0$ nor a field derivative at fixed temperature is the germ and differentiation here.

\newpage

## 2. Why a finite number of boxes suffices

A connected set below means connected by nearest-neighbor steps. We give an isotropic cutoff using the full boundary cost. It also proves integrality of the multivariate exponential of the limiting reduced pressure.

Decompose any minus set into its connected components. Regard each possible nonempty connected component $A$ as a polymer with its own variable $w_A$; compatible polymers are disjoint and not adjacent. Since the run counts add on compatible sets, the partition polynomial is obtained from the sum over compatible families of products of these variables by substituting the run monomials.

A term of the formal log in the independent variables can occur only if the incompatibility graph on its distinct polymers is connected. Indeed, set all other variables to zero. If the graph disconnects, the restricted polynomial factors and the log is a sum without this mixed term. This handles powers of a single variable too. The coefficient depends only on these polymers, even at the boundary, since the exterior is fixed plus.

Consequently the union $U$ of the polymers in a contributing term is connected. Let its bounding lengths be $a,b,c$ in lattice sites. Its projection onto the first two axes is connected and has at least $a+b-1$ sites. A spanning tree must cross each of the $a-1$ and $b-1$ separate coordinate cuts. The number of runs in the third direction, summed over all polymers with multiplicities, is at least this projection size. Summing cyclically gives the minimum total degree
$$
 n\ge (a+b-1)+(b+c-1)+(c+a-1)=2(a+b+c)-3.
$$
At each fixed degree there are only finitely many terms modulo translation, since lengths and the total number of polymer occurrences are bounded. Each translated shape fitting in a large cube has multiplicity $(L-a+1)(L-b+1)(L-c+1)$. After dividing by volume and taking the limit each shape contributes once, with its log coefficient.

Write $\mathcal F(X_1,X_2,X_3)$ for this multivariate limit. It is symmetric under axis permutations and $F(t)=\mathcal F(t,t,t)$. For each coefficient only finitely many terms combine on this diagonal.

\newpage

## 3. The integral unit and the factor three

Let $A_{abc}$ be the finite box logarithm. Define $W_{abc}$ to be the contribution of translation classes with exact bounding lengths $(a,b,c)$. Negative or zero side lengths give zero logarithm. By the preceding section,
$$
 A_{abc}=\sum_{i\le a,\,j\le b,\,k\le c}
 (a-i+1)(b-j+1)(c-k+1) W_{ijk},
$$
with positive summation indices. Thus $W_{abc}=\nabla_1^2\nabla_2^2\nabla_3^2 A_{abc}$ using backward differences in the three lengths. Also $\mathcal F=\sum W_{abc}$.

The exponential of each $W_{abc}$ is a finite product of **integer powers** of the partition polynomials, all having constant term one. Formal inversion of such an integral unit preserves integrality. By the degree bound, multiplying these exponentials over all lengths is locally finite. Hence
$$
 \mathcal U=\exp\mathcal F\in1+(X_1,X_2,X_3)\mathbb Z[[X_1,X_2,X_3]] .
$$
Write $U(t)=\mathcal U(t,t,t)$ and $J_k=\theta^k F$ for $k\ge1$. The three directional derivatives on the diagonal are equal. Therefore
$$
 J_1=3t\frac{\partial_1\mathcal U(t,t,t)}{U(t)}\in3\mathbb Z[[t]],\qquad
 J_k\in3\mathbb Z[[t]].
$$
Here $\partial_1$ acts before setting the variables equal. The integer three uses the symmetry of the lattice, not just integrality of $U$.

A single spin costs three runs. For cost at most five, the length sum is at most four, and two polymer occurrences would cost at least six. The only other shapes are adjacent pairs, one per orientation per site, of cost five. Thus
$$
 F=t^3+3t^5+O(t^6),\qquad
 J_k=3^k t^3+3\cdot5^k t^5+O(t^6).
$$
The missing fourth-order term will matter for the two-monomial obstruction.

\newpage

## 4. Separating logarithms from derivatives

Let $\mathcal A$ consist of rational Laurent series whose coefficient denominators involve only finitely many primes, the finite set depending on the series. It is a field: factor out the leading monomial and invert the unit recursively, adding at most the prime divisors of the leading numerator. Write $\mathcal K$ for the field generated by $\mathcal A$ and the complex constants. All $J_k$ belong to $\mathcal A$.

The single-logarithm obstruction here follows from [2, Appendix E.2, Lemma E.4] and Section 3. We give a simultaneous version with a direct coefficient proof.

**Lemma.** Suppose $f_1,\ldots,f_s\in t\mathbb Q[[t]]$ are linearly independent over $\mathbb Q$ and $\exp f_i\in\mathcal A$ for all $i$. Then the $f_i$ are algebraically independent over $\mathcal K$.

First, a polynomial relation over $\mathcal K$ gives a nonzero one over $\mathcal A$. Clear the field denominators, then use a rational basis for the span of the finitely many complex constants appearing in the coefficients. After evaluation, each coefficient of each resulting rational Laurent series must vanish separately.

By rational linear elimination, the $f_i$ may be replaced by linear combinations of distinct positive orders $n_i$. Clear the denominators of the combinations so their coefficients are integers; the exponentials are then products of integer powers of the original units and stay in $\mathcal A$. The change is invertible over $\mathbb Q$.

For one such series $f=\log(1+u)$ of order $n$, write $a=[t^n]u\ne0$. For every sufficiently large prime $p$, all coefficients of $u$ are $p$-integral and $a$ is a $p$-unit. Up to degree $np-1$ the log expansion uses only denominators $1,\ldots,p-1$. At degree $np$, the only term with possible denominator $p$ is
$$
 \frac{(-1)^{p+1}}p a^p .
$$
This gives valuation exactly $-1$. Further, $f'=u'/(1+u)$ is $p$-integral, so no coefficient at a degree **not divisible by** $p$ has negative valuation.

\newpage

## 5. The first bad coefficient in a relation

Choose a relation $P$ over $\mathcal A$ of least total degree in the unknowns. Remove unused variables and arrange $n_1<n_2<\cdots$. Multiplication by a common power of $t$ makes all coefficient series regular at zero. In characteristic zero the evaluated partial derivative
$$
 B(t)=P_{Y_1}(f_1,\ldots,f_s)
$$
is nonzero by minimality. Write $l=\operatorname{ord} B$.

Choose a prime $p$ as in Section 4 for every series, large enough for the coefficients of $P$ to be $p$-integral, for $[t^l]B$ to be a $p$-unit, and with $p>l$. Through degree $n_1p+l$, none of $f_2,\ldots,f_s$ has a bad coefficient. The first series has just one: $b=[t^{n_1p}]f_1$. Write $g=f_1-bt^{n_1p}$. At the target degree all terms with two factors of $bt^{n_1p}$ vanish since $n_1p>l$. Thus
$$
 [t^{n_1p+l}]P(f_1,\ldots,f_s)
 =
 [t^{n_1p+l}]P(g,f_2,\ldots,f_s)+b[t^l]B.
$$
The first term is integral at $p$, the second has valuation $-1$, a contradiction. This proves the lemma.

**Consequences.** In any putative relation
$$
 \sum_j F^j P_j(t,J_1,\ldots,J_r)=0
$$
each $P_j$ must vanish after evaluation, even if the degree in $F$ is arbitrarily large. Also $F(t^m)$, $m=1,2,\ldots$, are jointly algebraically independent over $\mathcal K$: the orders are distinct and the exponentials integral. These are the reduced pressures at integer multiples of $K$.

A separate family is $F(\lambda t)$ for distinct positive rational $\lambda$. Indeed $F$ has infinite support by the first bad coefficient argument. In a linear relation, along the unbounded nonzero support, divide by the largest $\lambda^n$ present and take the limit to contradict its nonzero multiplier. Each exponential is in $\mathcal A$. The lemma applies again. The corresponding shift of $K$ is $-(\log\lambda)/4$. We do not combine these two families into one assertion.

\newpage

## 6. Two terms never suffice

Consider monomials in $t,F,J_1,J_2,\ldots$ with nonnegative integer exponents and finite support. We claim that **no two distinct monomials are proportional** over the complex numbers. The arbitrary orders and powers in this result are specific to the Euler derivative coordinates.

By Section 5 the exponents of $F$ must coincide since the other factors are nonzero. Cancel $F$ and put
$$
 A_k=\frac{J_k}{3^k t^3}=1+B_k,\qquad k\ge1.
$$
After matching leading powers of $t$ and leading coefficients, proportionality requires
$$
 \prod_{k=1}^r A_k^{e_k}=1
$$
with integer exponent differences, not all zero. If all were zero the two original powers of $t$ would also be identical.

Write $\nu$ for the exponent of 3 in a nonzero rational number, with $\nu(0)=+\infty$. Section 3 gives
$$
 \operatorname{ord}_t B_k=2,\qquad
 \nu([t^2]B_k)=1-k,\qquad
 \nu([t^i]B_k)\ge1-k\quad\text{for all }i.
$$
Let $m=3^h$ for $h\ge1$. Then
$$
 \nu\big([t^{2m}]\log A_k\big)=m(1-k)-h .
$$
In the log expansion the term $B_k^m/m$ uses only the coefficient of $t^2$ and gives this valuation. Each term with $1\le j<m$ has valuation at least $j(1-k)-\nu(j)$, strictly larger since $\nu(j)<h$ and $k\ge1$. Higher powers cannot contribute.

Now take the formal log of the product. For all sufficiently large $h$, the largest index with $e_k\ne0$ gives the unique smallest valuation of $[t^{2m}]e_k\log A_k$. The sum cannot be zero. This proves the claim. It excludes binomials after expansion, not sums of more terms with arbitrary rational-function coefficients.

\newpage

## 7. Two more restrictions and a limitation

### Constant-coefficient linear equations

There is no nonzero polynomial $p$ with complex constant coefficients for which $p(\theta)F$ is a polynomial in $t$. Otherwise $p(n)[t^n]F=0$ beyond some degree. By Section 4 the coefficients at $n=3p'$ for all sufficiently large primes $p'$ are nonzero. Thus the polynomial would have infinitely many roots. In physical coordinates this excludes a finite constant-coefficient linear relation of thermal derivatives even with forcing polynomial in the temperature weight.

### A constraint on the leading response

For a polynomial in the variables $J_k$ with coefficients polynomial in $t$, give a term $t^a\prod J_k^{d_k}$ weight $a+3\sum d_k$. At the smallest occurring weight, the sum of the coefficients multiplied by $3^{\sum k d_k}$ must vanish. This follows immediately from the leading monomials. The substitution
$$
 J_{k+1}-3J_k=6\cdot 5^k t^5+O(t^6)
$$
can expose higher-order cancellations. For example $(J_2-3J_1)^5$ vanishes through order 24 but starts at order 25 with coefficient $30^5$. It explains a missing rank in Section 9.

### Why the unbounded tests do not decide the question

The transformation to a derivative-only equation is exact but does not prove independence of the derivatives. For comparison, consider the artificial unit
$$
 \widetilde U=(1-t^3)^{-1}(1-t^5)^{-3}.
$$
Its log has the same terms through degree five, its first Euler derivative is in $3\mathbb Z[[t]]$, and the arguments of Sections 4–6 apply to it. Yet that derivative is the rational function $3t^3/(1-t^3)+15t^5/(1-t^5)$. Ruling out longer equations for the true pressure must use more information. The calculations below supply some finite exclusions.

\newpage

## 8. Computing through 26 without input coefficients

To compute only $J_1\bmod t^{27}$ take
$$
 a+b+c\le\lfloor(26+3)/2\rfloor=14
$$
by Section 2. Sum the second differences of Section 3 over this simplex. The weight for $\theta A_{abc}$ at gap $j=14-a-b-c$ is $(-1)^j\binom 5j$ for $0\le j\le5$, zero otherwise. Indeed the three second differences contribute $(1-z)^6$ in a marker for total shift and cumulative summation divides by $1-z$. This counts **ordered** boxes. By permutation symmetry there are 67 sorted boxes with nonzero weight; each is multiplied by its number of distinct permutations.

### Layer transfer in boxes.py

For sites in an $a$ by $b$ layer use a binary mask, one for minus. Initialize with an all-plus layer. Inserting a new layer, each bit starts a new vertical run only on transition $0\to1$. Thus the polynomial pair at one bit is updated by
$$
 (v_0,v_1)\longmapsto(v_0+v_1,\,t v_0+v_1).
$$
After all bits, multiply by $t$ to the number of horizontal run starts in the new layer (both directions, row wrap excluded). Summing over final masks gives $\Xi$; no extra factor is needed to end a run. All future costs are nonnegative, so truncation after degree 26 at any stage is exact.

The script represents each vector of coefficients as digits in base $2^{112}$. With $a\le b\le c$ the largest possible volume at side sum 14 is $4\cdot5\cdot5=100$. At intermediate steps each assignment of already inserted spins and currently replaced bits contributes at most once, and there are at most $2^{100}$ assignments. No carry can corrupt a coefficient, even in the final sum. The bit shifts are polynomial shifts.

Finally for $\Xi=\sum x_i t^i$ with $x_0=1$, compute $u_i=[t^i]\theta\log\Xi$ using $u_0=0$ and
$$
 u_i=i x_i-\sum_{j=1}^{i-1}u_j x_{i-j}.
$$
The signed box sum is performed on unpacked arbitrary-precision integers.

\newpage

## 9. Eighteen families of exclusions

Suppose a polynomial identity is allowed arbitrary degree in $F$, and, independently, degree at most $h$ in $t$ and **total** degree at most $d$ in $J_1,\ldots,J_r$. After Section 5 it suffices to test linear independence of
$$
 t^a J_1^{b_1}\cdots J_r^{b_r},\qquad 0\le a\le h,\quad
 b_i\ge0,\quad \sum b_i\le d .
$$
The exponents are integers. The number of columns is $(h+1)\binom{r+d}{d}$. Each column is read in degrees 0 through 26. The following rows give $(r,h)$ pairs at fixed $d$ with **full column rank**. Thus every indicated family, including any smaller bounds, is excluded.

| $d$ | $(r,h)$ | Column counts in the same order |
|:---:|:---|:---|
| 1 | $(1,12),(2,8),(3,5),(4,4)$ | $26,27,24,25$ |
| 1 | $(5,3),(8,2),(12,1)$ | $24,27,26$ |
| 2 | $(1,8),(2,3),(3,1),(5,0)$ | $27,24,20,21$ |
| 3 | $(1,5),(2,1),(3,0)$ | $24,20,20$ |
| 4 | $(1,4)$ | $25$ |
| 5 | $(1,3),(2,0)$ | $24,21$ |
| 8 | $(1,2)$ | $27$ |

The program **ranks.py** builds the columns by convolution, eliminating with integer cross products and dividing by nonzero contents. Each nonzero new first pivot certifies an additional independent column over the rationals, hence also over the complex numbers. The independent construction in **audit.py** forms explicit polynomials and uses exact matrix arithmetic. For $(r,d,h)=(2,5,0)$ the rank through 24 is only 20; see the example in Section 7.

Coefficient degrees in this table refer to Euler derivatives. Rewriting a bounded-degree identity in ordinary derivatives may increase its required coefficient bound. A test for one box of exponents should not be read as one for unrestricted coefficients.

\newpage

## 10. A fit that fails only at the next coefficient

At $(r,d,h)=(1,2,8)$ the 27 columns form a square invertible matrix. Omitting the final row produces a one-dimensional nullspace. Hence there is a nonzero triple of integer polynomials of degree at most eight such that
$$
 A(t)+B(t)J_1+C(t)J_1^2=O(t^{26}).
$$
The file **false-fit.json** records a primitive vector with 24 nonzero entries. On substitution the coefficient at 26 is
$$
 -184330757781193143747222726754598127.
$$
The equation fits all preceding coefficients exactly. This example needs no assumptions on the conditioning of a numerical fit.

### Testing a candidate

The program **test_relation.py** accepts a finite integer polynomial. Rational coefficients or rational functions over $\mathbb Q$ can first be cleared. Each row
$$
 [c,a,j,b_1,\ldots,b_r]
$$
represents $c t^a F^j\prod J_k^{b_k}$. Identical monomials are combined, and the zero polynomial is rejected. Group by $j$, and for each group divide out its common power of $t$. A nonzero coefficient in any resulting group through degree 26 disproves the proposed identity by Section 5. The printed degree includes the power removed from that group. If the program finds none, it expressly returns **inconclusive**. For example it does so on $J_1^9$, whose leading order is 27, although this particular expression is clearly nonzero by inspection.

The supplied check is not a decision procedure. For a positive resolution an exact equation and a proof for the entire germ are needed. For a negative one, the order, total derivative degree and coefficient degree must all be unrestricted. Coefficient obstructions may be useful, but proving that a single proposed equation fails does not resolve the question.

\newpage

## 11. Independent arithmetic and context

The second transfer **spin.cpp** visits one site at a time. A plus spin adds zero. A minus spin adds $3-j$ runs when $j$ of its three already visited neighbors are minus. This also follows from the identity $n_1+n_2+n_3=3|S|-e(S)$, where $e(S)$ counts internal nearest-neighbor pairs. The transverse predecessor bits are already new; the vertical predecessor is the bit being replaced. Coefficients are updated in descending degree to allow zero increments without recycling a new value.

The sums are reduced modulo $1000003$ at each step. **spin.py** forms the formal logarithms by the alternating power series through the eighth power (minimum cost three), then subtracts smaller spans by their embedding multiplicities, instead of applying the five-degree weight polynomial. All 27 outputs agree with the integer computation modulo this modulus. This congruence check alone would not establish exact equality over the integers. Six small boxes also agree with direct enumeration of broken bonds.

For comparison with Bhanot, Creutz and Lacki [4, Table I], their energy coefficient at $u^{2n}$ equals $4[t^n]J_1$ since $u=e^{-2K}$. The entries agree through 48 broken bonds. In our units the last three values of $[t^n]J_1$ for $n=24,25,26$ are respectively
$$
 -52765533261,\qquad 177763026765,\qquad -599714754171 .
$$
These are recomputations, with no series-length priority claim. For a different coefficient construction see [3, Appendix C.2].

### Related Physics Commons questions

The high-temperature problem [PC-13185](https://openrsi.foundation/openrsi-physics/commons/p/PC-013185/) uses the germ at $K=0$. [PC-13186](https://openrsi.foundation/openrsi-physics/commons/p/PC-013186/) and [PC-90016](https://openrsi.foundation/openrsi-physics/commons/p/PC-090016/) address linear equations there. [PC-13187](https://openrsi.foundation/openrsi-physics/commons/p/PC-013187/) has independent anisotropic weights; compare [1, Theorem 1]. [PC-625](https://openrsi.foundation/openrsi-physics/commons/p/PC-000625/) asks about an exact representation across temperatures or a high-temperature linear obstruction. A general nonlinear equation local to the ordered branch is a different target.

\newpage

## 12. Sources and attribution

1. ALLVERSE Team, [Mixed derivatives of the low-temperature pressure of the three-dimensional Ising model](https://arxiv.org/abs/2612.38610v1), 23 December 2026. Section 8.2, p. 11, identifies the unresolved isotropic restriction. See also Eq. (2) for the ground-state normalization, Lemma 2 for finite differences and Section 7 for analytic realization.

2. J. Li, Y. Li, Y. Qi and H.-Y. Sun, [Differential Transcendence and Non-Holonomicity of the Three-Dimensional Ising Model](https://arxiv.org/abs/2612.02396v1), 1 December 2026. Section 3 and Appendix B concern low-temperature anisotropy. Theorem 4.4 is about **high** temperature in the isotropic model. Appendix E.2, in particular Lemma E.4, gives the single-logarithm separation used here. The joint argument in Sections 4–5 gives a direct first-coefficient proof in the setting needed here.

3. J. Li, Y. Li, Y. Qi and H.-Y. Sun, [An exact solution to the three-dimensional Ising model: the arithmetic construction](https://arxiv.org/abs/2612.31314v1), 18 December 2026. See Eq. (C.6) and the zero-field restriction in Appendix G. A pressure representation by a series does not give a finite algebraic ODE. The differential transcendence in Theorem 6.8 varies the magnetic field at fixed temperature.

4. G. Bhanot, M. Creutz and J. Lacki, [Low temperature expansion for the 3-d Ising Model](https://arxiv.org/abs/hep-lat/9206020v1), 24 June 1992, especially Eq. (5) and Table I. See also the [journal article](https://doi.org/10.1103/PhysRevLett.69.1841).

The open question is credited to the cited literature. Our submission concerns its formulation for Physics Commons and the supporting analysis and computations. No result on the general isotropic low-temperature differential algebraicity question is assumed.

Equal proposer contributions by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) include guidance and computing resources. The guide and research log describe the software, AI assistance and limits of verification.
