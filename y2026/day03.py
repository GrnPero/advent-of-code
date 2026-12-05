from utils.data_importer import read_input

def part1(data: str):
    lines = data.strip().splitlines()
    rows = len(lines)
    cols = len(lines[0])

    trees = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                trees.add((r, c))

    count = 0

    for r, c in trees:
        max_k = min(rows - 1 - r, cols - 1 - c) 

        for k in range(1, max_k + 1):
            top_right = (r, c + k)
            bottom_left = (r + k, c)
            bottom_right = (r + k, c + k)

            if top_right in trees and bottom_left in trees and bottom_right in trees:
                count += 1

    return count

def part2(data: str):
    pass

if __name__ == "__main__":
    data = read_input(3)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
