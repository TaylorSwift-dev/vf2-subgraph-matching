def candidate_pairs(pattern, target, state):

    unmapped_p = [p for p in pattern.nodes() if not state.is_mapped_pattern(p)]
    unmapped_t = [t for t in target.nodes() if not state.is_mapped_target(t)]

    unmapped_p.sort(key=lambda x: pattern.degree(x), reverse=True)
    unmapped_t.sort(key=lambda x: target.degree(x), reverse=True)

    for p in unmapped_p:
        for t in unmapped_t:
            yield p, t