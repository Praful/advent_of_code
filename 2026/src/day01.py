from collections import Counter
from math import prod

from utils import aoc_input_file, read_file_str

# Puzzle description: https://adventofcode.com/2026/day/1

DEBUG = True
print_debug = print if DEBUG else lambda *a, **k: None


def read_input(input_file):
    input = map(int, read_file_str(aoc_input_file(__file__, input_file), True))
    return list(input)


def part1(input):
    c = [e[0] for e in Counter(input).most_common(3)]
    return prod(c)


def part2(input):
    c = [e[0] for e in Counter(input).most_common()[-3:]]
    return prod(c)


def main():
    input = read_input("day01.txt")
    test_input = read_input("day01-test.txt")

    assert (res := part1(test_input)) == 186276, f"Actual: {res}"
    print(f"Part 1 {part1(input)}")  # 138371296

    assert (res := part2(test_input)) == 193050, f"Actual: {res}"
    print(f"Part 2 {part2(input)}")  # 445611491


if __name__ == "__main__":
    main()
