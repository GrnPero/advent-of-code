from utils.data_importer import read_input
import heapq
import math

def part1(data: str):
    nums = [int(line) for line in data.splitlines()]
    freq = {}
    maxHeap = []

    for num in nums:
        freq[num] = freq.get(num, 0) + 1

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
    nums = [int(line) for line in data.splitlines()]
    freq = {}
    minHeap = []

    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    for num, count in freq.items():
        heapq.heappush(minHeap, (count, num))

    # Pop the top 3 from min heap and return the answer
    i, k = 0, 3
    res = []

    while i < k:
        _, num = heapq.heappop(minHeap)
        res.append(num)

        i += 1

    return math.prod(res)

if __name__ == "__main__":
    data = read_input(1, example=True)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
