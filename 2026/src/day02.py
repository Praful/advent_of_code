from collections import Counter

from utils import aoc_input_file, read_file_str

# Puzzle description: https://adventofcode.com/2026/day/2

DEBUG = True
print_debug = print if DEBUG else lambda *a, **k: None

COLOR_INDEX = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
INDEX_COLOR = {v: k for k, v in COLOR_INDEX.items()}
MAX_COLORS = len(COLOR_INDEX)


def read_input(input_file):
    input = read_file_str(aoc_input_file(__file__, input_file), True)
    return input[0]


# return steps to get from start to end
def steps(start, end):
    start_index = COLOR_INDEX[start]
    end_index = COLOR_INDEX[end]

    if start_index == end_index:
        return MAX_COLORS
    elif start_index < end_index:
        return end_index - start_index
    else:
        return MAX_COLORS - start_index + end_index


# return furthest color given start and available colors
def furthest(start, remaining_colors):
    start_index = COLOR_INDEX[start]

    for i in range(MAX_COLORS, 0, -1):
        end_index = start_index + i
        if end_index > MAX_COLORS:
            end_index -= MAX_COLORS

        end_color = INDEX_COLOR[end_index]

        if remaining_colors[end_color] > 0:
            return i, end_color

    raise ValueError(
        f"No furthest available for {start}; colors available: {remaining_colors}"
    )


def part2(input):
    result = 0
    start = "r"
    remaining_colors = Counter(input)

    # exhaust the reds
    result = MAX_COLORS * remaining_colors["r"]
    remaining_colors["r"] = 0

    colors_all_used = 1  # keep a count of colors that have no remaining

    while colors_all_used < len(remaining_colors):
        steps, start = furthest(start, remaining_colors)
        result += steps
        remaining_colors[start] -= 1
        if remaining_colors[start] == 0:
            colors_all_used += 1

    return result


def part1(input):
    result = 0
    start = "r"

    for c in input:
        result += steps(start, c)
        start = c

    return result


def main():
    input = read_input("day02.txt")
    test_input = "obbvb"
    test_input2 = "roygbv"
    test_input3 = "vbgyor"
    test_input4 = "vvvvvv"

    test_input5 = "rybryb"
    test_input6 = "vrvbvg"
    test_input7 = "groovyyoyo"
    test_input8 = "roygbvroygbvroygbv"

    assert (res := part1(test_input)) == 16, f"Actual: {res}"
    assert (res := part1(test_input2)) == 11, f"Actual: {res}"
    assert (res := part1(test_input3)) == 30, f"Actual: {res}"
    assert (res := part1(test_input4)) == 35, f"Actual: {res}"
    print(f"Part 1 {part1(input)}")  # 3883

    assert (res := part2(test_input5)) == 32, f"Actual: {res}"
    assert (res := part2(test_input6)) == 33, f"Actual: {res}"
    assert (res := part2(test_input7)) == 55, f"Actual: {res}"
    assert (res := part2(test_input8)) == 103, f"Actual: {res}"
    print(f"Part 2 {part2(input)}")  # 6367


if __name__ == "__main__":
    main()
