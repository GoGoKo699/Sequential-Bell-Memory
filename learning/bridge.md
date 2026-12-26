# From one Bell test to a chain of observers

Use John Preskill's [Ph219/CS219 lecture notes](https://www.preskill.caltech.edu/ph219/) as a single route into the [thirty questions](milestones.md). The three extracts below cover what Alice can see, what Bob can change and how to score their answers. The dates follow the title pages of the linked PDFs.

## States and ensembles

[Chapter 2, July 2015](https://www.preskill.caltech.edu/ph219/chap2_15.pdf#page=16) develops reduced states and Bloch vectors in ``2.3–2.4. Read ``2.5.2 and [2.5.5](https://www.preskill.caltech.edu/ph219/chap2_15.pdf#page=34) for remote preparation and the Hughston–Jozsa–Wootters theorem. Section 2.6 connects overlap to distinguishability.

**Try the first split.** In the notes a mixed density operator can have many ensemble descriptions. In [the trit protocol](../science/trit.md#the-schedule-and-its-feasibility), write the coordinates in the order $`(X,Z)`$ and put $`s=1/\sqrt2`$. Give Alice a conditional vector $`(s,0)`$ with weight one half and either $`(-s,s)`$ or $`(-s,-s)`$ with weight one quarter each. Their weighted sum is the origin. Alice therefore sees the same maximally mixed state before and after Bob splits the ensemble. Bob learns which branch occurred.

The two negative-first-coordinate vectors have unit length. Each such branch leaves Alice in a pure state, so Bob can discard his quantum state and encode a pair of answers. The positive-first-coordinate state has length less than one. Bob keeps a purification of that child. The [explicit instrument](../science/trit.md#steering-by-local-instruments) shows how to do both jobs in one operation. This extra requirement on what survives is the part to check beyond the ensemble identity.

## Measurements and channels

[Chapter 3, October 2018](https://www.preskill.caltech.edu/ph219/chap3_15.pdf#page=8), ``3.1.2, 3.2.1 and [3.2.4](https://www.preskill.caltech.edu/ph219/chap3_15.pdf#page=16), separates an outcome from the channel after forgetting it. Section 3.3.1 gives the state–channel correspondence. Section 3.4.2 supplies the dephasing example.

In the notes the Kraus index $`a`$ labels the outcome and $`\mu`$ labels alternatives with the same outcome. Here the observer also receives a setting $`y`$. For this setting the probability law sees the effect $`\sum_\mu L_{a\mu}^\dagger L_{a\mu}`$. The next observer receives the state after summing over both indices, then averaging the two settings.

**Try two updates with the same answers.** Measure $`Z`$ sharply. One implementation leaves the observed eigenstate intact. A second one prepares $`|0\rangle`$ after either result. Both produce the same sign distribution on every input. Only the first can transmit the original $`Z`$ correlation. This is why the qubit converse starts with a bound on **all** updates implementing given effects. It uses the overlap of two outcome distributions to limit the surviving off-diagonal matrix element. See [the one-observer estimate](../science/qubit-only.md#what-one-observer-can-preserve).

## The Bell test

[Chapter 4, November 2, 2001](https://www.preskill.caltech.edu/ph229/notes/chap4_01.pdf#page=17), ``4.3.1–4.3.2, introduces the CHSH combination and its maximal violation. The notes' two Alice directions become $`A_0,A_1`$ and the two Bob directions become the current observer's choices. The notes use a singlet example. Here the Bell state is $`|\Phi^+\rangle`$, with matched real axes positively correlated. Local sign and axis conventions matter in individual terms.

**Try one link.** For $`A_0=(Z+X)/\sqrt2`$ and $`A_1=(Z-X)/\sqrt2`$, the sum selects $`Z`$ and the difference selects $`X`$. A fresh partner measuring $`Z,X`$ obtains $`2\sqrt2`$. Pass on the qubit after these sharp measurements with equal setting probabilities. Each direction keeps half its initial correlation. An identical next observer gets $`\sqrt2`$, below the local bound. A strong first test has exhausted too much of the useful signal.

## The two routes through the proof

The [first ten milestones](milestones.md) assemble these tools. Continue with M11–M13 for the common experiment and the meaning of averaging. The remaining questions follow two different ways to keep the weakest score large.

- In M14–M21 track the images of Alice's two bisectors. A thin ellipse can still have one useful direction. Find the step in the [rotating-axis proof](../science/qubit-only.md#controlling-a-rotating-long-axis) that allows its direction to change.
- In M22–M26 track a live purification and two classes of completed branches. Reproduce the [two-Bob example](../science/trit.md#two-short-runs) before summing the costs. The current Bob receives a rare benefit even though no old answers are discarded.
- In M27–M30 give an analyst the entire past and ask how well one Alice setting can be predicted. This yields the [common ceiling](../science/causal-bound.md). Compare with both constructions and [invert at fixed resolution](../science/interpretation.md#fixed-resolution).

The lecture notes provide the single-round foundations. The schedules, memory accounting and repeated-measurement bounds are developed in the scientific files, with the earlier results identified in [related work](../references/related-work.md).
