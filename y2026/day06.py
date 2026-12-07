from utils.data_importer import read_input
from collections import deque

def part1(data: str):
    graph = parse(data)

    corners = [light for light, wires in graph.items() if len(wires) == 2]
    c1 = corners[0]
    d1 = bfs(graph, c1)

    half = max(d1[c] for c in corners) // 2
    c2 = next(c for c in corners if d1[c] == half)
    d2 = bfs(graph, c2)

    return next(light for light in graph if d1[light] == half and d2[light] == half)


TARGETS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

# The 8 ways to rotate/flip a square grid.
ORIENTATIONS = [
    lambda r, c: ( r,  c), lambda r, c: ( r, -c),
    lambda r, c: (-r,  c), lambda r, c: (-r, -c),
    lambda r, c: ( c,  r), lambda r, c: ( c, -r),
    lambda r, c: (-c,  r), lambda r, c: (-c, -r),
]


def grid_positions(graph: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    corners = [light for light, wires in graph.items() if len(wires) == 2]
    c1 = corners[0]
    d1 = bfs(graph, c1)
    half = max(d1[c] for c in corners) // 2              # n - 1
    c2 = next(c for c in corners if d1[c] == half)
    d2 = bfs(graph, c2)

    positions = {}
    for light in graph:
        col = (d1[light] - d2[light] + half) // 2
        row = d1[light] - col
        positions[light] = (row, col)
    return positions


def part2(data: str, targets=TARGETS, wanted=2026):
    pos = grid_positions(parse(data))

    for orient in ORIENTATIONS:
        # shift chosen so light 1 lands on its target
        x1, y1 = orient(*pos[1])
        dx, dy = targets[1][0] - x1, targets[1][1] - y1

        def place(light):
            x, y = orient(*pos[light])
            return (x + dx, y + dy)

        if place(2) == targets[2] and place(3) == targets[3]:
            x, y = place(wanted)
            return f"{x},{y}"

    raise ValueError("no rotation/flip lines up lights 1, 2 and 3")

def parse(data: str) -> dict[int, set[int]]:
    graph: dict[int, set[int]] = {}
    for line in data.strip().splitlines():
        light, others = line.split("-")
        a = int(light)
        for other in others.split(","):
            b = int(other)
            graph.setdefault(a, set()).add(b)
            graph.setdefault(b, set()).add(a)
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
