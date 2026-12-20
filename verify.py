"""Exact exhaustive subset verification; Python 3.10+, standard library only."""
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import json


def clique(vertices):
    return list(combinations(vertices, 2))


def family(k):
    return k + 4, clique(range(k + 2)) + [(k + 2, k + 3)]


def count_sets(n, edges, k):
    neighbourhoods = [0] * n
    seen = set()
    for u, v in edges:
        assert 0 <= u < v < n and (u, v) not in seen
        seen.add((u, v))
        neighbourhoods[u] |= 1 << v
        neighbourhoods[v] |= 1 << u
    independent = dominating = 0
    for mask in range(1 << n):
        independent += all(
            not (mask & (1 << u) and mask & (1 << v))
            for u, v in edges
        )
        dominating += all(
            (mask & (1 << v)) or (mask & neighbourhoods[v]).bit_count() >= k
            for v in range(n)
        )
    return Fraction(2 * len(edges), n), dominating, independent


def main():
    data = json.loads(Path(__file__).with_name("graphs.json").read_text())
    for graph in data["graphs"]:
        n, k = graph["n"], graph["k"]
        edges = [tuple(e) for e in graph["edges"]]
        avg, dom, ind = count_sets(n, edges, k)
        assert (avg, dom, ind) == (
            Fraction(graph["average_degree"]),
            graph["k_dominating_sets"],
            graph["independent_sets"],
        )
        assert avg <= k and dom > ind
        print(f'{graph["name"]}: n={n}, m={len(edges)}, k={k}, '
              f'average={avg}, dominating={dom}, independent={ind}, gap={dom-ind}')

    print("\nExhaustive checks of the infinite family:")
    for k in range(4, 11):
        n, edges = family(k)
        avg, dom, ind = count_sets(n, edges, k)
        assert avg == k + Fraction(4 - k, k + 4) <= k
        assert dom == comb(k + 2, 2) + k + 3
        assert ind == 3 * (k + 3)
        assert dom - ind == (k * k - k - 10) // 2 > 0
        print(f"k={k}: n={n}, m={len(edges)}, average={avg}, "
              f"dominating={dom}, independent={ind}, gap={dom-ind}")
    print("\nAll exact subset-enumeration checks passed.")


if __name__ == "__main__":
    main()
