from utils.data_importer import read_input
from collections import deque

def part1(data: str):
    graph = parse(data)

    corners = [light for light, wires in graph.items() if len(wires) == 2]
    c1 = corners[0]
    d1 = bfs(graph, c1)

    half = max(d1[c] for c in corners) // 2              # n - 1
    c2 = next(c for c in corners if d1[c] == half)       # a corner next to c1
    d2 = bfs(graph, c2)

    return next(light for light in graph if d1[light] == half and d2[light] == half)


def part2(data: str):
    pass

def parse(data: str) -> dict[int, set[int]]:
    graph: dict[int, set[int]] = {}
    for line in data.strip().splitlines():
        light, others = line.split("-")
        a = int(light)
        for other in others.split(","):
            b = int(other)
            graph.setdefault(a, set()).add(b)
            graph.setdefault(b, set()).add(a)   # connections go both ways
    return graph


def bfs(graph: dict[int, set[int]], start: int) -> dict[int, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist

if __name__ == "__main__":
    data = read_input(6)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
