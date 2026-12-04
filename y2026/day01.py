from utils.data_importer import read_input
import heapq
import math

def part1(data: str):
    freq = count_ids(data)
    maxHeap = []

    for num, count in freq.items():
        heapq.heappush(maxHeap, (-count, num))

    # Pop the top 3 from max heap and return the answer
    i, k = 0, 3
    res = []

    while i < k:
        _, num = heapq.heappop(maxHeap)
        res.append(num)

        i += 1

    return math.prod(res)

def part2(data: str):
    freq = count_ids(data)
    minHeap = []

    for num, count in freq.items():
        heapq.heappush(minHeap, (count, num))

    # Pop the least common from min heap and return the answer
    i, k = 0, 3
    res = []

    while i < k:
        _, num = heapq.heappop(minHeap)
        res.append(num)

        i += 1

    return math.prod(res)

def count_ids(data: str) -> dict[int, int]:
    freq = {}

    for line in data.splitlines():
        num = int(line)
        freq[num] = freq.get(num, 0) + 1

    return freq

if __name__ == "__main__":
    data = read_input(1, example=True)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
