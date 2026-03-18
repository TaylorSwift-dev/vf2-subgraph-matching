class Graph:

    def __init__(self):
        self.adj = {}

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = set()

    def add_edge(self, u, v):
        self.add_node(u)
        self.add_node(v)
        self.adj[u].add(v)
        self.adj[v].add(u)

    def nodes(self):
        return list(self.adj.keys())

    def neighbors(self, node):
        return self.adj[node]

    def degree(self, node):
        return len(self.adj[node])