import collections
import math
import timeit

from aocd import get_data


def parse(data):
    return data.splitlines()


def part1(lines):
    counts = collections.Counter(int(n) for n in lines)
    return math.prod(n for n, _ in counts.most_common(3))


def part2(lines):
    counts = collections.Counter(int(n) for n in lines)
    return math.prod(n for n, _ in counts.most_common()[-3:])


def main():
    data = get_data(year=2026, day=1)
    parsed = parse(data)
    print("Part 1:", timeit.timeit(lambda: print(part1(parsed)), number=1))
    print("Part 2:", timeit.timeit(lambda: print(part2(parsed)), number=1))


if __name__ == "__main__":
    main()
