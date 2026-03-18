import tkinter as tk
from graph import Graph


class GraphGUI:

    def __init__(self):

        self.window = tk.Tk()
        self.window.title("Graph Pattern Tool")

        self.graph = Graph()

        self.canvas = tk.Canvas(self.window, width=500, height=400, bg="white")
        self.canvas.pack()

        self.nodes = {}

        self.canvas.bind("<Button-1>", self.add_node)

    def add_node(self, event):

        x = event.x
        y = event.y

        node_id = len(self.nodes)

        self.nodes[node_id] = (x, y)

        self.graph.add_node(node_id)

        r = 10
        self.canvas.create_oval(x-r, y-r, x+r, y+r, fill="blue")
        self.canvas.create_text(x, y, text=str(node_id), fill="white")

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    app = GraphGUI()
    app.run()