import time
from graph import Graph
from utils import generate_grid_graph
from state import State
from vf2 import match
from visualization import animate_matches


def run():

    print("Generating target graph...")

    target = generate_grid_graph(6)

    pattern = Graph()

    pattern.add_edge(0,1)
    pattern.add_edge(1,2)
    pattern.add_edge(2,3)
    pattern.add_edge(3,0)

    state = State()

    solutions = []

    start = time.time()

    match(pattern, target, state, solutions)

    end = time.time()

    print("Matches:", len(solutions))
    print("Execution time:", round(end-start,4),"seconds")

    animate_matches(pattern, target, solutions)


if __name__ == "__main__":
    run()