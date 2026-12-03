from utils import aoc_input_file, in_grid, read_file_str, tile

# Puzzle description: https://adventofcode.com/2026/day/3

DEBUG = True
print_debug = print if DEBUG else lambda *a, **k: None

TREE = "#"
GROUND = "."


def read_input(input_file):
    return read_file_str(aoc_input_file(__file__, input_file), True)


# For part 1, which is a special case of part 2, look on the same row
#   for the second point of grid-aligned squares.
# For part 2, look to the right and below for the second point, then
#   work out points 3 and 4 of the square to see if they're trees
def squares(grid, part2=False):

    # count all squares that point (r,c) is a corner of
    def squares_found(r, c):
        square_count = 0
        row_count = len(grid) if part2 else r + 1
        col_count = len(grid[0])

        for r2 in range(r, row_count):
            for c2 in range(c + 1, col_count):
                if tile(grid, (r2, c2)) == TREE:
                    r_delta = r2 - r
                    c_delta = c2 - c

                    # r, c
                    p3 = (r2 + c_delta, c2 - r_delta)
                    p4 = (r + c_delta, c - r_delta)

                    if (
                        in_grid(p3, grid)
                        and in_grid(p4, grid)
                        and tile(grid, p3) == TREE
                        and tile(grid, p4) == TREE
                    ):
                        square_count += 1
        return square_count

    result = 0
    for r, row in enumerate(grid):
        for c, obj in enumerate(row):
            if obj == TREE:
                result += squares_found(r, c)
    return result


def part1(input):
    return squares(input)


def part2(input):
    return squares(input, True)


def main():
    input = read_input("day03.txt")
    test_input = read_input("day03-test.txt")
    test_input2 = read_input("day03-test2.txt")
    test_input3 = read_input("day03-test3.txt")
    test_input4 = read_input("day03-test4.txt")
    test_input5 = read_input("day03-test5.txt")
    test_input6 = read_input("day03-test6.txt")
    test_input7 = read_input("day03-test7.txt")
    test_input8 = read_input("day03-test8.txt")

    assert (res := part1(test_input)) == 2, f"Actual: {res}"
    assert (res := part1(test_input2)) == 5, f"Actual: {res}"
    assert (res := part1(test_input3)) == 30, f"Actual: {res}"
    print(f"Part 1 {part1(input)}")  # 366

    assert (res := part2(test_input4)) == 1, f"Actual: {res}"
    assert (res := part2(test_input5)) == 6, f"Actual: {res}"
    assert (res := part2(test_input6)) == 6, f"Actual: {res}"
    assert (res := part2(test_input7)) == 5, f"Actual: {res}"
    assert (res := part2(test_input8)) == 196, f"Actual: {res}"
    print(f"Part 2 {part2(input)}")  # 1696


if __name__ == "__main__":
    main()
