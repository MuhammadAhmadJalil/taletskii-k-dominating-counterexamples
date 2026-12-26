# Counterexamples to Taletskii's k-dominating-set conjecture

This repository gives an exact connected counterexample for $k=6$ and an infinite family of counterexamples for every integer $k\ge 4$.

## Conjecture

D. S. Taletskii proposed that a graph whose average vertex degree is at most $k$ has no more $k$-dominating sets than independent sets, with equality precisely for $k$-regular graphs. The paper proves the cases $k=1,2$.

A set is $k$-dominating if every vertex outside it has at least $k$ neighbours inside it. Independent sets include the empty set.

## Counterexamples

| Graph | k | Average degree | k-dominating sets | Independent sets |
|---|---:|---:|---:|---:|
| K8 with two leaves attached to the same vertex | 6 | 6 | 37 | 33 |
| Disjoint union of K6 and K2 | 4 | 4 | 22 | 21 |

More generally, let $G_k=K_{k+2}\sqcup K_2$. For every integer $k\ge4$,

$$
\bar d(G_k)=k+\frac{4-k}{k+4}\le k,\qquad
d_k(G_k)-i(G_k)=\frac{k^2-k-10}{2}>0.
$$


The first graph is connected; the general family is disconnected. The constructions do not resolve the case $k=3$.

## Reproduce

Python 3.10+; no third-party packages.

```sh
python verify.py
```

The verifier enumerates every vertex subset of the explicit connected graph and of the family members for $4\le k\le10$, and checks the counts against exact formulas. The general result follows from the hand proof in [PROOF.md](PROOF.md), not from extrapolation.

- [PROOF.md](PROOF.md): complete mathematical proof.
- [graphs.json](graphs.json): labelled edge lists for the two explicit examples.
- [verify.py](verify.py): independent subset-enumeration verifier.
- [results.txt](results.txt): recorded output.

## Case k = 3

The [k3/](k3/README.md) directory resolves the remaining case $k = 3$ (and varying vertex demands $0 \le r(v) \le 3$), proving $D_3(G) \le i(G)$ whenever $\bar d(G) \le 3$ with equality precisely for 3-regular graphs. Combined with the $k \ge 4$ family above, this establishes $k = 3$ as the sharp threshold.

It contains a standalone Lean 4 proof ([TaletskiiDomination.lean](k3/lean/TaletskiiDomination.lean)) and exact standard-library Python verifiers ([verify_k3.py](k3/verify_k3.py), [verify_oracle.py](k3/verify_oracle.py)).

## Reference

D. S. Taletskii, “On the number of independent and k-dominating sets in graphs with average vertex degree at most k,” *Sbornik: Mathematics* **214**(11), 1627–1650 (2023). The conjecture appears as the Proposition in Section 1, p. 1628.

DOI: [10.4213/sm9870e](https://doi.org/10.4213/sm9870e).

This repository establishes the counterexamples mathematically; it does not claim a verified historical priority or that the case k=3 remains open in the literature.
