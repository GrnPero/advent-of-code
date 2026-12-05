from utils.data_importer import read_input

lookup = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def part1(data: str):
    current = 0
    total = 0

    for ch in data:
        target = lookup[ch]

        distance = target - current

        if distance <= 0:
            distance = distance + 6

        total = total + distance
        current = target

    return total

def part2(data: str):
    counts = [0] * 6
    for ch in data:
        counts[lookup[ch]] += 1

    current = 0
    total = 0

    for _ in range(len(data)):
        for step in range(6):
            candidate = (current - step) % 6

            if counts[candidate] > 0:
                counts[candidate] -= 1
                total += 6 - step
                current = candidate
                break

    return total

if __name__ == "__main__":
    data = read_input(2)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
