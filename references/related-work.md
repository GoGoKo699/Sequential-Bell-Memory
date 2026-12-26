# Which results enter the comparison?

We compare the **weakest unconditional CHSH excess** over a finite chain with a maximally entangled two-qubit source. The relevant differences are what the carrier can retain, which state is supplied and whether all observers must use the same Alice outcome. The [bibliography](references.bib) gives the sources.

## From a single test to a sequence

[Clauser, Horne, Shimony and Holt (1969)](https://doi.org/10.1103/PhysRevLett.23.880) supply the binary Bell inequality. We use the sum of four signed correlations with local bound two. With uniform inputs its usual game winning probability is $`1/2+S/8`$. A winning-probability advantage over three quarters must therefore be multiplied by eight to give the excess used here.

[Silva, Gisin, Guryanova and Popescu (2015)](https://arxiv.org/abs/1408.2272) introduced the weak-measurement sharing problem for successive observers. Their arbitrary-length strategy uses biased settings. The setting average is part of the physical channel in [our model](../science/model.md). Biasing it affects both the area contraction and the weights in the causal bound.

## Brown and Colbeck

[Brown and Colbeck (2020)](https://arxiv.org/pdf/2003.12105#page=3) showed how arbitrarily many independently choosing observers can violate CHSH with one maximally entangled pair and uniform inputs. One setting is sharp and the other is progressively stronger along a transverse axis. We use that physical construction. Their [Appendix F, through (F12)](https://arxiv.org/pdf/2003.12105#page=12) studies small-angle coefficients and explicitly leaves the higher-order remainder unresolved in the varying-depth limit.

The [lower bound here](../science/qubit-only.md#a-construction-with-matching-decay-rate) uses an explicit depth-dependent sequence with a uniform product estimate. The decisive other direction is a bound on **every** allowed qubit instrument. It follows from outcome distinguishability, area contraction and control of rotation. It does not follow by optimizing the strengths in a prescribed family.

## Instrument and source restrictions

[Sasmal, Kanjilal and Pan (2024)](https://arxiv.org/pdf/2311.07977#page=9) allow probabilistic projective measurements. In their Eq. (C12) the partly entangled state depends on the angle and a deterministic output contributes via a nonzero Alice marginal. That term vanishes on the unconditioned Bell input used in the qubit-only proof. Conditioning on a record in our second experiment can recover a nonzero marginal within a branch. All such branches are then counted.

[Rao and Kanjilal (2026)](https://arxiv.org/abs/2607.04298) consider unsharp and probabilistic projective measurements associated with anticommuting Pauli pairs and the survival of nonlocality in the processed state. Here each actual Alice–Bob marginal must exceed two in the same experiment. The converse permits arbitrary post-measurement operations, including changes of the directions carrying the strongest correlations.

## Classical records and the polynomial factor

[Steffinlongo, D'Alessandro and Renner (2026)](https://arxiv.org/abs/2607.24700) show that a three-valued local record can support arbitrarily many violations from Hardy correlations. The record distinguishes an unmeasured system and two previously used measurement bases. Their Hardy premise excludes the maximally entangled qubit pair. The use of a classical trit and the idea of preserving completed measurement information are prior ingredients.

The [one-sided allocation in Sequential-Bell-Limits](https://github.com/GoGoKo699/Sequential-Bell-Limits/blob/eba2656552cf9231eedd786d1a524fc3ef2f0e8/science/quantum-rate.md) gives, in its Q13–Q18 notation, a common excess

```math
\frac{4a^2}{(1+2a)(1+a)[(2+a)^K-1]}.
```

Setting $`a=4/K`$ gives asymptotically $`64/(e^2 K^2 2^K)`$ with a depth-dependent input. That project also proves the [dimension-independent weighted upper bound](https://github.com/GoGoKo699/Sequential-Bell-Limits/blob/eba2656552cf9231eedd786d1a524fc3ef2f0e8/science/causal-bound.md), restated [here](../science/causal-bound.md). Together those results already fix the exponential base.

The [present construction](../science/trit.md) varies the surviving purification at every step. It begins with a fixed Bell pair, uses fixed orthogonal Alice settings and attains a positive constant times $`2^{-K}`$. This removes the polynomial loss for the general optimization as well as for the stated trit resource. It leaves the best leading constant open. The bare-qubit result is a separate converse for reduced communication capacity.

## Steering

[Hughston, Jozsa and Wootters (1993)](https://doi.org/10.1016/0375-9601(93)90880-9) classify pure-state ensembles of a given density operator. This is the background for remote ensemble preparation. We give [explicit Kraus maps](../science/trit.md#steering-by-local-instruments) also for the mixed child that keeps a specified purification. The choice of successive ensembles, the encoding of all completed answers and the estimate of their cumulative cost are the steps specific to this protocol.

[Preskill's lecture notes](../learning/bridge.md) supply the educational background. The proofs on this site include the needed inequalities and instrument calculations. These comparisons are scoped to the indicated results and models.
