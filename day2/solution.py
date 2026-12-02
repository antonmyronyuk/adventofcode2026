def calc_distance(program):
    pattern_positions = {p: i for i, p in enumerate("roygbv")}
    pattern_size = len(pattern_positions)
    return sum(
        (pattern_positions[cur] - pattern_positions[prev]) % pattern_size or pattern_size
        for prev, cur in zip("r" + program[:-1], program)
    )


input_program = open("input.txt").read().strip()
print(calc_distance(input_program))  # part 1

optimized_program = "".join(sorted(input_program, key=lambda p: "rvbgyo".index(p)))
print(calc_distance(optimized_program))  # part 2
