from utils.data_importer import read_input

def part1(data: str):
    lines = data.strip().splitlines()

    return sum(min_period(line) for line in lines)

def part2(data: str):
    lines = data.strip().splitlines()

    return min_period("".join(lines))

def min_period(line):
    n = len(line)
    for p in range(1, n + 1):
        ok = True
        for r in range(p):
            known = {c for c in line[r::p] if c != "?"}
            if len(known) > 1:
                ok = False
                break
        if ok:
            return p
    return n

if __name__ == "__main__":
    data = read_input(4)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
