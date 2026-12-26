# Reproducing the CHSH checks

From the repository root, run the following in a Python 3.12 environment.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The reference run used Python 3.12.16, NumPy 2.3.5 and mpmath 1.3.0. The program uses no external data or random draws. A failed check raises an exception and exits with nonzero status. A successful run ends with `PASS`. Numerical comparisons of matrices and scores use an absolute tolerance of $`2\times10^{-12}`$. Last digits can vary across platforms.

## What is measured

Each gap is the full CHSH score minus two. The two constructions start with the same Bell density matrix. For each input pair, `observe` computes all four outcome probabilities by applying Bob’s Kraus operators and tracing Alice’s projectors against the subnormalized outputs. It forms the four correlators and subtracts the last one. To pass the state on, it sums over Bob’s outcomes and averages equally over his two settings. Alice’s measurement commutes with all of Bob’s operations, so its evaluation can be deferred to the link being scored.

For the trit construction, the state after the initial filter is a $`12\times12`$ density matrix. Trit value zero marks the live sector. Values one and two encode the second frozen response, with the first response in the computational basis of the qubit. The initial filter and both settings at every link are checked for trace preservation on their entire input spaces. The program also checks state positivity, Hermiticity, Alice’s marginal, probability normalization and the absence of coherence between trit values.

The physical evolution uses the control recursion for $`r_j`$. It never uses predicted live probabilities or accumulated costs. A separate scalar calculation uses the survival product to reconstruct $`r_j`$ and includes the deficits of all earlier frozen states. The two calculations must agree link by link.

## Small cases and reference results

The first trit gap should be $`2^{-K}/16`$. At depth two the second link has live probability $`63/256`$ and $`r_2=65/(63\sqrt{2})`$, giving

```math
S_2-2=\frac{63}{128}\left(\frac1{32}-\frac{61-\sqrt{3713}}{126}\right).
```

The first nonzero deficit from an earlier frozen state enters at link three. For the qubit construction the first three integers must be $`2,8,144`$ and the one-link gap must be $`\sqrt3-1`$.

The trit run checks all 210 links across depths one through twenty. Every scaled minimum exceeds $`53/1024`$. Selected values from the density matrices follow.

| Depth | Minimum gap | Minimum gap times $`2^K`$ |
| ---: | ---: | ---: |
| 1 | 0.03125 | 0.0625 |
| 2 | 0.0151245740091 | 0.06049829604 |
| 3 | 0.00730647978847 | 0.05845183831 |
| 4 | 0.00355647309606 | 0.05690356954 |
| 8 | 0.00021336599344 | 0.05462169432 |
| 12 | 0.0000132721773065 | 0.05436283825 |
| 16 | 0.000000829154893189 | 0.05433949508 |
| 20 | 0.0000000518203622235 | 0.05433758814 |

For the Brown–Colbeck construction, direct Lüders evolution checks depths one through four. At greater depths ordinary double precision loses the gap when subtracting two. The scalar calculation checks every depth through twelve. It generates the integers $`G_j`$ exactly and evaluates the contraction product with twice the bit length of $`G_K`$ plus 180 bits. It checks both inequalities below.

```math
\min_j(S_j-2)\ge \frac{2}{G_K^2}\ge 2^{1-3\cdot2^K}.
```

| Depth | Base-ten logarithm of minimum gap | Working bits |
| ---: | ---: | ---: |
| 1 | −0.135458775935 | 184 |
| 4 | −9.36345940632 | 214 |
| 8 | −190.687549708 | 816 |
| 12 | −3127.99657314 | 10574 |

Across the matrix checks the largest absolute discrepancies were $`1.820\times10^{-15}`$ for trit scores, $`1.701\times10^{-15}`$ for qubit scores and $`1.443\times10^{-15}`$ for Kraus completeness.

## Controls and limits

A phase-damping channel preserves $`Z`$ and contracts $`X`$ by $`10^{-3}`$. With Alice measuring $`Z,X`$, her two bisectors are tilted by 45 degrees. Bob measures along the two transmitted bisectors. This gives the positive gap $`2(\sqrt{1+10^{-6}}-1)`$ with $`e=0.4999995\lt4s^2`$. The transverse component is approximately 0.002. Extending the large-loss estimate to this regime would demand more than 62.49, even though a Bloch vector has norm at most one. This tests the need for the hypothesis.

In a separate fault test, reading the first frozen response on both settings left the channel trace preserving but changed the depth-one gap from 0.03125 to −0.46875. The score comparison detects that error.

The program also evaluates numerical inequalities used in the proofs. The area bound at link 39 is 0.00344573035. At the cutoff 0.004 the growth factor exceeds 14.37 and the third-iterate lower bound exceeds 2.22 million. The trit cost coefficient is bounded above by 2.284 using the prefix product bound $`P_j\ge31/32`$ for $`j\le K`$.

These deterministic calculations check finite instances and arithmetic. They do not optimize the instruments, certify rounding by interval arithmetic, or establish either asymptotic converse. The general claims depend on the proofs.
