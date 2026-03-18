import multiprocessing
from state import State
from vf2 import match


def worker(args):
    pattern, target = args
    state = State()
    solutions = []
    match(pattern, target, state, solutions)
    return solutions


def parallel_match(pattern, target):

    with multiprocessing.Pool(processes=4) as pool:
        results = pool.map(worker, [(pattern, target)])

    solutions = []

    for r in results:
        solutions.extend(r)

    return solutions