import timeit

import pytest
from aocd import get_data

from aoc import sliding_window


@pytest.mark.parametrize(
    "steps, expected", (("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35))
)
def test_part1(steps, expected):
    assert part1(steps) == expected


rainbow = "roygbv"
rainbow_index = {color: rainbow.index(color) for color in rainbow}


def parse(data):
    return data.strip()


def part1(lines):
    count = 0
    for a, b in sliding_window('r' + lines, 2):
        dist = rainbow_index[b] - rainbow_index[a]
        if dist > 0:
            count += dist
        else:
            count += dist + 6
    return count


def part2(lines):
    pass


def main():
    data = get_data(year=2026, day=2)
    parsed = parse(data)
    print("Part 1:", timeit.timeit(lambda: print(part1(parsed)), number=1))
    print("Part 2:", timeit.timeit(lambda: print(part2(parsed)), number=1))


if __name__ == "__main__":
    main()
