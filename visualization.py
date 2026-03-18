import networkx as nx
import matplotlib.pyplot as plt


def animate_matches(pattern, target, matches):

    for m in matches[:3]:

        G1 = nx.Graph()
        for n in pattern.nodes():
            G1.add_node(n)

        for u in pattern.nodes():
            for v in pattern.neighbors(u):
                G1.add_edge(u, v)

        G2 = nx.Graph()
        for n in target.nodes():
            G2.add_node(n)

        for u in target.nodes():
            for v in target.neighbors(u):
                G2.add_edge(u, v)

        node_colors = []
        for node in G2.nodes():
            if node in m.values():
                node_colors.append("red")
            else:
                node_colors.append("lightblue")

        plt.figure(figsize=(12,5))

        plt.subplot(1,2,1)
        nx.draw(G1, with_labels=True, node_color="orange")
        plt.title("Pattern Graph")

        plt.subplot(1,2,2)
        nx.draw(G2, with_labels=True, node_color=node_colors)
        plt.title("Target Graph (Match Highlighted)")

        plt.show()