入力）
正二十面体を書くPythonソースコードを書いた．
これに対して，the magninfying constantを求めるコードに変更して

出力）
あなたの元コードは、nx.icosahedral_graph() を作って 3D で描画しています（正二十面体グラフ）
。
これを「magnifying constant（頂点拡大率）」を全探索で求めるコードに置き換える例です（頂点数12なので全探索OK）。

※文献によって定義が2通りあるので、**open（外部近傍）**と **closed（閉近傍）**の両方を出します。

import itertools
from fractions import Fraction
import networkx as nx


def open_neighborhood(G, S):
    """N(S) := Sの外部近傍（Sの外にある隣接頂点集合）"""
    N = set()
    for u in S:
        for v in G.neighbors(u):
            if v not in S:
                N.add(v)
    return N


def closed_neighborhood(G, S):
    """Γ(S) := 閉近傍（S 自身も含めた近傍）= S ∪ N(S)"""
    return set(S) | open_neighborhood(G, S)


def magnifying_constant(G, closed=False):
    """
    magnifying constant を
      min_{1 <= |S| <= n/2}  |N(S)|/|S|        (closed=False, open近傍)
    または
      min_{1 <= |S| <= n/2}  |Γ(S)|/|S|        (closed=True, closed近傍)
    で計算する（全探索）。
    """
    V = list(G.nodes())
    n = len(V)

    best_ratio = None
    best_S = None
    best_nbhd = None

    for k in range(1, n // 2 + 1):
        for comb in itertools.combinations(V, k):
            S = set(comb)
            nbhd = closed_neighborhood(G, S) if closed else open_neighborhood(G, S)
            ratio = Fraction(len(nbhd), k)

            if best_ratio is None or ratio < best_ratio:
                best_ratio = ratio
                best_S = S
                best_nbhd = nbhd

    return best_ratio, best_S, best_nbhd


def main():
    # 正二十面体グラフ
    G = nx.icosahedral_graph()

    r_open, S_open, N_open = magnifying_constant(G, closed=False)
    r_closed, S_closed, N_closed = magnifying_constant(G, closed=True)

    print("Graph: icosahedral_graph")
    print(f"n = {G.number_of_nodes()}, m = {G.number_of_edges()}")
    print()

    print("[Open neighborhood version]")
    print(f"magnifying constant = |N(S)|/|S| = {r_open} = {float(r_open):.6f}")
    print(f"example S (|S|={len(S_open)}): {sorted(S_open)}")
    print(f"N(S) (|N|={len(N_open)}): {sorted(N_open)}")
    print()

    print("[Closed neighborhood version]")
    print(f"magnifying constant = |Γ(S)|/|S| = {r_closed} = {float(r_closed):.6f}")
    print(f"example S (|S|={len(S_closed)}): {sorted(S_closed)}")
    print(f"Γ(S) (|Γ|={len(N_closed)}): {sorted(N_closed)}")


if __name__ == "__main__":
    main()


このコードを実行すると、正二十面体グラフ（12頂点）について「最悪の集合 
S
S」と、そのときの比（magnifying constant）が表示されます。
（こちらの環境で同じ計算をすると open 版は 5/6 ≈ 0.833333、closed 版は 11/6 ≈ 1.833333 になりました。）

もしあなたが参照している資料で magnifying constant の定義が「
N(S)
N(S) に 
S
S を含める／含めない」以外（例：辺拡大、二部グラフの Hall 型など）なら、その定義式を貼ってくれれば、その定義どおりにコードを合わせます。

入力）
自身は含めない近傍です

出力）
了解です。「自身は含めない近傍」＝ 外部近傍 
N(S)={v∉S:∃u∈S,uv∈E}
N(S)={v∈
/
S:∃u∈S,uv∈E} を使う版にします。

あなたの 20mentai_graph.py は今は描画用なので、描画部分を削って magnifying constant を全探索で求める形に置き換えた完成版を貼ります（正二十面体グラフは頂点12なので全探索で十分回ります）。

# 参考: https://networkx.org/documentation/stable/reference/generated/networkx.generators.small.icosahedral_graph.html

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


この定義（外部近傍・
1≤∣S∣≤n/2
1≤∣S∣≤n/2）だと、正二十面体グラフの結果は 5/6 ≈ 0.833333 になります。必要なら「制約を 
∣S∣<n/2
∣S∣<n/2 にしたい」「
∣S∣≤k
∣S∣≤k までにしたい」などにもすぐ合わせられます。