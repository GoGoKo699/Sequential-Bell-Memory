# Passing only a qubit

Under the [model assumptions](model.md), let $`\Delta_2(K)`$ be the supremum of the weakest CHSH excess over strategies passing just a qubit. For every $`K\ge1`$,

```math
2^{1-3\cdot 2^K}\le\Delta_2(K)
\le 2^{1-2^{K-43}}.
```

The constants are loose. The bounds establish $`\log(1/\Delta_2(K))=\Theta(2^K)`$ even when each observer can change the measurement axes and the output state arbitrarily.

The proof tracks two features of the correlations. Their area shrinks by a constant factor per violation. Once the area is small, damage to one fixed direction must grow by repeated squaring after rescaling. The delicate case is a thin ellipse whose long axis is tilted relative to the fixed direction. We bound how long that tilt can keep producing violations.

## What one observer can preserve

Write $`\sigma_w=w\cdot\boldsymbol{\sigma}`$ for a Pauli vector. At a given observer, suppress the observer index. The two effects of setting $`y`$ have difference

```math
B_y=\beta_y I+\sigma_{b_y},
\qquad |\beta_y|+|b_y|\le1.
```

Let $`\Lambda_y`$ be its channel after forgetting the outcome, and $`M_y`$ its linear Bloch part. Thus $`\Lambda_y(\sigma_w)=\sigma_{M_yw}`$ even for a nonunital channel. For every unit vector $`w`$,

```math
|M_yw|^2\le1-|b_y\times w|^2.
```

To prove this, take a unit vector $`n`$ along the projection of $`b_y`$ onto $`w^\perp`$, choosing any unit vector there if the projection vanishes. Let $`|+\rangle,|-\rangle`$ be the eigenstates of $`\sigma_n`$. For outcome $`a`$, denote its completely positive map by $`\mathcal I_a`$, its Kraus operators by $`L_{ak}`$, and its probabilities on the two eigenstates by $`p_a^\pm`$. The trace norm of a rank-one matrix is the product of its vector norms. Hence

```math
\begin{aligned}
&\|\mathcal I_a(|+\rangle\langle-|)\|_1\\
&\le\sum_k\|L_{ak}|+\rangle\|
               \,\|L_{ak}|-\rangle\|\\
&\le\sqrt{p_a^+p_a^-}.
\end{aligned}
```

In this basis $`\sigma_w`$ has only off-diagonal entries, both of modulus one. Summing over both entries and all outcomes gives

```math
\begin{aligned}
|M_yw|&=\tfrac12\|\Lambda_y(\sigma_w)\|_1\\
&\le F:=\sum_a\sqrt{p_a^+p_a^-}.
\end{aligned}
```

The total variation distance $`V`$ between the two outcome distributions is $`|b_y\cdot n|=|b_y\times w|`$, since the bias cancels. Factoring each probability difference as a difference of squares and applying Cauchy–Schwarz yields $`2V\le\sqrt{(2-2F)(2+2F)}`$. This proves the bound for arbitrary instruments.

The next observer receives the average over both settings. With $`M=(M_0+M_1)/2`$, convexity of squared norm gives

```math
1-|Mw|^2\ge\tfrac12\sum_{y=0}^1
 |b_y\times w|^2. \quad\text{(1)}
```

In particular all these matrices are contractions.

## Shrinking the correlation area

Assume all $`K`$ scores exceed 2. Use the [Alice bisectors and Bell transpose](model.md) so that $`c\ge s>0`$, $`c^2+s^2=1`$. Commuting Alice observables cannot violate CHSH, since their joint measurement supplies a classical variable for both Alice settings.

The real $`3\times2`$ map $`T_j`$ takes the initial orthonormal pair $`z,x`$ through the preceding averaged channels. Initially it is an isometry. Write $`T=T_j`$ and use primes for the next observer, so $`T'=MT`$. In particular $`T`$ is a contraction. The score is

```math
S_j/2=c\,b_0\cdot Tz+s\,b_1\cdot Tx.
\quad\text{(2)}
```

Alice’s noncommuting projective qubit observables are traceless. On the Bell pair their transposes enter the preceding channels as traceless operators, so channel translations drop out. The outputs are still traceless, so the measurement biases drop out too.

Write $`h\ge\ell`$ for the singular values of $`T`$ and $`p=|Tz|`$. A rank-one map with right unit vector $`u`$ gives at most $`h(c|u_z|+s|u_x|)\le1`$ in (2). Consequently $`\ell>0`$. Also

```math
\begin{aligned}
h&\ge1/\sqrt2,\\
\max_y|b_y|&\ge1/\sqrt2,\\
p&\ge\sqrt2-1.
\end{aligned}
```

Indeed (2) is at most $`(c+s)h\max_y|b_y|`$ and at most $`cp+s`$. For the last inequality use $`(1-s)/c=c/(1+s)`$ and $`s\le1/\sqrt2`$.

In the image plane of $`T`$, take a unit vector perpendicular to the longer of $`b_0,b_1`$. That setting contracts it to length at most $`1/\sqrt2`$ and the other to length at most one. Thus $`M`$ contracts this vector to length at most

```math
\rho=(1+1/\sqrt2)/2.
```

Complete it to an orthonormal basis of the plane. The area of the parallelogram after $`M`$ is at most the product of the two output lengths, hence at most $`\rho`$. The area of the two columns of $`T`$ is $`h\ell`$, so $`h'\ell'\le\rho h\ell`$. Iterating from area one gives

```math
\ell_j\le\sqrt2\,\rho^{j-1}\le1/250,
\quad\text{(3)}
```

for $`j\ge39`$, where $`1.415(0.854)^{38}\lt1/250`$ suffices.

## Growth once the fixed direction is damaged

Define $`e=1-p^2`$. This quantity cannot decrease. Let $`w=Tz/p`$. The component of $`Tx`$ along $`w`$ has magnitude at most $`\sqrt e`$, because $`|T^\top w|^2\le1`$. Its perpendicular component has length $`h\ell/p`$ by the area formula.

Suppose $`e\ge4s^2`$. Even perfect use of the parallel components leaves a deficit

```math
\begin{aligned}
&1-cp-s\sqrt e\\
&=\tfrac12\big[(c-p)^2+(s-\sqrt e)^2\big]\\
&\ge e/8.
\end{aligned}
```

To exceed one in (2) the perpendicular contribution must cover this deficit. Thus $`|b_1\times w|\ge pe/(8s\ell)`$, using $`h\le1`$. Applying (1) to the fixed direction,

```math
\begin{aligned}
e'&=e+p^2(1-|Mw|^2)\\
&\ge\frac{p^4e^2}{128s^2\ell^2}.
\end{aligned}
```

For $`j\ge39`$ we have $`p>2/5`$ and (3), so $`p^4/(128\ell^2)>1`$. We have proved the implication

```math
e\ge4s^2\quad\Longrightarrow\quad
\frac{e'}{s^2}\ge\left(\frac e{s^2}\right)^2.
\quad\text{(4)}
```

The hypothesis matters. When $`\sqrt e`$ is close to $`s`$, the parallel components alone can come arbitrarily close to one.

## Controlling a rotating long axis

Consider a step $`j\ge39`$ with $`e,e'\le4s^2`$. Take right singular vectors $`u,v`$ and corresponding left vectors $`f,g`$ of $`T`$, with $`Tu=hf`$ and $`Tv=\ell g`$. Set

```math
\begin{aligned}
a&=|u_z|=|v_x|,\\
b&=|u_x|=|v_z|,\\
d&=1-h^2,\\
t&=\max_y |b_y\times f|,\quad r=t/s,\\
m_y&=|b_y\cdot f|,\\
q^2&=\max_y(1-m_y^2).
\end{aligned}
```

Here $`q\ge0`$. The quantity $`t`$ measures how strongly Bob probes transverse directions. The quantity $`q`$ bounds what can survive there. Indeed $`|b_y\times g|\ge m_y`$ for each setting. The single-setting bound gives $`|M_yg|\le q`$, so testing the old short direction in the minimum defining $`\ell'`$ gives

```math
\ell'\le |T'v|\le\ell q. \quad\text{(5)}
```

**Loss allowing for rotation.** Let $`D=I-M^\top M`$, so $`0\le D\le I`$. Equation (1) gives $`f^\top Df\ge t^2/2`$. To bound the new long axis, take *any* unit input $`\xi=A u+B v`$. Then

```math
\begin{aligned}
&h^2-|T'\xi|^2\\
 &= (h^2-\ell^2)B^2\\
 &\quad+\|D^{1/2}(Ahf+B\ell g)\|^2\\
 &\ge(h^2-2\ell^2)B^2+A^2h^2t^2/4\\
 &\ge t^2/8.
\end{aligned}
```

For the first inequality use $`\|X+Y\|^2\ge\|X\|^2/2-\|Y\|^2`$. For the last, $`h^2\ge1/2`$, $`\ell\le1/250`$ and $`t\le1`$. Minimizing over $`\xi`$ now gives

```math
d'\ge d+t^2/8.
\quad\text{(6)}
```

Since $`d'\le e'\le4s^2`$, this implies $`r\le\sqrt{32}`$ even if the new maximizing direction changes.

**Cost of a violation.** The identity $`e=d+(h^2-\ell^2)b^2`$ implies $`b\le3s`$, since $`h^2-\ell^2\ge4/9`$. Also $`p\le a+\ell`$ gives $`a\ge1/5`$. Resolving (2) along $`f,g`$ gives

```math
\begin{aligned}
&1\lt S_j/2\\
 &\le h(ca m_0+sb m_1)\\
 &\quad+\ell t(cb+sa)\\
 &\le h(ca m_0+sb m_1)+4s^2\ell r.
\end{aligned}
```

If $`b\lt s/2`$, then $`1-ca-sb\ge(s-b)^2/2\ge s^2/8`$. This contradicts the last display since $`4\sqrt{32}/250\lt1/8`$. Hence $`b\ge s/2`$.

Both weights $`hca`$ and $`hsb`$ are therefore at least $`s^2/5`$. Indeed $`hca\ge1/10`$, $`s^2\le1/2`$ and $`hsb\ge s^2/(2\sqrt2)`$. For a setting attaining $`q^2`$ we have $`1-m_y\ge q^2/2`$. Using $`ca+sb\le1`$ and $`1-h\ge d/2`$ yields

```math
d/2+s^2 q^2/10\lt 4s^2\ell r.
```

In particular $`r>0`$, and by (5),

```math
\begin{aligned}
d&\le8s^2\ell r,\\
(\ell')^2&\le40\ell^3 r.
\end{aligned}\quad\text{(7)}
```

**Four steps suffice.** Suppose $`K\ge43`$ and $`e_{43}\le4s^2`$. By monotonicity, steps 39 through 42 all satisfy the hypotheses just used. Between any two consecutive such steps, (6) at the first and (7) at the second imply

```math
\begin{aligned}
s^2r^2/8&\le d'\le8s^2\ell'r',\\
r'&\ge\frac{r^2}{64\ell'}.
\end{aligned}\quad\text{(8)}
```

Starting at step 39, let successive primes denote steps 40, 41 and 42. Combining (8) with the square of the second bound in (7) eliminates the possibly tiny $`r`$ and gives

```math
\frac{r'}{(\ell')^3}
\ge\frac{r^2}{64(\ell')^4}
\ge\frac{1}{102400\,\ell^6}.
```

Applying (8) and (7) at step 40 gives

```math
\begin{aligned}
\frac{r''}{\ell''}
&\ge\frac{(r')^2}{64(\ell'')^2}\\
&\ge\frac{r'}{2560(\ell')^3}\\
&\ge\frac{1}{262144000\,\ell^6}
>10^5.
\end{aligned}
```

The same inequalities at step 41 yield

```math
\begin{aligned}
r'''&\ge\frac{(r'')^2}{64\ell'''}\\
&\ge\frac{(r''/\ell'')^{3/2}}{64\sqrt{40}}
>\sqrt{32}.
\end{aligned}
```

This contradicts the bound at step 42. Thus $`e_{43}>4s^2`$ whenever all 43 observers violate.

## The finite upper bound

For $`K\ge43`$, iterate (4) from step 43 through step $`K-1`$. Since $`e_K\le1`$,

```math
1/s^2\ge e_K/s^2\ge4^{2^{K-43}}.
```

By (2) each score is at most $`2(c+s)`$, so the weakest excess is at most $`2s\le 2^{1-2^{K-43}}`$. For $`K\le43`$ the elementary bound $`2(c+s)-2\le2\sqrt2-2\lt1`$ suffices. Strategies with a nonviolating score already satisfy the upper bound.

## A construction with matching decay rate

Use the sharp and weak measurements of [Brown and Colbeck](../references/related-work.md#brown-and-colbeck) with the following explicit choice of strengths. Define

```math
\begin{aligned}
H_j&=\tfrac12\sum_{i\lt j}G_i^2,\\
G_j&=2^{j-1}(2+H_j),\\
s&=1/G_K,\quad c=\sqrt{1-s^2}.
\end{aligned}
```

Thus $`G_1=2`$ and $`G_j`$ increases. Use Alice's observables $`cZ\pm sX`$ on the Bell pair. Bob $`j`$ uses $`Z`$ and $`\gamma_j X`$, where $`\gamma_j=sG_j\le1`$. For observable $`B`$, use one Lüders Kraus operator $`\sqrt{(I\pm B)/2}`$ per sign.

The sharp setting leaves $`Z`$ unchanged and erases $`X`$. In the $`X`$ basis the weak setting leaves the diagonal unchanged and multiplies the off-diagonal entries by $`\sqrt{1-\gamma_j^2}`$, obtained by summing the two products of the diagonal Kraus entries. Thus before step $`j`$ the averaged channels have scaled $`X`$ by $`2^{1-j}`$ and $`Z`$ by

```math
\begin{aligned}
P_j&=\prod_{i\lt j}
 \frac{1+\sqrt{1-\gamma_i^2}}2\\
&\ge 1-\tfrac12\sum_{i\lt j}\gamma_i^2
=1-s^2H_j.
\end{aligned}
```

Here $`\sqrt{1-u}\ge1-u`$ on the unit interval, and the loss of a product of factors in that interval is at most the sum of the losses. In particular $`1-cP_j\le s^2(1+H_j)`$. Substitution in (2) gives

```math
\begin{aligned}
&S_j/2 = cP_j+s\gamma_j 2^{1-j}\\
&\ge1-s^2(1+H_j)+s^2(2+H_j)\\
&=1+s^2.
\end{aligned}
```

Finally $`G_{j+1}=2G_j+2^{j-1}G_j^2\le2^j G_j^2`$. Taking binary logarithms and iterating,

```math
\frac{\log_2 G_K}{2^{K-1}}
\le1+\sum_{j=1}^{K-1}\frac{j}{2^j}
\le3.
```

Every observer therefore achieves excess at least $`2/G_K^2\ge2^{1-3\cdot 2^K}`$, completing the two-sided bound.
