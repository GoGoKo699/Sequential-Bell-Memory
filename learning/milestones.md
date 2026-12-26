# Thirty milestones for sequential Bell tests

The ten background questions build from one qubit to one Bell test. The twenty narrative questions begin when a second Bob receives a system from the first. More space goes to the narrative because each carrier needs both a construction and an upper bound. They follow one measurement through a chain, establish both memory bounds and translate the resulting rates into observer counts. Each question names a result to establish, its use and the earlier milestones it draws on.

## Phase 1 · Background

### M01 What makes a Bloch vector physical?

A qubit density matrix has trace one and nonnegative eigenvalues. Derive the unit ball from those conditions and identify its pure boundary. This gives a test for every conditional state in the protocol.

Starting point · [Preskill §2.3.2](bridge.md#states-and-ensembles)

### M02 What can one party see of a Bell pair?

Trace out either half and recover the center of the Bloch ball. The local Pauli averages vanish even when the joint Pauli correlations are perfect.

Uses M01 · [Preskill §2.3.1](bridge.md#states-and-ensembles)

### M03 When can a single qubit purify a state?

Match the nonzero eigenvalues of the two reduced states using the Schmidt decomposition. A rank-two state on Alice's side can retain a pure joint description with one qubit on Bob's side.

Uses M02 · [Preskill §2.4](bridge.md#states-and-ensembles)

### M04 How can Bob prepare different ensembles for Alice?

Decompose the maximally mixed state into an equal mixture along either of two axes. Relate those choices to measurements of the purifying qubit. Forgetting the result restores the same Alice state in each case.

Uses M01, M03 · [Preskill §§2.5.2 and 2.5.5](bridge.md#states-and-ensembles)

### M05 How much can two binary distributions overlap?

For outcome distributions from two opposite Bloch vectors, define the overlap as the sum of square roots of matching probability products. Factor each probability difference and use Cauchy–Schwarz to show that squared overlap plus squared total variation is at most one. This converts a readable outcome difference into a bound on coherence.

Uses M01 · [Preskill §2.6](bridge.md#states-and-ensembles)

### M06 What determines the mean of a binary measurement?

Subtract the two positive effects that sum to the identity. The absolute bias plus the length of the Pauli vector cannot exceed one. This constraint includes both weak and sharp probes.

Uses M01 · [Preskill §3.1.2](bridge.md#measurements-and-channels)

### M07 Which state survives a measurement?

Group Kraus operators by sign. The trace of each branch gives its probability, and adding both unnormalized outputs gives a trace-preserving channel. This distinction governs what a later observer receives.

Uses M02, M06 · [Preskill §§3.2.1 and 3.2.4](bridge.md#measurements-and-channels)

### M08 How does dephasing change a qubit?

Compute the action on diagonal and off-diagonal entries in the measurement basis. One Bloch direction can survive intact while the two transverse directions contract. This supplies the simplest example of unequal losses.

Uses M01, M07 · [Preskill §3.4.2](bridge.md#measurements-and-channels)

### M09 Why does a transpose appear in a Bell correlation?

Expand the Bell vector in the computational basis and move an Alice matrix to Bob's side by transposition. This identity lets a channel acting on one half of a pair encode the correlations of both halves.

Uses M02, M07 · [Preskill §3.3.1](bridge.md#measurements-and-channels)

### M10 What does a CHSH score above two certify?

Bound the four-term expression by two for predetermined local signs, then average over hidden variables. Evaluate a Bell-pair example attaining twice the square root of two. The difference from two defines the margin of interest.

Uses M06, M09 · [Preskill §§4.3.1–4.3.2](bridge.md#the-bell-test)

## Phase 2 · Narrative

### M11 What information reaches the next Bob?

Trace one trial from the shared pair through two Bobs. Alice produces a single sign. Each Bob receives a fresh uniform bit, and only the specified carrier persists. This fixes which resources differ between the experiments.

Uses M07, M10 · [One trial](../science/model.md#one-trial)

### M12 Which score must the chain protect?

Form each correlation by conditioning only on the two settings being scored. Show that Bob can absorb every CHSH orientation by relabeling while preserving the averaged channel. The objective is the supremum of the weakest excess across all links.

Uses M10, M11 · [Scores and optima](../science/model.md#scores-and-optima)

### M13 Why do two input directions suffice for a qubit?

Take the normalized sum and difference of Alice's noncommuting axes. Propagate their transposes through the preceding averaged channels. Tracelessness removes translations and output biases, leaving two columns that determine the score for given Bob effects.

Uses M06, M09, M12 · [Alice bisectors and Bell transpose](../science/model.md#alice-bisectors-and-bell-transpose)

### M14 How does learning one component disturb another?

Apply the Kraus maps to an off-diagonal matrix between opposite spins. Bound the surviving trace norm by the overlap of the two outcome distributions. This gives a directional disturbance inequality even for biased measurements and outcome-dependent updates.

Uses M05, M07, M13 · [What one observer can preserve](../science/qubit-only.md#what-one-observer-can-preserve)

### M15 Why must the correlation ellipse become thin?

A violation requires a sufficiently long measurement vector. Find a perpendicular direction in the image plane and bound its contraction after averaging both settings. The product of the two singular values then shrinks geometrically, forcing the short one below 0.004 by link 39.

Uses M13, M14 · [Shrinking the correlation area](../science/qubit-only.md#shrinking-the-correlation-area)

### M16 When does damage to the fixed direction compound?

Resolve the second column parallel and perpendicular to the first. Once the first column's squared length loss reaches four times the squared sine of Alice's half-angle, the parallel terms leave a deficit. Covering it forces the rescaled loss to at least square at each sufficiently late step.

Uses M14, M15 · [Growth once the fixed direction is damaged](../science/qubit-only.md#growth-once-the-fixed-direction-is-damaged)

### M17 Can rotation hide the damage to the long axis?

Allow every unit input as a candidate for the next longest direction. Bound its loss by combining the cost of turning toward the short axis with the cost of probing across the long one. Minimizing gives a bound valid when the maximizing direction changes.

Uses M14, M15 · [Controlling a rotating long axis](../science/qubit-only.md#controlling-a-rotating-long-axis)

### M18 How long can a favorable tilt persist?

Under small fixed-direction loss, bound both the transverse probe strength and the next short axis using the violation condition. Combine consecutive bounds to eliminate an arbitrarily small initial probe. Four steps, 39 through 42, force entry into the growth regime at link 43.

Uses M16, M17 · [Four-step argument](../science/qubit-only.md#controlling-a-rotating-long-axis)

### M19 Why must the qubit margin decay doubly exponentially?

Iterate the squaring bound from link 43. Since a squared length loss never exceeds one, the initial Alice half-angle must be tiny for a long chain. Bounding every excess by twice its sine gives the qubit upper bound.

Uses M13, M16, M18 · [The finite upper bound](../science/qubit-only.md#the-finite-upper-bound)

### M20 What survives a sharp and a weak setting?

Compute the averaged Lüders channel for a sharp Z measurement and a weak X measurement. The X component halves at each link, while the Z loss is at most quadratic in the weak strength. This identifies the two terms a schedule must balance.

Uses M08, M13 · [Sharp and weak measurements](../science/qubit-only.md#a-construction-with-matching-decay-rate)

### M21 Can every Bob beat two using only a qubit?

Choose the Brown–Colbeck strengths from the accumulated squared costs and set Alice's angle from the final strength scale. Check the common positive margin and bound the growth of the recursion by taking logarithms. Together with M19 this establishes the qubit rate.

Uses M19, M20 · [Matching construction](../science/qubit-only.md#a-construction-with-matching-decay-rate)

### M22 Where can four answer pairs fit alongside a live qubit?

Use one trit value for a live purification. Each remaining value stores one sign and the qubit basis stores the other, giving four possible answer pairs. A closed branch can therefore answer either setting indefinitely.

Uses M03, M11 · [Carrier and score](../science/trit.md#carrier-and-score)

### M23 How can Bob keep a purification after steering?

Construct one Kraus operator per weighted child of an invertible parent state. Check completeness, the surviving purification and the replacement of each pure child by its label. Grouping the maps by output sign realizes a binary instrument.

Uses M04, M07, M09, M22 · [Steering by local instruments](../science/trit.md#steering-by-local-instruments)

### M24 Does the full steering schedule stay physical?

Start with the Bell pair and include both initial closures. Verify each setting's decomposition and bound the survival product away from zero. The continuing state stays full rank through the final update, so the instrument exists at every link.

Uses M23 · [The schedule and its feasibility](../science/trit.md#the-schedule-and-its-feasibility)

### M25 What do earlier closures contribute to today's score?

Separate the live weight from both kinds of closed labels. One kind attains the local bound, and the other retains its creation-time deficit. Summing all histories recovers the exact excess and explains why the first past deficit can appear at link three.

Uses M12, M24 · [Accounting for all histories](../science/trit.md#accounting-for-all-histories) · [Small cases](../verification/README.md#small-cases-and-reference-results)

### M26 Why does doubling the rare probability help?

The live weight roughly halves per step. Doubling the rare branch probability keeps their product nearly constant. Rationalize the deficit to bound each loss quadratically, then sum the losses to recover a common excess of at least 53/1024 times two to the power minus K.

Uses M24, M25 · [Uniform lower bound](../science/trit.md#uniform-lower-bound)

### M27 What can an analyst infer from a complete history?

Condition Alice's two means on earlier Bob settings and signs. Track the larger absolute mean, which lies between zero and one. Each current setting preserves both means on average, even if no Bob receives the history.

Uses M04, M07, M11 · [An analyst's record](../science/causal-bound.md#an-analysts-record)

### M28 Why does every carrier face an exponential ceiling?

Split the two conditional means into their half-sum and half-difference. Each setting uses one combination for CHSH and leaves the other unused. Convexity bounds the unused absolute values. Weight successive inequalities by powers of two and telescope to bound the weakest excess independently of carrier dimension.

Uses M12, M27 · [One step and the telescope](../science/causal-bound.md#one-step-and-the-telescope)

### M29 What does the trit change at a given depth?

Compare the two pairs of upper and lower bounds under the same source and input assumptions. The optimal weakest margin changes from double-exponential to exponential decay. The construction proves sufficiency of a trit while leaving the smallest useful record open.

Uses M21, M26, M28 · [Qubit bounds](../science/qubit-only.md) · [Trit bounds](../science/trit.md)

### M30 How many observers fit above a fixed resolution?

Invert both rates as the required positive margin tends to zero. Take the binary logarithm of the reciprocal margin once for the trit and twice for the qubit alone. Each estimate has bounded additive error. These counts describe ideal scores and leave experimental sample requirements open.

Uses M29 · [Fixed resolution](../science/interpretation.md#fixed-resolution)
