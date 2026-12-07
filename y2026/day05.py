from utils.data_importer import read_input

def part1(data: str):
    tokens = [t.strip("[]") for t in data.split() ]
    buttons = [make_button(t) for t in tokens]

    seen = {0}
    frontier = {0}

    for _ in range(3):
        next_frontier = set()
        for value in frontier:
            for button in buttons:
                next_frontier.add(button(value))
        seen.update(next_frontier)

        frontier = next_frontier

    return sum(seen)

def part2(data: str):
    tokens = [t.strip("[]") for t in data.split() ]
    buttons = [make_button(t) for t in tokens]

    seen = {0}
    frontier = {0}

    while frontier:
        next_frontier = set()
        for value in frontier:
            for button in buttons:
                result = button(value)
                if result <= 9999:
                    next_frontier.add(result)
        frontier = next_frontier - seen
        seen.update(frontier)

    return sum(seen)

def make_button(token: str):
    if token.startswith("*"):
        a = int(token[1:])

        return lambda v: v * a
    elif token.startswith("/"):
        a = int(token[1:])

        return lambda v: v // a
    elif token.startswith("oct"):
        return lambda v: int(oct(v)[2:])
    elif token.startswith("bksp"):
        return lambda v : v // 10
    elif "->" in token:
        a, b = token.split("->")
        return lambda v: int(str(v).replace(a, b))
    else:
        return lambda v: int(token) if v == 0 else int(str(v) + str(token))

if __name__ == "__main__":
    data = read_input(5)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
