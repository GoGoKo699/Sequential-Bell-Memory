# What the record changes

With a single qubit the whole correlation with a traceless Alice observable must fit into a three-component vector. With a classical trit the same qubit can have different meanings on different branches. That change lets the observers use a nearly classical correlation for most trials and keep a purification available on a shrinking fraction of trials.

## Fixed resolution

Suppose the apparatus requires a common ideal excess $`\varepsilon\gt0`$ over the local bound. Write $`N_2(\varepsilon)`$ and $`N_{2,3}(\varepsilon)`$ for the largest feasible number of Bobs in the respective [models](model.md). Truncating any chain preserves the earlier scores. As $`\varepsilon`$ decreases to zero,

```math
\begin{aligned}
N_2(\varepsilon)
  &=\log_2\log_2(1/\varepsilon)+O(1),\\
N_{2,3}(\varepsilon)
  &=\log_2(1/\varepsilon)+O(1).
\end{aligned}
```

For the qubit, set $`B=\log_2(2/\varepsilon)`$. The [explicit protocol](qubit-only.md#a-construction-with-matching-decay-rate) works whenever $`3\cdot2^K\le B`$. The [converse](qubit-only.md#the-finite-upper-bound) requires $`2^{K-43}\le B`$. Taking binary logarithms proves the first line up to integer rounding. The additive constant 43 is conservative.

For the trit, the [construction](trit.md#uniform-lower-bound) suffices when $`2^K\le 53/(1024\varepsilon)`$. The [causal argument](causal-bound.md) requires $`2^K\le 1+2/\varepsilon`$. This proves the second line, even if Alice keeps her two orthogonal axes across every depth. Since the latter upper bound allows arbitrary forward records, the trit already attains the best scaling possible with unrestricted memory.

For example, if the target excess is 0.0002, the trit construction guarantees eight Bobs. The general causal inequality rules out fourteen. These two guarantees leave the intermediate depths undecided. The qubit-only upper bound is deliberately loose at such small depths.

## Why a change of axis matters

Picture the two Alice bisectors transported by a linear map that takes the unit circle to a thin ellipse. A small area alone leaves room for a large score relative to the local bound if the long axis is appropriately tilted. The following single-step example isolates the issue.

Take Alice's axes to be the ordinary Pauli $`Z`$ and $`X`$. Suppose a dephasing channel preserves the first and contracts the second by $`\lambda\in(0,1)`$. The two normalized bisectors then have images $`(Z\pm\lambda X)/\sqrt2`$ in Pauli notation. Bob can align his two measurements with them, giving

```math
S=2\sqrt{1+\lambda^2},\qquad
e=(1-\lambda^2)/2,\qquad s^2=1/2.
```

Here $`e`$ measures the squared-length loss of the first bisector. However small the area, a positive violation remains possible. In this example $`e\lt4s^2`$. Invoking the large-loss estimate outside its domain would yield a false obstruction. The [four-step argument](qubit-only.md#controlling-a-rotating-long-axis) accounts for the damage to the best surviving direction even as it rotates. This example tests a one-step implication and imposes no claim that all preceding observers could also have violated.

Keeping any fixed noncommuting Alice pair makes an arbitrarily long chain of strict violations impossible with a bare qubit. For $`K\ge43`$ the proof requires $`1/s^2\ge 4^{2^{K-43}}`$. For orthogonal measurements $`s^2=1/2`$, so even 43 links are excluded. Allowing the angle to shrink with the chosen depth is essential in the bare-qubit construction.

## Why the trit helps

A live measurement has two jobs. It contributes to the current score and prepares an ensemble for the next observer. Every closed branch has a pair of predetermined replies and can contribute at most the local bound on later links. The [exact accounting identity](trit.md#accounting-for-all-histories) includes the price of branches that fall short. The departure of Alice's conditional state from the initial live state is at most first order in the control probability. The resulting score shortfall is second order because the local score is stationary at the matched state.

Each extra link roughly halves the live probability. Doubling the control probability compensates for that loss. The summed cost stays bounded by a geometric series even after every closed trial is counted. A computation that discards completed branches or assumes a perfect score for all of them would miss the cost.

## Scope

- The extra trit suffices. The sharp constants, the smallest useful classical alphabet and the full frontier in intermediate carrier dimensions remain undetermined here.
- The first filter is local to Bob 1. Alice never learns its outcome. An independently shared random schedule or an extra transmitted record would change the input to the qubit-only argument.
- The results concern expected CHSH scores. A single trial supplies binary outcomes. Detector errors, finite samples, precision of the smallest control and the use of a complete transcript for inference require separate analyses.
- Both constructions are ideal finite-dimensional instruments. The resource counted is the system that persists across a link. No gate-count or experimental-efficiency advantage is assumed.
