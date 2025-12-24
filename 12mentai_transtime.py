
#  pip install networkx matplotlib

# 参考資料
# https://qiita.com/STInverSpinel/items/ca978bbcab11b29605f4
# https://networkx.org/documentation/networkx-2.4/reference/generators.html


import networkx as nx
import matplotlib.pyplot as plt

G = nx.dodecahedral_graph()

# スタート地点
src = 0

#  伝送時間
dist = nx.single_source_shortest_path_length(G, src)

# レイアウト設定
pos = nx.spring_layout(G, dim=3, seed=1)

# 描画，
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

# 距離(伝送時間)
node_colors = [dist[n] for n in nodes]  
xs = [pos[n][0] for n in nodes]
ys = [pos[n][1] for n in nodes]
zs = [pos[n][2] for n in nodes]

sc = ax.scatter(xs, ys, zs, s=80, c=node_colors)


# ノード番号:距離　を表示
for n in nodes:
    x, y, z = pos[n]
    ax.text(x, y, z, f"{n}:{dist[n]}", fontsize=9)


ax.set_box_aspect([1, 1, 1])
plt.title(f"graph of the regular dodecahedrom, start node is 0, TA is the time from start node")
plt.tight_layout()
plt.show()

# # 数値の出力（CLIで確認する用）
# print(f"Transmission times from src={src} (edge time=1):")
# for n in sorted(G.nodes()):
#     print(f"  {src} -> {n}: {dist[n]}")
