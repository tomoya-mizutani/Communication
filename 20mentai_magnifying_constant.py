# 参考: https://networkx.org/documentation/stable/reference/generated/networkx.generators.small.icosahedral_graph.html

## ChatGPTによって出力されたコード

## 正直どういうアルゴリズムか理解していない．．．
## 全探索すればいいのはわかるんだが，，，

import itertools
from fractions import Fraction
import networkx as nx


def open_neighborhood(G: nx.Graph, S: set) -> set:
    """
    外部近傍 N(S) = { v ∉ S : v が S 内のある頂点と隣接 }
    （※ S 自身は含めない）
    """
    N = set()
    for u in S:
        for v in G.neighbors(u):
            if v not in S:
                N.add(v)
    return N


def magnifying_constant(G: nx.Graph):
    """
    magnifying constant を
        min_{1 <= |S| <= n/2} |N(S)| / |S|
    （N(S) は外部近傍）で計算する。
    """
    V = list(G.nodes())
    n = len(V)

    best_ratio = None
    best_S = None
    best_N = None

    for k in range(1, n // 2 + 1):
        for comb in itertools.combinations(V, k):
            S = set(comb)
            N = open_neighborhood(G, S)
            ratio = Fraction(len(N), k)

            if best_ratio is None or ratio < best_ratio:
                best_ratio = ratio
                best_S = S
                best_N = N

    return best_ratio, best_S, best_N


def main():
    G = nx.icosahedral_graph()

    r, S, N = magnifying_constant(G)

    print("Graph: icosahedral_graph (正二十面体グラフ)")
    print(f"n={G.number_of_nodes()}, m={G.number_of_edges()}")
    print(f"magnifying constant = min |N(S)|/|S| = {r} = {float(r):.6f}")
    print(f"argmin example: |S|={len(S)}, |N(S)|={len(N)}")
    print(f"S = {sorted(S)}")
    print(f"N(S) = {sorted(N)}")


if __name__ == "__main__":
    main()
