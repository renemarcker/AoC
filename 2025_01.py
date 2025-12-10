from aoc_input import AOCInput

def solve_part1(lines):
    pointer = 50
    times_point_at_zero = 0
    for line in lines:
        rotation_indicator = line[0]
        amount_steps = int(line[1:])
        if rotation_indicator == 'L': amount_steps = -amount_steps
        pointer = (pointer + amount_steps) % 100
        if pointer == 0: times_point_at_zero += 1
    
    return times_point_at_zero

def solve_part2(lines):
    pointer = 50
    times_point_at_zero = 0

    for line in lines:
        direction = line[0]
        steps = int(line[1:])
        if direction == 'L':
            steps = -steps

        # Moving step by step, counting exact 0 hits
        step_direction = 1 if steps > 0 else -1
        for _ in range(abs(steps)):
            pointer = (pointer + step_direction) % 100
            if pointer == 0:
                times_point_at_zero += 1

    return times_point_at_zero





if __name__ == "__main__":
    data = AOCInput(day=1, year=2025)

    print("Part 1: Example answer:", solve_part1(data.lines(example=1)))
    print("Part 1: Real answer:", solve_part1(data.lines()))

    print("Part 2: Example answer:", solve_part2(data.lines(example=1)))
    print("Part 2: Real answer:", solve_part2(data.lines()))

