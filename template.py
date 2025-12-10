import os

from aoc_input import AOCInput

def solve_part1(lines):
    result = 0
    return result

def solve_part2(lines):
    result = 0
    return result





if __name__ == "__main__":
    filename = os.path.splitext(os.path.basename(__file__))[0]
    year_str, number_str = filename.split("_")
    
    year = int(year_str)
    day = int(number_str)

    data = AOCInput(day, year)

    print("Part 1: Example answer:", solve_part1(data.lines(example=1)))
    print("Part 1: Real answer:", solve_part1(data.lines()))

    print("Part 2: Example answer:", solve_part2(data.lines(example=1)))
    print("Part 2: Real answer:", solve_part2(data.lines()))

