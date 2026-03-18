from matcher import candidate_pairs


def feasible(pattern, target, state, p, t):

    if pattern.degree(p) > target.degree(t):
        return False

    for pn in pattern.neighbors(p):
        if state.is_mapped_pattern(pn):
            if state.mapping[pn] not in target.neighbors(t):
                return False

    return True


def match(pattern, target, state, solutions):

    if len(state.mapping) == len(pattern.nodes()):
        solutions.append(state.mapping.copy())
        return

    for p, t in candidate_pairs(pattern, target, state):

        if feasible(pattern, target, state, p, t):

            state.add(p, t)

            match(pattern, target, state, solutions)

            state.remove(p, t)