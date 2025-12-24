# 参考資料
# https://networkx.org/documentation/stable/reference/generated/networkx.generators.small.icosahedral_graph.html

import networkx as nx
import matplotlib.pyplot as plt

# グラフ作成（
G = nx.icosahedral_graph()

pos = nx.spring_layout(G, dim=3, seed=1)  

# 描画
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection="3d")
ax.set_axis_off()

# 辺
for u, v in G.edges():
    ax.plot([pos[u][0], pos[v][0]],
            [pos[u][1], pos[v][1]],
            [pos[u][2], pos[v][2]],
            linewidth=1)

# ノード
nodes = list(G.nodes())

xs = [pos[n][0] for n in nodes]
ys = [pos[n][1] for n in nodes]
zs = [pos[n][2] for n in nodes]

sc = ax.scatter(xs, ys, zs, s=120)

ax.set_box_aspect([1, 1, 1])
plt.title("icosahedron graph")
plt.tight_layout()
plt.show()

