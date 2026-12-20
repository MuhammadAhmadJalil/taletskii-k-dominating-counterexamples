# Proof of the counterexamples

Let $i(G)$ count independent vertex subsets (including the empty set), and let $d_k(G)$ count vertex subsets $D$ such that each vertex in $V(G)\setminus D$ has at least $k$ neighbours in $D$. Write $\bar d(G)=2|E(G)|/|V(G)|$.

Taletskii's Proposition in Section 1 of his 2023 paper asserts that $d_k(G)\le i(G)$ whenever $\bar d(G)\le k$, with equality precisely for k-regular graphs. We show strict violations.

## 1. A connected counterexample at k=6

Start with a clique $C=K_8$ on vertices $0,\ldots,7$. Attach leaves 8 and 9 to vertex 0, and add no other edges. Call this graph $H$. It is simple and connected.

There are 10 vertices and $\binom82+2=30$ edges, so $\bar d(H)=6$.

**Independent sets.** If vertex 0 belongs to an independent set, no other vertex can belong to it, giving one set. Otherwise, either no clique vertex or precisely one of the seven remaining clique vertices is chosen. Each of the two leaves may independently be chosen. Thus

$$
i(H)=1+(1+7)2^2=33.
$$


**6-dominating sets.** Both leaves necessarily belong to any 6-dominating set because each has degree 1. Let $S=D\cap C$.

If $|S|\ge6$, each clique vertex outside $D$ is adjacent to every member of $S$, so $D$ is 6-dominating. If $|S|\le5$, at least one of vertices 1 through 7 is outside $D$; it has exactly $|S|\le5$ neighbours in $D$ because it is not adjacent to the leaves. Hence $D$ cannot be 6-dominating.

Consequently

$$
d_6(H)=\binom86+\binom87+\binom88=28+8+1=37.
$$

Therefore $d_6(H)-i(H)=4>0$, despite $\bar d(H)=6$.

## 2. An infinite family for all k >= 4

For each integer $k\ge4$, let $G_k=K_{k+2}\sqcup K_2$, the disjoint union of the indicated cliques. Then

$$
|V(G_k)|=k+4,\qquad |E(G_k)|=\binom{k+2}{2}+1.
$$

In particular,

$$
\bar d(G_k)=\frac{(k+2)(k+1)+2}{k+4}
=k+\frac{4-k}{k+4}\le k.
$$


Independent sets multiply across components, and a clique on $r$ vertices has (r+1) independent sets. Therefore $i(G_k)=3(k+3)$.

Both vertices of the $K_2$ component must belong to every k-dominating set, as they have degree 1. In the $K_{k+2}$ component, a vertex outside the set is adjacent to every selected vertex of that component and none in the other component. Consequently, the selected subset of the larger clique must have size k, k+1, or k+2, and every such selection works.

Thus

$$
d_k(G_k)=\binom{k+2}{k}+\binom{k+2}{k+1}+1
=\frac{k^2+5k+8}{2}.
$$

Subtracting gives

$$
d_k(G_k)-i(G_k)=\frac{k^2-k-10}{2}
=1+\frac{(k-4)(k+3)}{2}\ge1.
$$

This proves a strict violation for every integer $k\ge4$.

## Scope

The connected example disproves the inequality even under a connectedness restriction at k=6. The all-k family uses disconnected graphs, which are allowed by the original statement. These arguments do not settle k=3. No computation is needed for either proof.

## Source

D. S. Taletskii, *On the number of independent and k-dominating sets in graphs with average vertex degree at most k*, Sbornik: Mathematics 214(11), 1627–1650 (2023), Proposition, p. 1628. https://doi.org/10.4213/sm9870e
