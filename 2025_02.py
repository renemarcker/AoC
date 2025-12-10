from sqlalchemy import false
from aoc_input import AOCInput


def solve_part1(raw):
    id_ranges = parse_ranges(raw)
    result = 0

    for start, end in id_ranges:
        for n in range(start, end + 1):
            if is_invalid_id(n):
                result += n

    return result

def is_invalid_id(n: int) -> bool:
    s = str(n)
    L = len(s)

    # must be even digits
    if L % 2 != 0:
        return False

    mid = L // 2
    return s[:mid] == s[mid:]


def solve_part2(raw):
    id_range = parse_ranges(raw)
    result = 0

    for start, end in id_range:
        for num in range(start, end + 1):
            s = str(num)
            L = len(s)

            # possible chunk sizes: divisors of length, except full length
            chunk_sizes = [d for d in range(1, L) if L % d == 0]
            invalid = any(s[:y] * (L // y) == s for y in chunk_sizes)

            if invalid:
                result += num
    
    return result



def parse_ranges(line: str):
    ranges = []
    for pair in line.split(","):
        start, end = map(int, pair.split("-"))
        ranges.append((start, end))
    return ranges



if __name__ == "__main__":
    data = AOCInput(day=2, year=2025)

    print("Part 1: Example answer:", solve_part1(data.raw(example=1)))
    print("Part 1: Real answer:", solve_part1(data.raw()))

    print("Part 2: Example answer:", solve_part2(data.raw(example=1)))
    print("Part 2: Real answer:", solve_part2(data.raw()))


