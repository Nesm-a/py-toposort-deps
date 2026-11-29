from collections import deque


class CycleError(Exception):
    pass


def toposort(graph):
    """graph maps a name to the names it depends on. Returns a build order."""
    nodes = set(graph)
    for deps in graph.values():
        nodes.update(deps)
    indegree = {n: 0 for n in nodes}
    users = {n: [] for n in nodes}
    for n, deps in graph.items():
        for d in set(deps):
            indegree[n] += 1
            users[d].append(n)
    ready = deque(sorted(n for n in nodes if indegree[n] == 0))
    order = []
    while ready:
        n = ready.popleft()
        order.append(n)
        for u in sorted(users[n]):
            indegree[u] -= 1
            if indegree[u] == 0:
                ready.append(u)
    if len(order) != len(nodes):
        stuck = sorted(n for n in nodes if indegree[n] > 0)
        raise CycleError("cycle involving: " + ", ".join(stuck))
    return order


if __name__ == "__main__":
    g = {"app": ["lib", "utils"], "lib": ["core"], "utils": ["core"], "core": []}
    print(" -> ".join(toposort(g)))
