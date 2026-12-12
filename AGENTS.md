# Research-task constraints

This repository is being used to investigate a deterministic worst-case polynomial-time algorithm for **general finite simple graph isomorphism**.

## Non-negotiable correctness bar

1. A claimed final algorithm must accept every pair of finite simple graphs, with no bounded-degree, bounded-color-class, random-graph, typical-case, promise, average-case, or fixed-parameter restriction.
2. It must return the correct decision and, when claimed, an explicit isomorphism. Every rejection and every pruning step needs a proved invariant.
3. The running-time proof must be a worst-case deterministic bit-time bound `(input length)^{O(1)}`. Do not hide factorial enumeration, unbounded group order, oracle calls, nonconstructive choices, or an exponent depending on an input parameter.
4. Separate established theorems, conditional ideas, conjectures, experiments, and open gaps. A route that only rephrases Babai/Luks, color refinement, spectral tests, or a quasipolynomial recurrence is not a polynomial solution.
5. Stress-test every proposed invariant against CFI graphs, strongly regular graphs, Johnson graphs, Cai-Fürer-Immerman families, graph pairs with large automorphism groups, and graphs whose 1-WL/color-refinement partition is one cell.
6. Do not present a restricted algorithm as a solution of the general problem. If a route fails, record the exact failed lemma or counterexample.

## Collaboration protocol

- Read this file before working.
- Each researcher writes only to `research/<name>.md` and may add small scratch files under `research/scratch/`.
- Do not edit the main implementation or published docs until the root agent has integrated and reviewed the result.
- Cite primary papers or official sources for external claims. Limit web searches after the landscape is established.
- Never claim that the open problem is solved merely because tests pass on finite samples.
- If a complete proof cannot be obtained, return the strongest rigorously justified partial result and a precise obstruction.
