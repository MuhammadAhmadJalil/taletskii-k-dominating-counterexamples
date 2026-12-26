# Positive resolution for k = 3 and varying demands

This folder proves the remaining case $k = 3$ of D. S. Taletskii's domination conjecture and its vertex-varying generalization for demands $0 \le r(v) \le 3$. Paired with the repository's $K_{k+2} \sqcup K_2$ family for $k \ge 4$, this fixes $3$ as the sharp universal threshold.

## Main theorem

For a finite simple graph $G = (V, E)$, let $i(G)$ count all independent vertex sets (including the empty set). For vertex demands $r : V \to \mathbb{N}$, let $D_r(G)$ count vertex subsets $D \subseteq V$ in which every vertex $v \notin D$ has at least $r(v)$ neighbours in $D$, writing $D_k(G)$ when $r \equiv k$.

Set $t = 11/9$. For every finite simple graph $G$ and every demand assignment $0 \le r(v) \le 3$,

$$t^{\sum_v r(v)} D_r(G) \le t^{2|E|} i(G),$$

with strict inequality whenever some vertex satisfies $d(v) < r(v)$.

When $2|E| \le \sum_v r(v)$, this yields $D_r(G) \le i(G)$, with equality if and only if $d(v) = r(v)$ at every vertex. At $k = 3$, equality holds precisely for 3-regular (cubic) graphs.

Across all finite graphs, the uniform implication holds for every graph of average degree at most $k$ if and only if $k \le 3$. The varying-demand implication holds if and only if $\max_v r(v) \le 3$.

## Files

| File | Contents |
|---|---|
| `PROOF_K3.md` | Complete mathematical proof, rate window analysis, and Lean declaration map |
| `verify_k3.py` | Independent exact `int`/`Fraction` verifier covering all 13,598 non-isomorphic graphs ($n \le 8$, OEIS `A000088`), all 37,925 demand vectors ($n \le 5$), rational margins, cubic graphs, and $K_{k+2} \sqcup K_2$ ($k = 4..8$) |
| `verify_oracle.py` | Independent exact `int`/`Fraction` audit of rational margins, uncollected branch cube vertices, order $n \le 8$ uniform census, order-3/order-5 varying witnesses, and $K_{k+2} \sqcup K_2$ ($k = 4..12$) |
| `lean/TaletskiiDomination.lean` | Standalone Lean `v4.33.1` + Mathlib formalization (`namespace TaletskiiDomination`, 0 `sorry`, 0 `native_decide`, standard axioms only) |
| `lean/lakefile.toml` | Standalone Lake configuration pinned to Mathlib `v4.33.1` |
| `lean/lean-toolchain` | Pinned Lean toolchain (`leanprover/lean4:v4.33.1`) |
| `lean/lake-manifest.json` | Exact Mathlib `v4.33.1` dependency lockfile |
| `lean/axioms.out` | Recorded `#print axioms` output for all 10 main theorems |
| `SHA256SUMS` | SHA-256 checksums for verification |

## Reproduce

Python 3.10+, standard library only (no third-party packages, no floating-point arithmetic, no bare `assert` statements):

```bash
cd k3
python3 -I -B verify_k3.py
python3 -I -B verify_oracle.py
sha256sum -c SHA256SUMS
```

Both scripts also pass identically under `-I -O -B` and `-I -B -W error`.

To replay the Lean 4 formalization independently (Lean `v4.33.1` with Mathlib):

```bash
cd k3/lean
lake exe cache get
lake build TaletskiiDomination
lake env leanchecker --fresh TaletskiiDomination
```

## Provenance and limits

This contribution adapts the formal proof and exact Python verifiers from [Foundation-0/math0#352](https://github.com/Foundation-0/math0/pull/352), which also studies hard-core fugacity phase walls and bounded-degree $k$-dependent set inequalities. Priority for $k = 3$ is held conservatively pending external peer review.

- The Lean module quantifies over finite induced subgraphs `S : Finset V` of `G : SimpleGraph V` (`V : Type`) with classical decidability and expresses degree sum as $\sum_{v \in S} d_{G[S]}(v)$.

- Four finite checks in Lean use kernel `decide +kernel`: the 15 rational pairs in `rate` and three finite witnesses (`order_eight_five`, `unequal_tie`, `varying_reversal`), using only standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

- Exhaustive minimal-order censuses ($n \le 8$ non-isomorphic graphs and $n \le 5$ demand vectors) are certified by `verify_k3.py` and `verify_oracle.py` rather than replayed in Lean.
