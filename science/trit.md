# A qubit and a classical trit attain the optimal decay rate

For every integer $`K\ge 1`$, the [model](model.md) admits a protocol using one Bell pair per trial with

```math
\min_{1\le j\le K}(S_j-2)\ \ge\ \frac{53}{1024}\,2^{-K}.
```

Alice uses the same orthogonal pair for every depth. The Bobs know $`K`$ in advance. Each passes a qubit and a classical trit. The [causal bound](causal-bound.md) from *Sequential-Bell-Limits* gives the upper bound $`2/(2^K-1)`$ even with unrestricted memory. Thus the optimal common excess with this carrier is $`\Theta(2^{-K})`$. The optimal constant and the smallest sufficient memory remain open here.

The idea is to keep a purification available along one sequence of events. When it is lost, the carrier records two answers that every later Bob can reuse. Most such answers attain the local bound exactly. The others fall short by an amount quadratic in the change of Alice's conditional state. We choose the probabilities so that the linear gain at each step pays for all earlier shortfalls.

## Carrier and score

Set $`c=s=1/\sqrt{2}`$ and take $`A_0=cZ+sX`$, $`A_1=cZ-sX`$ with the usual Pauli matrices. Alice measures once. Her two Bloch vectors have dot product $`c^2-s^2=0`$. We can defer her measurement in the calculation since it commutes with every Bob operation. In the usual CHSH orientation,

```math
\frac{S_j}{2}
= c\,\mathbb E[Z b_j\mid y_j=0]
+ s\,\mathbb E[X b_j\mid y_j=1].
```

Here $`Z`$ and $`X`$ inside expectations denote the corresponding Alice observables in the expansion of CHSH. These expectations can be calculated by weighting each conditional Alice state by its branch probability and the sign $`b_j`$. There is no factor of one half on the settings in this sum. The factor enters when averaging the outgoing state for the next Bob.

The trit alphabet is $`\{\mathrm{live},-,+\}`$. In the live sector the qubit stores the purifying system. In a closed sector the trit holds a sign $`v`$ and the qubit holds $`u`$ in the computational basis, with $`+1`$ encoded by $`|0\rangle`$ and $`-1`$ by $`|1\rangle`$. Every Bob who receives $`(u,v)`$ reads the two signs, outputs $`u`$ on setting zero or $`v`$ on setting one, and passes the same pair. These rules use two live dimensions and four orthogonal closed labels. The trit stays diagonal throughout.

## Steering by local instruments

Write $`\rho(x,z)=(I+xX+zZ)/2`$. For a positive matrix $`\rho`$ on Alice define

```math
|\psi_\rho\rangle=(\sqrt{\rho}\otimes I)
\bigl(|00\rangle+|11\rangle\bigr).
```

The squared norm is $`\mathrm{Tr}\,\rho`$ and Alice's reduced matrix is $`\rho`$. In particular $`|\psi_{I/2}\rangle=|\Phi^+\rangle`$.

We give the [steering construction](../references/related-work.md#steering) explicitly. Suppose the live input is $`|\psi_\rho\rangle`$ with $`\rho`$ invertible and of trace one. For a decomposition $`\sum_h\sigma_h=\rho`$ into positive matrices, use one Bob Kraus operator per child,

```math
D_h=\sqrt{\sigma_h^{\mathsf T}}\,(\rho^{\mathsf T})^{-1/2}.
```

Each transpose uses the computational basis. Completeness follows from

```math
\sum_h D_h^\dagger D_h
=(\rho^{\mathsf T})^{-1/2}
\Big(\sum_h\sigma_h^{\mathsf T}\Big)
(\rho^{\mathsf T})^{-1/2}=I.
```

The joint coefficient matrix after this operation is $`\sqrt{\rho}\,D_h^{\mathsf T}=\sqrt{\sigma_h}`$. Thus child $`h`$ has probability $`\mathrm{Tr}\,\sigma_h`$ and keeps the specified canonical purification after normalization. A live child goes into the live sector unchanged. For a closed child $`\sigma_h=p|a\rangle\langle a|`$, the joint vector factors as $`\sqrt p\,|a\rangle|\bar a\rangle`$. Replace $`D_h`$ by $`|u,v\rangle\langle\bar a|D_h`$ to send the intended label. This preserves $`D_h^\dagger D_h`$ because the range of $`D_h`$ lies in the span of $`|\bar a\rangle`$.

Each Bob can first read the trit. On a closed input the four label projectors implement the read-and-pass rule. On a live input the Kraus operators above have total effect equal to the live projector when extended by zero. Add the child maps with each announced sign to form the two operations of a binary instrument. Their sum is trace-preserving. Separate Kraus terms keep distinct branches incoherent even if two histories later carry the same label.

## The schedule and its feasibility

For $`1\le j\le K`$ put $`q_j=2^{j-K}/32`$. For $`1\le j\le K+1`$ put

```math
P_j=\prod_{i\lt j}(1-q_i),\qquad
r_j=s\left(\frac{2}{P_j}-1\right),\qquad
\rho_j=\rho(r_j,0).
```

In particular $`P_1=1`$, $`r_1=s`$, and

```math
(1-q_j)r_{j+1}=r_j+s q_j.
```

The geometric sum $`\sum_{i=1}^K q_i=(1-2^{-K})/16`$ is less than $`1/16`$. The product bound $`P_j\ge 1-\sum_{i\lt j}q_i`$ gives $`P_j\gt 15/16`$. Hence $`s\le r_j\lt 17s/15\lt 1`$, so all live states, including the last residual state, are full rank.

Define two families of pure Alice states for $`u\in\{+1,-1\}`$,

```math
\tau_u=\rho(-s,uc),\qquad
\eta_{j,u}=\rho\bigl(r_j,u\sqrt{1-r_j^2}\bigr).
```

Their Bloch vectors have unit norm. The following probabilities are conditional on reaching the indicated operation. A child of probability $`p`$ and Alice state $`\omega`$ means $`\sigma_h=p\omega`$ in the construction above.

**Initialization.** Bob 1 acts on his half of the Bell pair independently of his input. The decomposition is

```math
\frac I2=\frac12\rho_1+\frac14\sum_{u=\pm1}\tau_u.
```

The first child is live. Each other child closes with label $`(u,-)`$. Bob 1 immediately applies the appropriate live or closed rule for his actual setting. Composing these maps makes initialization part of his binary instrument. Every trial contributes an answer.

**Live input at Bob $`j`$.** On setting zero use the decomposition

```math
\rho_j=\frac12\sum_{u=\pm1}\eta_{j,u}.
```

Return $`u`$ and close with label $`(u,+)`$. On setting one use

```math
\rho_j=\frac{q_j}{2}\sum_{u=\pm1}\tau_u
       +(1-q_j)\rho_{j+1}.
```

Return $`-1`$ and close with $`(u,-)`$ on each $`\tau_u`$ child. Return $`+1`$ and keep the purification of $`\rho_{j+1}`$ on the remaining child. The opposite $`Z`$ coordinates cancel in each decomposition. The $`X`$ coordinate in the last one is $`-s q_j+(1-q_j)r_{j+1}=r_j`$.

Only a live setting-one outcome $`+1`$ continues the live sequence. Fresh uniform settings therefore give the unconditional live weight just before Bob $`j`$ answers, counting initialization first,

```math
L_1=\frac12,\qquad
L_{j+1}=\frac{1-q_j}{2}L_j,\qquad
L_j=2^{-j}P_j.
```

Bob $`j`$ needs only his index, the agreed depth, the current input and the carrier. The closed label suffices regardless of when it was created. No shared random seed, extra source, or postselection is used.

## Accounting for all histories

Define the deficit

```math
d_j=1-c\sqrt{1-r_j^2}-s r_j.
```

A closed $`(u,-)`$ branch has Alice state $`\tau_u`$ and contributes $`c^2+s^2=1`$ to the conditional half-score at every later step, including Bob 1 for initial closures. The total weight of these branches at Bob $`j`$ is $`1/2+\sum_{i\lt j} L_i q_i/2`$.

A closed $`(u,+)`$ branch created at step $`i`$ contributes $`1-d_i`$. Its total creation probability summed over both signs $`u`$ is $`L_i/2`$. The contribution persists even though the label omits $`i`$. These two closed weights and $`L_j`$ sum to one by the recursion for $`L_j`$.

On a live input the setting-zero term of the half-score is $`c\sqrt{1-r_j^2}`$. The setting-one term is

```math
s\big[(1-q_j)r_{j+1}+q_j s\big]
=s r_j+2s^2 q_j=s r_j+q_j.
```

The negative output on a $`\tau_u`$ child changes its negative $`X`$ coordinate to a positive contribution. The live half-score is therefore $`1+q_j-d_j`$. Weighting these three cases by their incoming probabilities gives the exact identity

```math
\boxed{\displaystyle
\frac{S_j}{2}-1
 = L_j(q_j-d_j)-\frac12\sum_{i\lt j} L_i d_i .}
```

The earlier losses are unconditional. In particular, one cannot compute the score by retaining only trials that reach the live sector.

## Uniform lower bound

Rationalizing the deficit using $`c^2+s^2=1`$ gives

```math
d_j=\frac{(r_j-s)^2}
 {1-s r_j+c\sqrt{1-r_j^2}}.
```

For $`j\le K`$, $`1-P_j\le\sum_{i\lt j}q_i\lt q_j`$. Thus $`r_j-s=2s(1-P_j)/P_j\le (32s/15)q_j`$. Since $`r_j\le 17s/15`$, the denominator is at least $`(13+\sqrt{161})/30\gt 4/5`$. Together these bounds give $`0\le d_j\le 3q_j^2`$.

Write $`a=2^{-K}/32`$. The schedule keeps $`L_j q_j=aP_j`$ close to constant. Since $`P_j\ge 1-q_j`$ and $`q_j\le 1/32`$,

```math
\begin{aligned}
L_j(q_j-d_j)
 &\ge a(1-q_j)(1-3q_j)\ge a(1-4q_j),\\
\frac12\sum_{i\lt j} L_i d_i
 &\le \frac{3a}{2}\sum_{i\lt j}q_i\le \frac{3a}{2}q_j.
\end{aligned}
```

Consequently $`S_j/2-1\ge a(1-11q_j/2)\ge 53a/64`$. Doubling proves the stated bound simultaneously for all $`K`$ Bobs. The first probability $`q_1=2^{1-K}/32`$ shrinks exponentially with the chosen depth. The bound concerns ideal scores and gives no guarantee about finite samples or device precision.

## Two short runs

**One Bob.** With $`K=1`$ we have $`q_1=1/32`$, $`L_1=1/2`$ and $`d_1=0`$. The initial closed half scores exactly two. The live half scores $`2(1+q_1)`$, giving $`S_1-2=1/32`$ overall.

**Two Bobs.** Here $`q_1=1/64`$, $`q_2=1/32`$ and $`S_1-2=1/64`$. Bob 2 receives an initial closed label with probability $`1/2`$, a setting-zero closure with probability $`1/4`$, a setting-one closure with probability $`1/256`$, and a live qubit with probability $`63/256`$. All three closed contributions attain two because $`d_1=0`$. Substitution gives

```math
\begin{aligned}
r_2&=\frac{65}{63}s,\qquad
d_2=\frac{61-\sqrt{3713}}{126},\\
S_2-2&=\frac{63}{128}\left(\frac1{32}-d_2\right)
       \approx 0.0151245740.
\end{aligned}
```
