# Sequential Bell Memory

**How many observers can share one Bell pair if every observer must see a violation above the same resolution?** Sending a classical trit along with the qubit changes the answer from a double logarithm to a single logarithm in the inverse resolution.

Alice measures once. Each of $`K`$ observers on the other side, called Bobs, measures in turn and passes the carrier on. Their inputs are fresh independent uniform bits. Each Alice–Bob comparison uses every trial. The source is always $`|\Phi^+\rangle`$, with no extra shared randomness.

## The weakest violation

Each Bob has a CHSH score $`S_j`$ with Alice. The local bound is two. Optimize the smallest excess $`S_j-2`$ over all protocols with the stated carrier.

| What one Bob passes to the next | Optimal common excess | Proof |
|---|---|---|
| One qubit | $`\exp[-\Theta(2^K)]`$ | [Qubit bound and matching order](science/qubit-only.md) |
| One qubit and a classical trit | $`\Theta(2^{-K})`$ | [Steering protocol](science/trit.md) and [causal upper bound](science/causal-bound.md) |

**With only a qubit**, each violation contracts the area spanned by two correlation directions. Once that area is small, the loss along a fixed direction grows by repeated squaring after rescaling. The proof allows biased measurements, feedback within an instrument and rotations of the surviving direction. An explicit choice of strengths in the Brown–Colbeck protocol matches the order.

**With a trit**, the symbol tells the next Bob whether the qubit still purifies a conditional state of Alice. If it does, a local measurement steers that state and sometimes leaves another purification available. Otherwise the trit and qubit encode the two answers to give from then on. Keeping those trials in the score is essential. The gain is linear in a small control probability, while the accumulated shortfall from earlier recorded answers is quadratic in those probabilities.

## A concrete guarantee

The trit protocol uses the same two orthogonal Alice axes at every depth. For every $`K\ge1`$ it gives

```math
\min_{1\le j\le K}(S_j-2)
\ge \frac{53}{1024}\,2^{-K}.
```

For eight observers this guarantees at least 0.000202 above two. Direct density-matrix evolution gives 0.000213366 for this protocol. The comparison with the qubit-only optimum is asymptotic. The finite bounds do not identify a crossover depth or the smallest useful classical alphabet.

## Reading routes

- Start with [the experiment](science/model.md) for the information allowed on each link. [Fixed resolution](science/interpretation.md#fixed-resolution) explains what the asymptotics mean and how a fixed measurement angle changes the question.
- For the mechanism, follow [two short runs](science/trit.md#two-short-runs), then check [all histories](science/trit.md#accounting-for-all-histories). For the upper bound, see [the rotating-axis argument](science/qubit-only.md#controlling-a-rotating-long-axis).
- For background, use the [30 milestones](learning/milestones.md) and the [bridge from Preskill's notes](learning/bridge.md).
- [Related work](references/related-work.md) separates the inherited results from the new proofs. [Bibliography](references/references.bib) and [reading guide](llms.txt) give the source locations.

## Reproduce the calculations

From the repository root with Python 3.12, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The [verification guide](verification/README.md) gives the expected results and tolerances. The code checks finite protocols and proof constants. The all-depth claims follow from the analytical arguments. No claim about the number of experimental repetitions follows from an ideal score alone.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
