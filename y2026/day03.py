from utils.data_importer import read_input

def part1(data: str):
    trees, rows, cols = parse_trees(data)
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
    trees, _, _ = parse_trees(data)
    count = 0

    for r1, c1 in trees:
        for r2, c2 in trees:
            dr = r2 - r1
            dc = c2 - c1

            if dc <= 0 or dr < 0:
                continue

            corner3 = (r2 + dc, c2 - dr)
            corner4 = (r1 + dc, c1 - dr)

            if corner3 in trees and corner4 in trees:
                count += 1
    
    return count

def parse_trees(data: str):
    lines = data.strip().splitlines()

    trees = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                trees.add((r, c))

    return trees, len(lines), len(lines[0])

if __name__ == "__main__":
    data = read_input(3)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
