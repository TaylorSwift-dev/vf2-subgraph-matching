import networkx as nx
from graph import Graph


def generate_grid_graph(n):

    nxg = nx.grid_2d_graph(n, n)

    g = Graph()
    mapping = {}

    idx = 0
    for node in nxg.nodes():
        mapping[node] = idx
        idx += 1

    for u, v in nxg.edges():
        g.add_edge(mapping[u], mapping[v])

    return g